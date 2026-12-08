<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip4OutcomesQuestions — operations

Accessor: `client.hip4_outcomes_questions` · Source: `xarchive0/apis/hip4_outcomes_questions.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip4_outcomes_questions.get_hip4_question

- **Route**: `GET /v1/hyperliquid/hip4/questions/{question_id}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_question(question_id: int, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `question_id`
- **Params**: `question_id` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip4Question`
- **Returns (raw)**: `ApiResult[ApiResponseHip4Question, GetHip4QuestionErrorBody]`
- **Error**: `GetHip4QuestionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip4Question` | `xarchive0/models/api_response_hip4_question.py` |
| `GetHip4QuestionErrorBody` | `xarchive0/errors/get_hip4_question_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_questions.list_hip4_questions

- **Route**: `GET /v1/hyperliquid/hip4/questions`
- **Auth**: `api_key_auth`
- **Signature**: `def list_hip4_questions(*, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip4QuestionArray`
- **Returns (raw)**: `ApiResult[ApiResponseHip4QuestionArray, ListHip4QuestionsErrorBody]`
- **Error**: `ListHip4QuestionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip4QuestionArray` | `xarchive0/models/api_response_hip4_question_array.py` |
| `ListHip4QuestionsErrorBody` | `xarchive0/errors/list_hip4_questions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

