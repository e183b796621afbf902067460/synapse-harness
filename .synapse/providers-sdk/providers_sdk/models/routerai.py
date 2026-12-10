"""The decision-model API of routerai.ru, an OpenAI-compatible router.

Routers serve decision models with the System One wire format — a `state` and a `questions` object, whose questions
are `noul`, `choice`, `score` or `box` — but publish them under the `POST /v1/decisions` path of their own OpenAPI
spec rather than System One's `/v1/systemone`. `SystemOneModel` speaks that format, so this model only moves the
request to the documented path; the body stays exactly as `SystemOneModel` builds it.
"""

import httpx2
from pydantic_ai.models.decision import DecisionModelSettings
from pydantic_ai.models.system_one import SystemOneModel


class RouterAIDecisionModel(SystemOneModel):
    """A `SystemOneModel` that posts to routerai.ru's `decisions` path.

    `SystemOneModel` targets `/systemone`, or `/v1/systemone` under a base URL that does not end in `/v1`. Routerai
    documents `POST /v1/decisions` and answers `/systemone` only as an undocumented alias, so the path is rewritten
    to the one it publishes.
    """

    def _build_request(self, body: dict[str, object], model_settings: DecisionModelSettings) -> httpx2.Request:
        """The request `SystemOneModel` builds, addressed to `<base_url>/decisions`."""
        request = super()._build_request(body, model_settings)
        for suffix in ("/systemone", "/v1/systemone"):
            if request.url.path.endswith(suffix):
                request.url = request.url.copy_with(path=request.url.path.removesuffix(suffix) + "/decisions")
                return request
        return request
