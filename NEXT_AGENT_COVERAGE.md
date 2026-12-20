# Next Agent: Start Here

## Quick Start - First 5 Minutes

**READ THESE FILES FIRST:**
1. SESSION_2025-11-11.md - What was accomplished, what needs work
2. VERIFIED_LOCAL_COVERAGE.md - Current verified state

**RUN THESE COMMANDS:**
```bash
# Run all local tests
bash verify-all.sh
```

## Your Priority

twitching_body refactoring (0% coverage → 80%)

**Guide:** PRODUCTION_EMBEDDED_TESTING.md has complete patterns
**Estimate:** 8-12 hours

**Pattern to follow:**
1. Extract logic from .ino to headers
2. Create interface classes (IServoController, etc.)
3. Write unit tests (target: 80%)
4. Create mocks for testing
5. Add integration tests
6. Verify with tools

## Tools at Your Disposal

**Verification:**
- `bash verify-all.sh` - Run all local tests
- `pixi run coverage` - Generate coverage reports

**Testing:**
- `pixi run test` - Run project tests
- `pixi run test-cpp-coverage` - C++ tests with coverage
- `pixi run view-coverage` - Open coverage report

**Investigation:**
- `gh run list` - See CI runs
- `gh run view <id> --log` - View CI logs

## Questions?

Read the documentation files:
- SESSION_2025-11-11.md (comprehensive session summary)
- VERIFIED_LOCAL_COVERAGE.md (what's working)
- PRODUCTION_EMBEDDED_TESTING.md (how to write production code)

Good luck!
