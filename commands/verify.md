---
name: verify
description: Run 4-phase post-implementation verification cycle to ensure quality and completeness
argument-hint: "[task_id] [commit_hash]"
allowed-tools: ["*"]
---

Execute systematic 4-phase verification cycle after implementation to ensure the work meets requirements, passes tests, and runs correctly in the target environment.

## Prerequisites

Before running verification:

1. **Task must be implemented**: Code changes committed to git
2. **Git info synced**: Run `/memory git-sync` to update commit index
3. **Have task_id**: From task orchestration or provide commit hash

## Verification Phases

Execute all 4 phases in order. **Do not skip phases**.

### Phase 1: Intent Verification

**Purpose**: Verify implementation matches original request

**Questions to answer**:
- Does implementation match what was requested?
- Are all requirements satisfied?
- Any unintended side effects?
- Scope creep or missing features?

**How to verify**:
1. Review original task description or user request
2. Compare with actual changes made
3. Check if all stated goals achieved
4. Identify any deviations from plan

**Example check**:
```
Original request: "Add JWT authentication with httpOnly cookies"

Implementation review:
✓ JWT generation implemented
✓ Token verification implemented
✓ httpOnly cookies used
✓ Login endpoint created
✓ Logout endpoint created
✗ Missing: Token refresh functionality (acceptable - not in original scope)

Result: PASSED (all core requirements met)
```

**Report**:
```
Phase 1 - Intent Verification: ✅
  Implementation matches original request
  All requirements satisfied
  No unintended side effects
```

### Phase 2: Documentation Check

**Purpose**: Verify dependencies and documentation are current

**Questions to answer**:
- Are libraries/frameworks up to date?
- Any API changes since last use?
- New best practices to follow?
- Deprecated features used?

**How to verify**:
1. Check package.json or requirements.txt for versions
2. Review library changelogs for breaking changes
3. Verify no deprecated APIs used
4. Check for security advisories

**Use**:
```
mcp__plugin_agent-memory_agent-memory__verify_needs_docs(project_id, files_changed)
```

**Returns**:
```json
{
  "needs_docs": true,
  "outdated_libraries": ["jsonwebtoken@8.5.1 (current: 9.0.2)"],
  "breaking_changes": ["Signature verification now async"],
  "security_advisories": []
}
```

**If breaking changes found**:
- Update implementation to match new APIs
- Test thoroughly after updates
- Document changes in memory

**Report**:
```
Phase 2 - Documentation Check: ⚠️
  WARNING: Library 'jsonwebtoken' updated to v9.0.0
  Breaking change: signature verification now async
  Recommendation: Update implementation
```

### Phase 3: Test Execution

**Purpose**: Run tests to verify functionality

**What to run**:
- Unit tests
- Integration tests
- End-to-end tests (if applicable)
- Linting and type checking

**Test execution**:
```bash
# Run test suite
npm test
# or
pytest ./tests
# or
cargo test
```

**In Docker environment**:
```bash
docker exec -it container_name npm test
```

**What to verify**:
- All tests pass
- No flaky tests
- Reasonable execution time
- Coverage meets threshold (typically 80%+)

**Example results**:
```
Unit tests: 45/45 passing (100%)
Integration tests: 12/12 passing (100%)
Coverage: 94% (target: 80%)
Execution time: 2.3s

No failures detected.
```

**Report**:
```
Phase 3 - Test Execution: ✅
  Unit tests: 45/45 passing (100%)
  Integration tests: 12/12 passing (100%)
  Coverage: 94% (target: 80%)
  Execution time: 2.3s
```

**If tests fail**:
- Document failing tests with error messages
- Load debugger skill
- Fix issues before proceeding
- Re-run verification after fixes

### Phase 4: Environment Validation

**Purpose**: Verify application runs correctly in target environment

