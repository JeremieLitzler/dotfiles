# Research: GitHub Free personal accounts with shared private repositories

Research date: 2026-11-23. Primary sources only (docs.github.com, github.com/pricing, GitHub blog/changelog). Anything not confirmed on a primary page is marked UNVERIFIED.

## Short answer

Yes, technically: a personal account on GitHub Free can own unlimited private repositories and invite collaborators. But the model is weak for a team. Collaborators on a personal repo all get write access (no read-only role), there are no fine-grained roles, the repo belongs to one person (bus factor), and the Team-tier controls (required reviewers, code owners, protected branches in private repos) are documented as Team features. A free GitHub Organization (still $0) fixes ownership and roles, and the GitHub for Nonprofits program offers a free GitHub Team plan to eligible organizations, which is the better match than personal-account sharing. SSO is not available on Free or Team per the pricing page (Enterprise only).

## 1. How sharing works on a personal account

- A personal-account repository has only two permission levels, owner and collaborator. Source: https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-user-account-settings/permission-levels-for-a-personal-account-repository
- In private repositories owned by a personal account, collaborators cannot have read-only access, so every collaborator can read and push. Source: same page above.
- Collaborators can fork, manage issues/labels/milestones, create and merge pull requests, edit wikis and releases, publish packages. Only the owner can invite collaborators, change visibility, archive or delete the repo, manage webhooks, deploy keys and security settings. Source: same page above.
- Cap on collaborators for private repos on Free personal: no fixed cap found. The docs say GitHub limits how many people you can invite within a 24-hour period, and suggest creating an organization to add more. The exact number is UNVERIFIED (not stated on the pages fetched). Source: same page above.
- GitHub Free personal is described as "unlimited private repositories with a limited feature set". Source: https://docs.github.com/en/get-started/learning-about-github/githubs-plans
- Bus factor, successor: you can invite one successor to manage your user-owned repositories if you cannot. Successors can archive public repositories, move them to their own account or to an organization, and cannot log into your account. Source: https://docs.github.com/en/repositories/creating-and-managing-repositories/access-to-repositories
- The successor path is documented for public repositories (death certificate after 7 days, or obituary after 21 days). Whether a successor can manage private repositories is UNVERIFIED (the page only mentions public repositories). Source: same page above.
- If the owner deletes the account: GitHub deletes the profile and repository content within 90 days of cancellation, and this cannot be recovered. Content others forked remains. Source: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service (section M.2).
- Ownership of content: "You own Your Content" (the individual, not the nonprofit). Source: GitHub Terms of Service, section D.3, same URL.
- Workaround: transfer the repo to an organization. Existing collaborators keep access when a personal account is converted to an organization. Source: https://docs.github.com/en/account-and-profile/reference/personal-account-reference and https://docs.github.com/en/repositories/creating-and-managing-repositories/access-to-repositories

## 2. GitHub Free feature limits (private repos)

