# RB-APP1: Service Restart

## Metadata
- **Runbook ID**: RB-APP1-Service-Restart
- **Application**: APP1
- **Procedure**: Service Restart
- **Created**: 2026-07-28
- **Last Updated**: 2026-07-28
- **Version**: 1.0

## Purpose
Safely restart the APP1 service to clear stale connections or apply configuration changes.

## Prerequisites
- SSH access to application server
- Service account credentials
- Monitoring access to verify restart
- Change ticket approved (if during production hours)

## Scope
- **In Scope**: APP1 service restart on production servers
- **Out of Scope**: Database restart, infrastructure changes

## Procedure

### Step 1: Pre-Restart Checks
**Description**: Verify system health and prepare for restart

**Actions**:
1. Check current service status: `systemctl status app1-service`
2. Check active connections: `netstat -an | grep :8080 | wc -l`
3. Review recent logs for errors: `tail -100 /var/log/app1/application.log`
4. Verify no active incidents for APP1
5. Notify stakeholders of planned restart

**Validation**: Service running, no critical errors in logs, stakeholders notified

**Expected Result**: Service status confirmed, stakeholders aware

**Rollback**: N/A (preparation step)

### Step 2: Graceful Shutdown
**Description**: Stop the service gracefully to allow in-flight requests to complete

**Actions**:
1. Stop accepting new requests (if load balancer in use)
2. Graceful stop: `systemctl stop app1-service`
3. Wait for shutdown to complete (max 60 seconds)
4. Verify service stopped: `systemctl status app1-service`

**Validation**: Service status shows "inactive"

**Expected Result**: Service stopped cleanly

**Rollback**: If shutdown fails, use force stop: `systemctl kill app1-service`

### Step 3: Configuration Verification (if applicable)
**Description**: Verify configuration changes before restart

**Actions**:
1. Backup current configuration: `cp /etc/app1/config.yml /etc/app1/config.yml.bak`
2. Verify new configuration syntax: `app1-config-validator /etc/app1/config.yml`
3. Review configuration changes

**Validation**: Configuration valid, backup created

**Expected Result**: Configuration verified and backed up

**Rollback**: Restore backup: `cp /etc/app1/config.yml.bak /etc/app1/config.yml`

### Step 4: Service Start
**Description**: Start the service

**Actions**:
1. Start service: `systemctl start app1-service`
2. Wait for startup to complete (max 120 seconds)
3. Verify service status: `systemctl status app1-service`
4. Check service logs: `tail -50 /var/log/app1/application.log`

**Validation**: Service status shows "active (running)", no errors in logs

**Expected Result**: Service running successfully

**Rollback**: If service fails to start, restore configuration and retry

### Step 5: Post-Restart Validation
**Description**: Verify service is functioning correctly

**Actions**:
1. Check health endpoint: `curl http://localhost:8080/health`
2. Check application metrics: `curl http://localhost:8080/metrics`
3. Verify database connectivity: Check logs for successful connection
4. Run smoke tests: `./smoke-tests.sh`
5. Enable new requests (if load balancer in use)

**Validation**: Health endpoint returns 200, smoke tests pass

**Expected Result**: Service fully operational

**Rollback**: If validation fails, investigate logs and roll back configuration

## Post-Procedure Validation
- Service status: Active and running
- Health endpoint: Returning 200 OK
- Database connectivity: Established
- Smoke tests: All passing
- No errors in application logs

## Troubleshooting
| Issue | Possible Cause | Resolution |
|-------|----------------|------------|
| Service fails to stop | Process hung | Use `systemctl kill app1-service` |
| Service fails to start | Configuration error | Restore backup configuration |
| Health check fails | Database not ready | Wait for database or check connectivity |
| High error rate after restart | Configuration issue | Roll back configuration changes |

## Escalation Criteria
Escalate to L2 if:
- Service fails to start after 3 attempts
- Configuration rollback does not resolve issues
- Database connectivity cannot be established
- Errors persist after restart

## Related KIs
- KI-APP1-001: Database Connection Pool Exhaustion

## Related Runbooks
- RB-APP1-Database-Pool-Adjustment

## References
- Application documentation: /docs/app1/operations.md
- Configuration reference: /docs/app1/config.md

## Change History
| Date | Version | Changes | Owner |
|------|---------|---------|-------|
| 2026-07-28 | 1.0 | Initial version | AI Assistant |
