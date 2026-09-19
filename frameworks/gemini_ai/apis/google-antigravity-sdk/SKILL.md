---
id: google-antigravity-sdk
name: Google Antigravity SDK
framework: general
version: 1.0.0
triggers:
  dependency_contains:
  - core
  file_patterns:
  - '**/*'
conflicts_with: []
tokens_budget: 689
---

# Google Antigravity SDK

## Installation & Setup

Before proceeding with any Google Antigravity tasks, ensure the environment is
ready:

-   **Verify Applicability**: If operating in an existing codebase, verify that
    using this Python SDK is possible and appropriate for the project.
-   **Check Dependencies**: Check if `google-antigravity` is listed in the
    project's dependencies (e.g., `requirements.txt`, `pyproject.toml`).
-   **Install Package**: Ensure the `google-antigravity` Python package is
    installed.
-   **Authentication Setup**: Check for a valid `GEMINI_API_KEY` environment
    variable or a `.env` file (required to access Gemini models).
    -   If credentials are missing, you MUST actively help the user get set up
        with an API key by providing the following link:
        -   Default to Google AI Studio:
            `https://aistudio.google.com/app/api-keys`
    -   Explain that the API key can be passed explicitly in code as shorthand
        (e.g., `LocalAgentConfig(api_key="...")`) or automatically read from the
        environment.
    -   For Gemini Enterprise Agent Platform (formerly Vertex AI)
        authentication, the SDK supports both Standard Mode and Express Mode:
        -   **Standard Mode (ADC)**: Instruct the user to run
            `gcloud auth application-default login` and configure the agent with
            `vertex=True` along with `project` and `location` in
            `LocalAgentConfig`.
        -   **Express Mode (API Key)**: Configure the agent with `vertex=True`
            along with `api_key="your-express-api-key"` in `LocalAgentConfig`
            (no ADC or regional project/location needed).
    -   **Note**: For local models (`LiteRTAgentConfig` or
        `LocalOpenAIAgentConfig`), no API key or cloud credentials are needed.
        See `references/local_models.md` for setup details.

## Routing Table

Use the following information to dig deeper into specific topics based on the
user request. Read the referenced files or explore the directories to find
relevant information.

### References

-   If the user needs to understand the high-level overview and core concepts of

## Extended Reference
Detailed architecture and extended examples are available in [references/detailed-guide.md](references/detailed-guide.md).
