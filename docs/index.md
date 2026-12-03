<style>
.libutton {
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 2px;
    text-align: center;
    outline: none;
    text-decoration: none !important;
    color: #ffffff !important;
    width: 180px;
    height: 24px;
    border-radius: 12px;
    background-color: #0A66C2;
    font-family: Verdana, "SF Pro Text", Helvetica, sans-serif;
}
</style>

# Practical Enterprise IT Solutions: AI, Azure, Microsoft 365, SAP and More

Hands-on write-ups of real production projects: AI agents and MCP servers, IT operations and security, Azure and Fabric, Microsoft 365 and email security, SAP and UKG integrations, Cisco Meraki and monitoring, Active Directory and everyday IT automation.

<div style="display:flex;gap:8px;flex-wrap:wrap;">
<a class="libutton" href="about/">About me</a>
<a class="libutton" href="https://www.linkedin.com/in/munish-sethi-a1a96b3" target="_blank">Follow me on LinkedIn</a>
</div>

---

## <span aria-hidden="true">🤖</span> AI
- [Data Analysis with LLM via MCP Server - Part 1](ai-claude-mcp-analytic-server-part1.md)
- [Data Analysis with LLM via MCP Server - Part 2](ai-claude-mcp-analytic-server-part2.md)
- [Data Analysis with LLM via MCP Server - Part 3](ai-claude-mcp-analytic-server-part3.md)
- [Data Analysis with LLM via MCP Server - Part 4](ai-claude-mcp-analytic-server-part4.md)
- [Building an Enterprise Multi-Agent AI System with Microsoft Teams](ai-multi-agent.md)
- [From a Custom Multi-Agent Bot to Azure AI Foundry - Part 1 (Architecture, Components and Why I Moved)](ai-foundry-agent-part1.md)
- [From a Custom Multi-Agent Bot to Azure AI Foundry - Part 2 (Step-by-Step Build)](ai-foundry-agent-part2.md)
- [Exposing OneStream Financial Data to an LLM — Live CEO/CFO Analytics via MCP](ai-claude-mcp-onestream-mcp-financial-analytics.md)
- [SAP + AI: Did Moving to SaaS Quietly Cost Us Our Ability to Use AI on Our Own ERP Data?](ai-sap-mcp-onprem-vs-cloud.md)
- [Rebuilding a Production Azure Hub with an AI Agent - Part 1 (Why, Guardrails and Approach)](ai-azure-hub-rebuild-part1.md)
- [Rebuilding a Production Azure Hub with an AI Agent - Part 2 (Rehearsal and Cutover Night)](ai-azure-hub-rebuild-part2.md)
---

## <span aria-hidden="true">🛡️</span> IT Operations & Security
- [Build vs. Buy: An IT Operations and Security Dashboard in a Week - Part 1 (Architecture)](it-dashboard-build-vs-buy-part1.md)
- [Build vs. Buy: An IT Operations and Security Dashboard in a Week - Part 2 (Findings & Exceptions)](it-dashboard-build-vs-buy-part2.md)

---

## <span aria-hidden="true">🔷</span> Azure
- [Certificate Based Authentication](azure-ad-certificate.md)
- [Query Recovery Services Vault](azure-query-recovery-services-vault.md)
- [Download Subscription Bill](azure-billing.md)
- [Download Azure Resource Listing](azure-resources.md)
- [Entra Users, User Groups and License assignments](azure-ad-user.md)
- [Entra User Devices](azure-ad-user-devices.md)
- [Orchestrating Scheduled Jobs (Container Instances)](azure-container-schedule.md)
- [DevOps Build Container](devops-build-container.md)
- [DevOps Deploy Container IaC](devops-deploy-container-iac.md)
- [Building and Publishing a Custom Image - Part 1](avd-custon-image-compute-gallery-part1.md)
- [Deploying Azure Virtual Desktop (AVD) Desktops - Part 2](avd-publish-part2.md)
- [Cleanup Obsolete FSLogix Profiles](avd-cleanup-obsolete-fsLogix-profiles.md)
- [Business Continuity Program / Disaster Recovery - Part 1](azure-bcpdr-part1.md)
- [Business Continuity Program / Disaster Recovery - Part 2](azure-bcpdr-part2.md)
- [Business Continuity Program / Disaster Recovery - GitHub Action](azure-bcpdr-github-action.md)
- [DevOps Deploy Container Github Actions](devops-deploy-container-github-action.md)
- [Restore VM from RSV Backup - Part 1](azure-restore-from-backup-part1.md)
- [Restore VM from RSV Backup - Part 2](azure-restore-from-backup-part2.md)

