# Writing a test that earns its place

## Behavior, not implementation

**Behavior** is what the code's users can observe through the interface they use: return values, errors, state they can read back, and effects outside the code (a request sent, a row written, a message emitted).

**Implementation** is what they can't observe: private helpers, internal call order, intermediate data, and which collaborator did the work.

**The two imagined edits.** Run both against every test you write or keep:

1. **Break the behavior**: return a wrong value, skip the effect, do it twice. If the test still passes, it proves nothing. The usual causes:
   - an assertion looser than the contract;
   - an expected value computed by the code under test;
   - a restated constant;
   - an assertion on data the test built itself.
2. **Change the internals** while keeping the observable results. If the test fails, it is pinned to the implementation. It will need a rewrite on every refactor and still catches no bug.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest.

- Derive the expected value from the requirement, never from a run of the code.
- Callers branch on the error type, which is the contract. An exact error message pins wording no caller reads.
- A test can pin an invariant instead of a call, such as a key that must exist in two tables, or a compile-time type check.

## Mocks

**Don't mock what you can run.** Use a real database (local or disposable) instead of a mocked repository. Call the real app over HTTP (supertest, FastAPI `TestClient`) instead of calling handlers directly.

Mock only what you can't run locally, such as third-party HTTP, at the transport layer (msw, nock, respx).

The contract decides what to assert, not the shape of the assertion:

- The payload a mocked external service receives is behavior. A call to an internal helper is implementation.
- "Payment client got no call" is behavior when the promise is "an empty cart never charges". Pair it with a case where the charge does happen, so the test shows it can see a call.
