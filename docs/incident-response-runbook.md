# Incident Response Runbook

## Incident Classification

### Severity Levels
- **SEV1 (Critical)**: System down, significant revenue impact, data loss
  - Response time: < 15 minutes
  - On-call engineer + incident commander + relevant teams
  - Escalation: Management notified within 1 hour

- **SEV2 (High)**: Degraded service, partial functionality, moderate impact
  - Response time: < 30 minutes
  - On-call engineer + relevant teams
  - Escalation: Management notified within 2 hours

- **SEV3 (Medium)**: Minor issues, workaround available
  - Response time: < 2 hours
  - On-call engineer
  - Escalation: Notified team lead

- **SEV4 (Low)**: Cosmetic, non-urgent fixes
  - Response time: < 24 hours
  - On-call engineer during business hours

## On-Call Responsibilities

### Primary On-Call Engineer
- Monitor and respond to alerts within defined SLA times
- Triage incidents according to severity classification
- Initiate communication with stakeholders
- Lead incident resolution efforts
- Escalate to secondary on-call when necessary

### Secondary On-Call Engineer
- Available to assist with complex incidents
- Serve as backup when primary is unavailable
- Support post-incident analysis

## Incident Response Process

### Initial Response (0-15 minutes)
1. Acknowledge alert within SLA time
2. Assess severity level based on criteria
3. Determine scope of impact
4. Initiate appropriate communication channels

### Incident Command (15+ minutes)
1. Declare incident with appropriate severity
2. Establish communication channel (Slack, Teams, etc.)
3. Assign incident commander if not primary on-call
4. Begin resolution efforts following runbooks
5. Update stakeholders on status every 15 minutes

### Resolution & Recovery
1. Implement fix or workaround
2. Verify system stability
3. Communicate resolution to stakeholders
4. Document incident in tracking system

### Post-Incident Process
1. Create post-incident report (PIR) within 24 hours
2. Schedule blameless post-mortem within 48 hours
3. Identify action items for improvement
4. Update runbooks and documentation as needed

## Common Incident Scenarios

### Application Downtime
1. Check health endpoints and logs
2. Verify infrastructure status
3. Restart services if needed
4. Scale resources if under load
5. Rollback recent changes if identified as cause

### Database Performance Issues
1. Check database connection pool
2. Monitor query performance
3. Check for long-running queries
4. Review recent schema changes
5. Scale database resources if needed

### Infrastructure Outage
1. Check cloud provider status pages
2. Verify resource availability
3. Check for network connectivity issues
4. Review auto-scaling configuration
5. Switch to backup infrastructure if available

## Communication Templates

### Initial Incident Notification
```
🚨 [SEV-LEVEL] Incident declared: [BRIEF DESCRIPTION]
📋 Status: Under investigation
👥 Commander: [NAME]
💬 Updates: Every 15 minutes
```

### Resolution Update
```
✅ [SEV-LEVEL] Incident resolved: [BRIEF DESCRIPTION]
📊 Impact: [SCOPE AND DURATION]
🔧 Resolution: [HOW IT WAS FIXED]
📋 PIR: [LINK TO POST-INCIDENT REPORT]
```

## Escalation Matrix

| Time Elapsed | Action |
|--------------|--------|
| 15 min | Escalate to senior engineer |
| 30 min | Escalate to engineering manager |
| 60 min | Escalate to VP of Engineering |
| 2 hours | Escalate to CTO |

## On-Call Schedule

### Rotation Schedule
- Primary: 1 week rotation
- Secondary: 1 week rotation (different from primary)
- Weekends covered by primary on-call

### Handover Process
1. Review open incidents
2. Transfer monitoring access
3. Share context on any ongoing issues
4. Confirm contact information
5. Update on-call calendar

## Tools & Resources

- Monitoring: [Monitoring tool name]
- Communication: [Slack channels or similar]
- Documentation: [Runbook location]
- Alerting: [PagerDuty or similar]
- Incident tracking: [Jira, ServiceNow, etc.]