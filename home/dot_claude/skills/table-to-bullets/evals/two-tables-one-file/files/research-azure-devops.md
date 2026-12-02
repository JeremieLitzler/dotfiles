# Real cost of Azure DevOps for an Azure nonprofit organization

Research date: 2026-11-23. Currency: USD. Prices come from the Azure DevOps pricing page, which states no price date and says prices are "estimates only and are not intended as actual price quotes" ([pricing](https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/)). Re-check the page and the Azure pricing calculator before committing.

## Short answer

- Microsoft has no Azure DevOps-specific nonprofit discount or free license on the pages read. None of the nonprofit pages mention Azure DevOps or a Visual Studio nonprofit offer (see section 2). Absence on those pages is not proof that no offer exists elsewhere, so it is UNVERIFIED beyond the pages read.
- Azure DevOps Services is billed only through an Azure subscription ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)). The nonprofit $2,000/year Azure grant is an Azure Sponsorship, and the FAQ says a sponsorship subscription works if Azure DevOps accepts it and it has no spending limit. This is conditional and should be tested in a real organization.
- The first 5 Basic users are free. Each extra Basic user costs $6/month. A team of 5 pays $0, 10 pays $30/month ($360/year), and 20 pays $90/month ($1,080/year), before any optional extras.
- If the grant credit is accepted for billing, all three examples are covered by the $2,000/year credit (18% and 54% of it for 10 and 20 users). Without the credit, you pay the same amounts by card or invoice.

## 1. Azure DevOps Services pricing

Source for every row unless stated: [Azure DevOps pricing](https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/). Currency USD, no price date on the page.

| Item | Price or grant |
| --- | --- |
| Basic plan, first 5 users | Free |
| Basic plan, each user after the first 5 | $6 per user per month |
| Basic + Test Plans | $52 per user per month, 30-day free trial. The page wording on whether the 5 free users apply is ambiguous, so UNVERIFIED |
| Stakeholders | Free |
| Visual Studio subscribers | Free access, and they do not count against the 5 free users |
| Azure Artifacts | 2 GiB free per organization, then $2 per GiB. Tiers listed: 10-100 GiB at $1/GiB, 100-1,000 GiB at $0.5/GiB, 1,000+ GiB at $0.25/GiB. Exact tier boundaries around 2-10 GiB are not stated precisely, so UNVERIFIED |
| Microsoft-hosted CI/CD | 1 free parallel job, 1,800 minutes per month. Each extra parallel job (unlimited minutes) $40 per month |
| Self-hosted CI/CD | 1 free parallel job, unlimited minutes. Each extra parallel job $15 per month |
| Private repos | Unlimited private Git repos in Basic |

Details from the Learn docs ([parallel jobs](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs?view=azure-devops), page updated 2026-11-03):

- The Microsoft-hosted free tier gives one job of up to 60 minutes per run, 1,800 minutes (30 hours) per month, for private projects. The paid tier allows 360 minutes per job with no monthly limit.
- The self-hosted free tier is granted automatically. The Microsoft-hosted free tier must be enabled by linking the organization to a valid Azure subscription (billing setup). Once billing is configured, the grant applies automatically to private projects.
- Buying the first Microsoft-hosted parallel job still leaves you with one parallel job. It only removes the time limits. To run two jobs at once you must buy two.
- New organizations have a maximum of 25 Microsoft-hosted parallel jobs.
- Rule of thumb from Microsoft: one parallel job for every four to five users.
- The self-hosted free tier also adds one parallel job per active Visual Studio Enterprise subscriber in the organization.
- Public projects are retired. New public projects cannot be created, and existing ones convert to private in 2027 with the same free allocation as private projects.
- The old per-minute hosted plan ($0.05/minute for the first 20 hours after the free tier, then $0.01/minute) still exists only for some earlier customers.

## 2. Nonprofit-specific findings

