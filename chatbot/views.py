from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import boto3
import json

# AWS Bedrock client
bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="ap-northeast-1"
)

def chat_page(request):
    """Render chatbot HTML page"""
    return render(request, "chat.html")
@csrf_exempt
def chat_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            user_message = data.get("message", "")

            # Test with the Claude model that shows in your list
            payload = {
                "messages": [
                    {"role": "user", "content": [{"type": "text", "text": user_message}]}
                ],
                "max_tokens": 100,
                "anthropic_version": "bedrock-2023-05-31"
            }

            response = bedrock.invoke_model(
                modelId="apac.anthropic.claude-sonnet-4-20250514-v1:0",  # The one from your list
                body=json.dumps(payload),
                contentType="application/json",
                accept="application/json"
            )

            response_body = json.loads(response["body"].read().decode("utf-8"))
            reply = response_body["content"][0]["text"]

            return JsonResponse({"reply": reply})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Only POST allowed"})