- Actions: $12 USD of included compute per month on Free (personal and organization), not a fixed number of minutes. Source: https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions
- Minutes: github.com/pricing lists 2,000 CI/CD minutes per month on Free (3,000 on Team). Source: https://github.com/pricing
- Actions storage and Packages: 500 MB artifact/Packages storage on Free, 2 GB on Team; cache 10 GB per repository. Compute is drawn from the repository owner's allowance, not the user who triggered the run. Source: the billing page above.
- Without a payment method, usage is blocked once the included compute is used. Source: the billing page above.
- Standard GitHub-hosted runners are free for public repositories, for GitHub Pages and for Dependabot. Standard hosted runners on private repos are metered against the included compute on all plans. Source: the billing page above.
- Per-minute rates (standard runners): Linux 1-core $0.002, Linux 2-core $0.006, Linux arm64 $0.005, Windows 2-core $0.010, macOS $0.062. Source: the billing page above. The pages do not state OS multipliers.
- Minutes from the $12 allowance (arithmetic, not stated on the pages): Linux 2-core 2,000 (matches the pricing page), Windows 2-core 1,200, macOS about 193.
- Artifact storage is shared with GitHub Packages. Cache storage is a separate 10 GB per repository. Source: the billing page above.
- Concurrency on Free: 20 total concurrent jobs, 5 concurrent macOS jobs. Source: https://docs.github.com/en/actions/reference/limits
- Run limits: 6 hours per GitHub-hosted job, 35 days per workflow run, 256 jobs per matrix, 50 re-runs per workflow run. Source: https://docs.github.com/en/actions/reference/limits
- Self-hosted runners are free and consume no included compute, on private repos too. You pay for the machine. Limits: 5 days per job, 24 hours in queue. Sources: the billing page above, https://docs.github.com/en/actions/administering-github-actions/usage-limits-billing-and-administration, https://docs.github.com/en/actions/concepts/runners/about-self-hosted-runners and the limits page above.
- UNVERIFIED: any announced pricing change for self-hosted runners (the changelog was not checked). Checked 2026-11-23, none of the pages show a last-updated date.
- Codespaces: 120 core hours and 15 GB storage per month on Free personal. Source: https://docs.github.com/en/get-started/learning-about-github/githubs-plans
- Pages: Free includes "GitHub Pages in public repositories". Pages and Wikis in private repos are listed as Team features. Sources: githubs-plans page above and https://github.com/pricing
- Required reviewers, multiple reviewers, protected branches, code owners, wikis: listed under GitHub Team's "Advanced tools and insights in private repositories". github.com/pricing lists repository rules, required reviewers and code owners under Team. Sources: githubs-plans page and pricing page above.
- Rulesets: apply "for customers on GitHub Team and GitHub Enterprise plans"; the page does not mention Free. Source: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- Protected branches page: restrictions are available in public repos owned by a Free organization and in all org-owned repos on Team or Enterprise Cloud. It does not state whether private repos on Free personal can use protected branches, UNVERIFIED beyond the Team listing above. Source: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- Dependabot: Free includes Dependabot alerts (pricing page: Dependabot updates). Sources: githubs-plans page and pricing page.
- Code scanning and secret scanning on private repos: not available unless you buy GitHub Code Security / Secret Protection, which require a Team or Enterprise plan. Free on public repos by default. Source: https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security
- Issues and Projects: github.com/pricing lists "Issues & Projects" under Free. Source: https://github.com/pricing
- Wikis in private repos: Team feature per the plans page. Source: githubs-plans page above.

## 3. Terms of Service: one account per person

- "One person or legal entity may maintain no more than one free Account." Source: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service (B.3)
- "Your login may only be used by one person", so shared human logins are not allowed. Source: same, B.3.
- Machine accounts are allowed for automated tasks only; multiple users may direct them but the owner is responsible. Source: same, B.3.
- One personal account per user is therefore the compliant model. Using one account per person for an organization's work is not prohibited in the sections read.
- Organizations: an organization may have multiple owners, but at least one personal account must be an owner; owners manage user access to the organization's data. Source: same, B.1.
- A specific rule against creating accounts "for use by an organization" was not found in sections B.1 and B.3. Other sections were not fully read; treat as UNVERIFIED.

## 4. Free organization and GitHub for Nonprofits

