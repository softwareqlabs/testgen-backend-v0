import httpx
from openai import AsyncOpenAI
from app.core.config import settings

class WebsiteProfiler:

    @staticmethod
    async def profile(url: str):
        """
        Fetch website content and use OpenAI to generate a business profile.
        Returns: {
            "title": str,
            "business_summary": str,
            "target_customers": str,
            "key_features": list,
            "industry": str,
            "useful_info": str,
            "url": str
        }
        """
        try:
            # Fetch website content
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, follow_redirects=True)
                response.raise_for_status()
                html_content = response.text[:8000]  # Limit to 8000 chars
        except Exception as e:
            return {
                "error": f"Failed to fetch website: {str(e)}",
                "url": url
            }

        # Use OpenAI to analyze the content
        try:
            client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
            
            prompt = f"""Analyze this website HTML and provide a structured business profile.

Website URL: {url}
Website Content:
{html_content}

Please provide the following in JSON format:
{{
    "title": "Website/Business Name",
    "business_summary": "2-3 sentence description of what this business does",
    "target_customers": "Who are the primary customers/users?",
    "key_features": ["Feature 1", "Feature 2", "Feature 3"],
    "industry": "Industry category",
    "useful_info": "Any other relevant business information or value proposition"
}}

Return ONLY valid JSON, no additional text."""

            response = await client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,
                max_tokens=500
            )

            # Parse OpenAI response
            import json
            content = response.choices[0].message.content
            
            # Try to extract JSON from response
            try:
                profile_data = json.loads(content)
            except json.JSONDecodeError:
                # If response isn't pure JSON, try to extract JSON from it
                import re
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    profile_data = json.loads(json_match.group())
                else:
                    profile_data = {
                        "title": "Unknown",
                        "business_summary": content,
                        "target_customers": "N/A",
                        "key_features": [],
                        "industry": "N/A",
                        "useful_info": "Failed to parse detailed profile"
                    }

            return {
                "url": url,
                "profile": profile_data
            }

        except Exception as e:
            return {
                "error": f"Failed to generate profile: {str(e)}",
                "url": url
            }