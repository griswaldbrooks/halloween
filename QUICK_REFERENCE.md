# Quick Reference Card

## New Agent? Start Here 👋

**5-Minute Onboarding:**

1. **Read first:**
   - SESSION_2025-11-11.md (what happened last session)
   - NEXT_AGENT_COVERAGE.md (your priority)

2. **Run this:**
   ```bash
   bash verify-all.sh
   ```

3. **Your job:** Refactor twitching_body for testability (0% → 80%)

## Essential Commands

```bash
# Run all tests
bash verify-all.sh

# Generate coverage
cd hatching_egg && pixi run coverage-all
cd window_spider_trigger && pixi run test-coverage
cd spider_crawl_projection && pixi run coverage

# Check CI
gh run list --workflow=coverage.yml --limit 1
gh run watch
```

## Project Status (One-Liner)

✅ Excellent: spider_crawl_projection (97.48%), window_spider_trigger (96.6%)
✅ Good: hatching_egg Python (92%), JS (90.6%), C++ local (85.9%)
❌ Needs work: twitching_body (0%)

## Key Documents

| Document | Purpose |
|----------|---------|
| SESSION_2025-11-11.md | What was done, what needs work |
| NEXT_AGENT_COVERAGE.md | Your starting point |
| VERIFIED_LOCAL_COVERAGE.md | Current working state |
| PRODUCTION_EMBEDDED_TESTING.md | How to write production code |
| QUICK_REFERENCE.md | This file |

## Agent Standards

**Before claiming success:**
1. ✅ Run verification tool (don't guess)
2. ✅ Show actual output
3. ✅ Ask user to confirm UI
4. ❌ Don't skip verification
5. ❌ Don't assume without checking

**Coverage targets:**
- Core logic: 80%
- App logic: 70%
- Hardware wrappers: Integration tests

**Architecture:**
- Hardware abstraction mandatory
- Interface classes required
- .ino files < 100 lines
- See PRODUCTION_EMBEDDED_TESTING.md

## Need Help?

Read the docs above. They're comprehensive and up-to-date.

## Quick Wins

- Refactor twitching_body (0% → 80%)
- Guide: PRODUCTION_EMBEDDED_TESTING.md
- Estimate: 8-12 hours