- Free for organizations: unlimited private repositories with a limited feature set, $12 included Actions compute, team access controls for managing groups. Source: https://docs.github.com/en/get-started/learning-about-github/githubs-plans
- Member cap on a Free organization: not stated. The only number is that above 100,000 members some UI and API functionality may degrade. Source: https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations
- Repository roles in organizations: Read, Triage, Moderate, Write, Maintain, Admin. Custom roles are Enterprise Cloud only. Source: https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization
- Whether all six roles apply on a Free organization is UNVERIFIED (the page states only that some features are Enterprise Cloud only).
- Ownership: an organization has multiple owners, so no single-person bus factor. Source: GitHub Terms of Service B.1 above.
- GitHub for Nonprofits: for 501(c)(3) or equivalent organizations (non-governmental, non-academic, non-commercial, non-political). Offer is a free GitHub Team plan, or 25% off GitHub Enterprise Cloud. Source: https://docs.github.com/en/nonprofit/quickstart
- You must be an owner or administrator of the organization to apply; proof of nonprofit status is required. Source: same page.
- Free Team is applied manually by support, allow up to a week. Enterprise coupon expires after three months and is redeemable by one organization. Source: https://docs.github.com/en/nonprofit/troubleshooting/frequently-asked-questions
- Seat limits and renewal terms for the free Team plan: not stated on the pages fetched, UNVERIFIED.
- The discounted-plans page says free Team includes "unlimited private repositories" with unlimited collaborators. Source: https://docs.github.com/en/billing/concepts/discounted-plans
- No subsidy for add-ons such as Copilot. Source: nonprofit FAQ above.
- Team adds: repository rules, required reviewers, code owners, Pages and Wikis in private repos, 3,000 minutes, 2 GB Packages. Source: https://github.com/pricing
- Difference vs personal sharing: organization gives multiple owners, group/team access, role levels, org-owned repos and billing, and the nonprofit route gives Team features at $0. Personal sharing gives none of these.

## 5. Cost and control comparison

Prices: GitHub Team $4 per user per month and Enterprise $21 per user per month (https://github.com/pricing, fetched 2026-11-23). Azure DevOps Basic: 5 free users then $6 per user per month, as given in the question; not re-verified here from a Microsoft source.

| Users | Azure DevOps Basic | GitHub Free personal (shared) | GitHub Free org | GitHub Team (standard) | GitHub Team via Nonprofits |
| --- | --- | --- | --- | --- | --- |
| 5 | $0 (5 free) | $0 | $0 | 5 x $4 = $20 | $0 |
| 10 | (10 - 5) x $6 = $30 | $0 | $0 | 10 x $4 = $40 | $0 |
| 20 | (20 - 5) x $6 = $90 | $0 | $0 | 20 x $4 = $80 | $0 |

Monthly figures in USD. GitHub Enterprise Cloud at $21 per user: 5 = $105, 10 = $210, 20 = $420 (25% nonprofit discount would give $15.75 per user, arithmetic only; per-user price after discount not stated on the pages read).

Control comparison:

- SSO and Entra ID: SAML SSO, SCIM and Enterprise Managed Users are Enterprise features on github.com/pricing. One docs page (about organizations) says SAML SSO is available with Team or Enterprise Cloud, which conflicts with the pricing page; treat Team SSO as UNVERIFIED. Free personal accounts have no SSO. Sources: https://github.com/pricing and https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations
- Audit: Audit Log API and advanced auditing are listed under Enterprise only. Personal-account sharing has no organization audit log (not documented on the pages read). Source: https://github.com/pricing
- Offboarding on personal accounts: the owner removes the collaborator manually per repo; the person keeps their personal account and any clones. Removal by the owner is documented as an owner capability (permission levels page); the clone-retention point is general Git behavior, not a GitHub doc claim.
- Identity: personal accounts belong to individuals, not the nonprofit; the nonprofit cannot reset, recover or disable them.
- Roles: personal repos have owner and collaborator only; no read-only on private repos.
- Bus factor: single owner per repo, one successor with documented public-repo scope.

## Sources

- https://docs.github.com/en/get-started/learning-about-github/githubs-plans
- https://github.com/pricing
- https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-user-account-settings/permission-levels-for-a-personal-account-repository
- https://docs.github.com/en/repositories/creating-and-managing-repositories/access-to-repositories
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/maintaining-ownership-continuity-of-your-personal-accounts-repositories
- https://docs.github.com/en/account-and-profile/reference/personal-account-reference
- https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
- https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions
- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security
- https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations
- https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization
- https://docs.github.com/en/nonprofit/quickstart
- https://docs.github.com/en/nonprofit/troubleshooting/frequently-asked-questions
- https://docs.github.com/en/billing/concepts/discounted-plans