---

## <span aria-hidden="true">🏭</span> Fabric
- [Warehouse data import](fabric-wharehouse-fact-import.md)

---

## <span aria-hidden="true">🌐</span> Cisco Meraki, Nagios XI & Manage Engine
- [Cisco Meraki Unused Devices](meraki-unused-device-sync.md)
- [Cisco Meraki Devices Discovery and Nagios Integration](meraki-nagios-device-sync.md)
- [Integrating Monitoring System with ITSM System](monitoring-itsm-integration.md)
- [Deploying Cisco Meraki vMX](meraki-vm-deployment.md)

---

## <span aria-hidden="true">🏢</span> Microsoft 365
- [Outlook Actionable Adaptive Card - Part 1](adaptive-card-consultant-review-part1.md)
- [Outlook Actionable Adaptive Card - Part 2](adaptive-card-consultant-review-part2.md)
- [SharePoint Sites Enumeration](sharepoint-sites-enumeration.md)
- [SharePoint Document Library Enumeration](sharepoint-site-library-enumeration.md)
- [SharePoint Document Library Copy to Azure File Share](sharepoint-site-library-to-azure-fileshare.md)
- [Get all Teams Phone Assignment(s)](teams-user-number-assignment.md)
- [Deprovision User](deprovision-user.md)
- [Tenant Allow Block List - False Positive](tenantallowblocklist.md)
- [O365 and Proofpoint Essentials - Part 1](email-o365-proofpoint-part1.md)
- [O365 and Proofpoint Essentials - Part 2](email-o365-proofpoint-part2.md)
- [O365 and Proofpoint Essentials - Part 3](email-o365-proofpoint-part3.md)
- [O365 and Proofpoint Essentials - Part 4](email-o365-proofpoint-part4.md)
- [O365 and Proofpoint Essentials - Part 5](email-o365-proofpoint-part5.md)
- [O365/Excel Automation via SPO](spo-o365_excel_automation.md)
- [Migrating from Amazon WorkMail to Microsoft 365 - Part 1 (Tenant Setup & Mailbox Migration)](email-workmail-to-m365-part1.md)
- [Migrating from Amazon WorkMail to Microsoft 365 - Part 2 (DNS Cutover, Catch-All & Cleanup)](email-workmail-to-m365-part2.md)
- [New Outlook for Windows: The All Accounts View (and a Classic Outlook Style)](email-o365-new-outlook-features.md)

---

## <span aria-hidden="true">🏭</span> SAP
- [Setup PyRFC in your Container](sap-rfc-python-container.md)
- [Calling SAP RFC Function Modules from Python](sap-rfc-python.md)
- [Concur Expense Report Aggregation](sap-concur-expense-reports-aggregation.md)
- [Automating SAP System Start/Stop Operations](sap-system-start-stop.md)

---

## <span aria-hidden="true">👥</span> UKG
- [Secure File Transfer with UKG Dimensions](ukg-sftp-file-transfer.md)
- [Employee Verification via API](ukg-api-employee-verification.md)
- [Automating Integration Execution and Dataview extract](ukg-api-integration-and-dataview.md)

---

## <span aria-hidden="true">🏛️</span> Active Directory Domain Services
- [Create User and assign groups](adds-user-creation.md)
- [Update User](adds-user-update.md)

---

## <span aria-hidden="true">🔧</span> Miscellaneous
- [Proofpoint User Management](proofpoint-user-management.md)
- [Understanding DMARC/Spoofing, O365 with ProofPoint](proofpointo365connector.md)
- [Clean GitHub Deployments](github-clean-deployments.md)
- [Smart Home Automation with Home Assistant](smart-home-automation.md)