**Environment checklist**:
- [ ] Application starts successfully
- [ ] No errors in logs
- [ ] Local access works (http://localhost:PORT)
- [ ] Key functionality accessible
- [ ] External access works (if applicable)
- [ ] Environment variables correct
- [ ] Dependencies installed
- [ ] Database connections working
- [ ] External APIs responding

**How to validate**:

1. **Start application**:
   ```bash
   npm start
   # or
   python app.py
   # or
   cargo run
   ```

2. **Check logs**: Look for errors or warnings
   ```bash
   tail -f logs/app.log
   ```

3. **Test endpoints** (if web application):
   ```bash
   curl http://localhost:3000/health
   curl http://localhost:3000/api/protected -H "Authorization: Bearer token"
   ```

4. **Verify database**:
   ```bash
   # Check connection
   psql $DATABASE_URL -c "SELECT 1"
   ```

5. **Check external services**:
   - API endpoints responding
   - Third-party integrations working
   - Authentication services accessible

**Example validation**:
```
✓ Application started on http://localhost:3000
✓ Health check: 200 OK
✓ Database: Connected successfully
✓ Protected route: Requires authentication (401 without token)
✓ Login: Returns JWT token
✓ Protected route with token: 200 OK
✗ External API: Connection timeout (non-blocking)

Result: PASSED (external API issue documented)
```

**Report**:
```
Phase 4 - Environment Validation: ✅
  Application: Running on http://localhost:3000
  Database: Connected successfully
  External APIs: All endpoints responding
  Logs: No errors detected
```

## Using Verification Tool

**Automated verification**:
```
mcp__plugin_agent-memory_agent-memory__task_verify(task_id, commit_hash)
```

**Parameters**:
- `task_id`: Task ID from orchestration
- `commit_hash`: Git commit hash to verify

**Returns complete verification report**:
```json
{
  "status": "passed",
  "phases": {
    "intent": {
      "status": "passed",
      "message": "Implementation matches requirements"
    },
    "docs": {
      "status": "passed",
      "message": "Libraries are current",
      "warnings": []
    },
    "tests": {
      "status": "passed",
      "unit_passed": 45,
      "unit_total": 45,
      "integration_passed": 12,
      "integration_total": 12,
      "coverage": 94
    },
    "environment": {
      "status": "passed",
      "app_running": true,
      "health_checks": ["database", "apis"],
      "issues": []
    }
  },
  "overall": "PASSED"
}
```

## Verification Report Format

### ✅ PASSED Example

```
Verification Complete: PASSED

Phase 1 - Intent Verification: ✅
  Implementation matches original request
  All requirements satisfied
  No unintended side effects

Phase 2 - Documentation Check: ✅
  Libraries are current
  No breaking API changes
  Using latest best practices

Phase 3 - Test Execution: ✅
  Unit tests: 45/45 passing
  Integration tests: 12/12 passing
  Coverage: 94% (target: 80%)
  Execution time: 2.3s

Phase 4 - Environment Validation: ✅
  Application: Running on http://localhost:3000
  Database: Connected successfully
  External APIs: All endpoints responding
  Logs: No errors detected

Overall: IMPLEMENTATION VERIFIED ✅
```

### ❌ FAILED Example

```
Verification Complete: FAILED

Phase 1 - Intent Verification: ✅
  Implementation matches request

Phase 2 - Documentation Check: ⚠️
  WARNING: Library 'jsonwebtoken' updated to v10.0.0
  Breaking change: signature verification now async
  Recommendation: Update implementation

Phase 3 - Test Execution: ❌
  Unit tests: 43/45 passing (2 failures)
  Failures:
    - test_jwt_verification: Expected sync, got Promise
    - test_invalid_token: Timeout after 5s

  Integration tests: 10/12 passing (2 failures)
  Failures:
    - test_auth_middleware: 500 Internal Server Error
    - test_protected_route: Authentication failed

  Coverage: 87%

Phase 4 - Environment Validation: ❌
  Application: NOT RESPONDING on http://localhost:3000
  Error: "JWT verification must be awaited"

Overall: VERIFICATION FAILED ❌

Action Items:
1. Update jwt.utils.ts to use async verifyToken()
2. Update middleware to await verification
3. Fix test timeouts by handling promises
4. Restart application after fixes
5. Re-run verification
```

## Post-Verification Actions

### If PASSED

1. **Store verification results**:
   ```
   /memory store test_result "JWT Authentication Verification" "All phases passed. Unit: 45/45, Integration: 12/12, Coverage: 94%"
   ```

2. **Update documentation** (if needed):
   - Load documenter skill
   - Update README with new features
   - Document API changes

3. **Close task**:
   ```
   mcp__plugin_agent-memory_agent-memory__task_complete(task_id, subtask_id, "Verification passed")
   ```

### If FAILED

1. **Document failures**:
   - Store detailed failure information
   - Note specific errors and stack traces
   - Identify blocking issues

2. **Load debugger skill**:
   - Systematically investigate failures
   - Fix root causes (not symptoms)
   - Add regression tests

3. **Re-run verification**:
   - After fixes, run full verification again
   - Ensure all phases pass
   - Don't skip any phases

## Manual Verification

If automated verification not available:

1. **Review changes manually**:
   ```bash
   git diff HEAD~1 HEAD
   git log -1 --stat
   ```

2. **Run tests manually**:
   ```bash
   npm test
   pytest
   cargo test
   ```

3. **Start application**:
   ```bash
   npm start
   # Test endpoints manually
   ```

4. **Create verification report** following format above

## Best Practices

1. **Never skip phases**: All 4 phases are important
2. **Fix issues immediately**: Don't defer to later
3. **Document failures**: Help future debugging
4. **Store results**: Build verification history
5. **Re-verify after fixes**: Ensure problems resolved
6. **Test in target environment**: Match production setup
7. **Check logs thoroughly**: Hidden issues may lurk

## Common Issues

**Tests pass locally, fail in verification**:
- Check environment differences
- Verify dependencies are same versions
- Check environment variables
- Review test isolation

**Application starts but features don't work**:
- Check configuration
- Verify database migrations ran
- Check API keys and secrets
- Review logs for errors

**Verification takes too long**:
- Optimize test execution
- Run tests in parallel
- Skip long integration tests (document)
- Use faster test environment

## Integration with Orchestration

Verification is **Phase 3** of orchestration workflow:

```
Orchestration → Implementation → Verification → Documentation
```

**In orchestration**:
1. After all subtasks complete
2. After git commit created
3. Run `/verify` or automated verification
4. If passed: proceed to documentation
5. If failed: loop back to debugging

## Success Criteria

Verification is successful when:
- ✅ All 4 phases pass
- ✅ No critical issues found
- ✅ Application runs correctly
- ✅ Tests pass with good coverage
- ✅ Documentation is current

Focus on systematic validation through all 4 phases to ensure implementation quality, correctness, and production readiness.