- Azure grant: eligible nonprofits get $2,000 USD of Azure credits per year, activated as an "Azure $2,000 Sponsorship" in the Nonprofit Hub ([activate the grant](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/claim-activate-nonprofit-azure-grant), page updated 2025-08-11; [offerings](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/nonprofit-offerings-products)).
- Activation conditions: nonprofit eligibility validated, activation by the primary contact on the offer, within 90 days of issuance or the credit might expire ([activate the grant](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/claim-activate-nonprofit-azure-grant)).
- Terms: credit does not roll over, is active for one year, and must be renewed annually. A valid credit card might be required at setup. Microsoft does not increase or extend the grant, and usage beyond it is billed at standard pay-as-you-go pricing. Not meeting Microsoft 365 utilization requirements might make the organization ineligible for renewal ([activate the grant](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/claim-activate-nonprofit-azure-grant)).
- Exclusions: the credit applies only to first-party Azure services and cannot be used for reserved instances, third-party marketplace offers, or support plans ([activate the grant](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/claim-activate-nonprofit-azure-grant)). Azure DevOps is not named as excluded or included.
- Can the grant pay for Azure DevOps? The billing FAQ says: "Try to add the subscription with the Azure Sponsorship Offer. If Azure DevOps accepts the subscription and the subscription has no spending limit, you can use it." Sponsorship subscriptions are also listed as supported subscription types ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)). Whether the nonprofit grant subscription has no spending limit is UNVERIFIED. Test it by setting up billing before relying on it.
- Azure DevOps does not support the Azure Free Trial, Government, or national cloud subscriptions. Visual Studio monthly Azure credits cannot pay for Azure DevOps ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)).
- Azure DevOps nonprofit offer: not mentioned on [offers for nonprofits](https://www.microsoft.com/en-us/nonprofits/offers-for-nonprofits) or [nonprofit offerings](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/nonprofit-offerings-products). The listed offers are Azure grant, Dynamics 365, Power Platform, Microsoft 365 and Copilot, LinkedIn, GitHub, and hardware donations.
- Visual Studio for nonprofits: no offer listed on those two pages. A search summary reported a 2022 Microsoft blog mentioning Visual Studio Pro grants for shared-device scenarios via TechSoup only. I did not open that page, so UNVERIFIED ([blog](https://blogs.microsoft.com/on-the-issues/2022/10/17/cloud-nonprofits-discounts-public-libraries-museums/)).
- Microsoft 365: Business Basic free for up to 300 users, Business Premium $5.50, E3 $9.75, E5 $24 per user per month (paid yearly) ([offers for nonprofits](https://www.microsoft.com/en-us/nonprofits/offers-for-nonprofits)). None of these is documented as including Azure DevOps access.
- GitHub for Nonprofits: GitHub Enterprise and collaboration tools "at reduced cost" ([nonprofit offerings](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/nonprofit-offerings-products)). The Azure DevOps pricing page says Azure DevOps Basic is included at no extra cost with GitHub Enterprise for Entra ID-managed users ([pricing](https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/)). Whether the nonprofit GitHub Enterprise offer carries that benefit is UNVERIFIED. This is the one lead worth checking, because it could make Basic users free.
- Eligibility criteria (country, organization type) are on the [eligibility page](https://www.microsoft.com/en-us/nonprofits/eligibility), which I did not read in full. UNVERIFIED here, and offers vary by country or region.

## 3. Hidden and real costs

- Billing path: all services are billed through Azure and no other Azure services are required ([set up billing](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/set-up-billing-for-your-organization-vs?view=azure-devops)). The Azure subscription must be in the same Microsoft Entra tenant as the Azure DevOps organization.
- Charges start once free limits are exceeded: more than 5 Basic users, Basic + Test Plans, paid parallel jobs, over 2 GB Artifacts, GitHub Advanced Security ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)).
- Grant exhaustion: when the credit runs out or the year ends, the account converts to pay-as-you-go ([activate the grant](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/claim-activate-nonprofit-azure-grant)). The credit is shared across all subscriptions under the billing profile, so VMs and hosting consume the same pool.
- If the billing subscription is canceled, disabled, or the card expires, the organization reverts to the free tier (5 Basic users) and paid users lose access until billing is restored. Removing billing immediately reverts paid quantities to free ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)). This is a real risk if a nonprofit grant lapses unrenewed.
- Billing mechanics: daily proration at 1/31 of a unit per day. Billing for a directly assigned Basic user starts at assignment even if the user never signs in. New users get Stakeholder (free) by default unless you change the default to Basic. Use group rules or remove inactive users to avoid paying for idle seats ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)).
- No purchase orders: Azure DevOps must be bought through an Azure subscription. A Cloud Solution Provider reseller is possible ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)).
- Support: billing support is free. Technical support for Azure DevOps needs a paid Azure support plan (including the Developer plan), and the nonprofit credit cannot pay for support plans ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops), [activate the grant](https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/claim-activate-nonprofit-azure-grant)). Support plan prices are not covered here, UNVERIFIED.
- Hosted-agent minutes: free is 1,800 minutes per month, one job at a time, 60 minutes per run. A self-hosted agent has unlimited minutes, but you pay for the machine that runs it, for example an Azure VM billed to the same credit ([parallel jobs](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs?view=azure-devops)). VM prices are not covered here.
- Entra identity: an organization connected to Microsoft Entra ID authenticates only directory members or guests. An organization not connected to Entra uses Microsoft accounts and lacks centralized identity governance. MFA and conditional access come from Entra ([access with Entra ID](https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/access-with-azure-ad?view=azure-devops)). The Entra license tier needed for conditional access is not stated on that page, UNVERIFIED.
- Data residency: the geography is chosen at organization creation (Australia, Brazil, Canada, Asia Pacific, Europe, India, United Kingdom, United States). Geography moves are temporarily paused ([change geography](https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/change-organization-location?view=azure-devops)). Choose carefully at creation.
- Multiple organizations: default billing gives 5 free users per organization. Multi-organization billing shares 5 free users across all organizations on one subscription and bills each human once ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)).
- Azure DevOps Server (on-premises): pay through Azure month to month. Visual Studio Professional $45 and Enterprise $250 per user per month (each includes a server license and a user CAL), Basic $6 and Basic + Test Plans $52 per user per month for other users. Classic purchasing prices (server license, CAL) are not listed on the page. Currency is not stated, assumed USD, UNVERIFIED ([Server pricing](https://azure.microsoft.com/en-us/pricing/details/devops/server/)). Self-hosted concurrent jobs are not charged on Server ([parallel jobs](https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs?view=azure-devops)). You need at least one Visual Studio subscription (includes the server license) or a classic server license, plus a CAL per user. Each organization includes five free Basic users but no CAL ([billing FAQ](https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops)). Server hardware and admin time are your own cost, not priced here.

## 4. Worked example

Assumptions: USD, prices as shown on the pricing page on 2026-11-23, all users are Basic (none are Visual Studio subscribers), no Test Plans, free pipelines grant only, Artifacts under 2 GiB. Formula: monthly cost = max(0, users - 5) x $6. Annual = monthly x 12 (daily proration at 1/31 makes short months slightly cheaper, so this is an upper bound).

| Users | Paid users | Monthly | Annual | Share of $2,000 grant | Out of pocket if credit accepted | Out of pocket without credit |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 0 | $0 | $0 | 0% | $0 | $0 |
| 10 | 5 | 5 x $6 = $30 | 30 x 12 = $360 | 360 / 2,000 = 18% | $0 | $360 |
| 20 | 15 | 15 x $6 = $90 | 90 x 12 = $1,080 | 1,080 / 2,000 = 54% | $0 | $1,080 |

Optional extras, same assumptions:

- One extra Microsoft-hosted parallel job: $40 x 12 = $480 per year. With 20 users, Microsoft's rule of thumb (one job per four to five users) suggests 4 to 5 jobs, so 3 to 4 extra jobs = $120 to $160 per month ($1,440 to $1,920 per year) if all are Microsoft-hosted. Total for 20 users = $1,080 + ($1,440 to $1,920) = $2,520 to $3,000 per year, which exceeds the $2,000 grant.
- One extra self-hosted parallel job: $15 x 12 = $180 per year, plus the cost of the machine.
- Artifacts: if the first paid GiB costs $2 per month, 5 GiB stored = 3 x $2 = $6 per month ($72 per year). Tier boundary UNVERIFIED.
- Basic + Test Plans: $52 per user per month = $624 per user per year, only for users who need it.
- Stakeholders and Visual Studio subscribers are free, so subtract them from the paid count.

The plain Basic cost is small. The main uncertainties are whether the sponsorship subscription is accepted for Azure DevOps billing, and what else shares the $2,000 pool (VMs, hosting).

## Sources

- Azure DevOps Services pricing: https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/
- Azure DevOps Server pricing: https://azure.microsoft.com/en-us/pricing/details/devops/server/
- Configure and pay for parallel jobs: https://learn.microsoft.com/en-us/azure/devops/pipelines/licensing/concurrent-jobs?view=azure-devops
- Billing FAQs: https://learn.microsoft.com/en-us/azure/devops/organizations/billing/billing-faq?view=azure-devops
- Manage billing for your organization: https://learn.microsoft.com/en-us/azure/devops/organizations/billing/set-up-billing-for-your-organization-vs?view=azure-devops
- Access your organization through Microsoft Entra ID: https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/access-with-azure-ad?view=azure-devops
- Find or change the geography of your organization: https://learn.microsoft.com/en-us/azure/devops/organizations/accounts/change-organization-location?view=azure-devops
- Activate your Azure grant (Microsoft for Nonprofits): https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/claim-activate-nonprofit-azure-grant
- Nonprofit offerings and products: https://learn.microsoft.com/en-us/industry/nonprofit/microsoft-for-nonprofits/nonprofit-offerings-products
- Technology and software grants and discounts for nonprofits: https://www.microsoft.com/en-us/nonprofits/offers-for-nonprofits
- Nonprofit eligibility (not fully read): https://www.microsoft.com/en-us/nonprofits/eligibility
- Microsoft blog on nonprofit discounts (seen only via search summary): https://blogs.microsoft.com/on-the-issues/2022/10/17/cloud-nonprofits-discounts-public-libraries-museums/
