# Research: GitLab.com Free personal accounts with shared private projects

Research date: 2026-11-23. Primary sources only (docs.gitlab.com, about.gitlab.com, handbook.gitlab.com). Anything not confirmed on a primary page is marked UNVERIFIED. Pages show no last-updated date.

## Short answer

Yes, technically, and with fewer structural limits than GitHub: a project in a personal namespace can have members with the standard roles, a project can be transferred to a group by its Owner, and the 5-user limit of GitLab.com Free is documented as applying to private top-level groups, not to personal namespaces. But the model is still weak for a team: the project belongs to one person (deleting that user deletes the personal projects), CI is 400 compute minutes per month per namespace (so one owner's pool), required approvals, code owners and push rules are Premium, and there is no SSO. The better fit is the GitLab for Nonprofits program: a free Ultimate license for one year, up to 20 seats, for a registered 501(c)(3) or equivalent in good standing (no open source requirement on the join page; political and religious organizations are generally avoided; approval is at GitLab's discretion and first-come first-served). A generic registered nonprofit can qualify; an unregistered one cannot. Compared with GitHub, GitLab Free has more compute-limited CI (400 vs 2,000 minutes) but self-managed runners are the escape hatch on both.

## 1. How sharing works on a personal namespace

- Projects created by a user live in the user's personal namespace; you cannot create subgroups in a personal namespace, and groups you belong to do not inherit your personal namespace permissions. Source: https://docs.gitlab.com/user/namespace/
- Members are invited by a Maintainer or Owner, by username or by email, with a default or custom role and an optional expiry date. Source: https://docs.gitlab.com/user/project/members/
- Roles: the page says roles can be assigned up to the inviter's own role, and that "The Owner role can be added for the group only". The page does not state a separate role list for personal-namespace projects, so whether every role (Guest, Reporter, Developer, Maintainer) is assignable there is UNVERIFIED from the page text; the mechanism is the same project-member mechanism, which suggests yes. Sources: https://docs.gitlab.com/user/project/members/ and https://docs.gitlab.com/user/permissions/
- Personal namespace owners appear as Maintainer on their own projects but have Owner-level permissions; new projects show them as Owner. Source: https://docs.gitlab.com/user/permissions/
- Guest role applies to private and internal projects only; Guests cannot push code or access the repository. Minimal Access is Premium and Ultimate only. Source: https://docs.gitlab.com/user/permissions/
- Difference from GitHub: GitHub personal repos have only owner and collaborator (all write, per the GitHub file). GitLab project membership is role-based, so read-only Reporter access is documented as a project-member feature (role list in the permissions page).
- Member cap on private projects in personal namespaces: the member pages do not state any cap. UNVERIFIED (the 5-user limit page excludes personal namespaces, see section 2). Sources: https://docs.gitlab.com/user/project/members/ and https://docs.gitlab.com/user/free_user_limit/
- Removing a member: Maintainer or Owner removes direct members. Existing forks keep receiving upstream changes and webhooks keep firing, so check them on private projects. Source: https://docs.gitlab.com/user/project/members/
- Transfer to a group: a project Owner can transfer a project from a personal namespace to a group in Settings > General > Advanced. Requirements: Owner on the project, Maintainer or Owner in the destination group, project creation enabled in the group. Direct members and their roles transfer with the project; inherited members lose access unless they are in the destination group. Source: https://docs.gitlab.com/user/project/working_with_projects/
- Bus factor, owner deletes or leaves: deleting a user deletes the projects in the user's namespace (they are not moved to the Ghost User). Source: https://docs.gitlab.com/user/profile/account/delete_account/
- "Delete user" is refused if the user is the sole owner of a group; "Delete user and contributions" also removes groups where they are the sole direct Owner, with their projects. Source: same page.
- Whether a blocked user's personal projects stay accessible is not stated. UNVERIFIED. Source: same page.
- No documented successor mechanism for personal projects was found on the pages read. UNVERIFIED.

## 2. GitLab.com Free tier limits

- 5 users per top-level group on Free. Source: https://about.gitlab.com/pricing/
- Scope of that limit: newly created top-level namespaces with private visibility. It does not apply to public top-level groups, personal namespaces ("public by default"), paid tiers, or GitLab for Open Source, Education and Startups programs. Over the limit, a private top-level namespace becomes read-only (no new writes to repositories, LFS, packages, registries). Source: https://docs.gitlab.com/user/free_user_limit/
- Caveat: the page says personal namespaces are excluded and are public by default. It does not say explicitly what applies to a personal namespace with private projects and many members; treat the absence of a limit there as documented-by-exclusion, UNVERIFIED in practice. Source: same page.
- The same page notes that moving a personal project into a group lets you have more than five users, which is contradictory wording against the group limit; treat as UNVERIFIED and test before relying on it. Source: same page.
- Compute: 400 compute minutes per month on Free. Premium 10,000, Ultimate 50,000. Source: https://about.gitlab.com/pricing/
- Per namespace: usage counts against the job's top-level namespace; a personal project uses the owner's namespace quota. Source: https://docs.gitlab.com/ci/pipelines/compute_minutes/
- Cost factors (minutes = seconds / 60 x factor): Linux small 1, medium 2, large 3, xlarge 6, 2xlarge 12; macOS and Windows runners are Beta. Source: same page.
- Free hosted Linux runners: small amd64 (2 vCPU, 8 GB, default for untagged jobs), medium amd64 (4 vCPU, 16 GB), small arm64. Larger sizes are Premium and Ultimate. Source: https://docs.gitlab.com/ci/runners/hosted_runners/linux/
- Arithmetic from the page factors (not stated on the pages): 400 minutes = 400 small-runner minutes or 200 medium-runner minutes.
- Extra minutes can be bought; they are used after the monthly quota and roll over. Source: compute minutes page above.
- Storage: 10 GiB adjustable storage on Free (pricing page); repository size limit including LFS 10 GiB on Free, 500 GiB on Premium and Ultimate. Sources: https://about.gitlab.com/pricing/ and https://docs.gitlab.com/user/gitlab_com/
- Whether the 10 GiB storage is per namespace: the pricing page does not say. UNVERIFIED.
- Jobs: 500 jobs per pipeline and 500 in active pipelines on Free. Maximum compressed artifact size 1 GB, default expiry 30 days. Source: https://docs.gitlab.com/user/gitlab_com/
- Concurrent jobs and per-job timeout on Free: not stated on the pages read. UNVERIFIED.
- Self-hosted runners: documented as an alternative on Free (project runners, group runners, or self-managed runners), and the identity-verification error page lists "use project or group runners" as the way out. No fee is stated on the runner pages. "Free and unlimited" is not stated explicitly, UNVERIFIED. Sources: https://docs.gitlab.com/ci/debugging/ and https://docs.gitlab.com/ci/runners/runners_scope/
- Package registry: Free, Premium, Ultimate. Container registry and Pages are both "Tier: Free, Premium, Ultimate" (verified 2026-11-23). Pages site max size 1 GB. Sources: https://docs.gitlab.com/user/packages/package_registry/, https://docs.gitlab.com/user/packages/container_registry/, https://docs.gitlab.com/user/project/pages/ and https://docs.gitlab.com/user/gitlab_com/
- Protected branches: Free. On Free only role-based "Allowed to merge" and "Allowed to push and merge"; adding users or groups, and Require Code Owner approval, are Premium and Ultimate. Source: https://docs.gitlab.com/user/project/repository/branches/protected/
- Merge request approvals: available on Free but optional only (any Developer or above can approve, merging is not blocked). Required approval rules and code owners are Premium and Ultimate. Source: https://docs.gitlab.com/user/project/merge_requests/approvals/
- Push rules: Premium and Ultimate. Source: https://docs.gitlab.com/user/project/repository/push_rules/
- Secret detection: listed Free, Premium, Ultimate. SAST: basic scanning with open-source analyzers and the downloadable JSON report on Free; MR reports, vulnerability management, cross-file Advanced SAST are Ultimate. Sources: https://docs.gitlab.com/user/application_security/secret_detection/ and https://docs.gitlab.com/user/application_security/sast/
- Wikis are "Tier: Free, Premium, Ultimate" (verified). Source: https://docs.gitlab.com/user/project/wiki/. Issues and boards on Free: still UNVERIFIED.
- SAML SSO for groups: "Tier: Premium, Ultimate" (verified, not on Free). Source: https://docs.gitlab.com/user/group/saml_sso/
- Audit events: "Tier: Free, Premium, Ultimate", but "Successful sign-in events are the only audit events available at all tiers"; group and project audit events are Premium and Ultimate (verified). Source: https://docs.gitlab.com/user/compliance/audit_events/
- Job timeout: project setting, "Default is 60 minutes" and "Must be 10 minutes or more, and less than one month" (verified generally; GitLab.com Free-specific limit still UNVERIFIED). Source: https://docs.gitlab.com/ci/pipelines/settings/

## 3. Terms and identity verification

- Free tier use is governed by the Subscription Agreement, and service use by the Acceptable Use Policy. Source: https://about.gitlab.com/terms/
- One account per person, shared accounts, creating accounts for others: the Terms index page does not state these, and the Website Terms of Use text read did not include account rules (the body of the 230,000-character page was not found). UNVERIFIED. Treat one account per person as the safe assumption. Sources: https://about.gitlab.com/terms/ and https://handbook.gitlab.com/handbook/legal/policies/website-terms-of-use/
- Identity verification on new accounts: email for all users, phone number (one-time code) for medium-risk, credit card for high-risk (not stored, not charged). Source: https://docs.gitlab.com/security/identity_verification/
- Using GitLab-hosted runners on a free plan can show "Identity verification is required in order to run CI jobs": depending on risk score you verify email, phone or add a payment method. Workarounds listed: upgrade, buy compute minutes, use project or group runners, or self-managed runners. Source: https://docs.gitlab.com/ci/debugging/
- Pricing page states Free has "no credit card required" in general, which is consistent with risk-based verification. Source: https://about.gitlab.com/pricing/

## 4. GitLab for Nonprofits

- Program: GitLab for Nonprofits, free licenses for registered nonprofits. Source: https://about.gitlab.com/solutions/nonprofit/
- Eligibility: registered 501(c)(3) or jurisdictional equivalent, in good standing, aligned with GitLab's Values, registered with a government or authorized agency; vetted through GoodStack; GitLab has sole discretion. Source: https://about.gitlab.com/solutions/nonprofit/join/
- Benefit: a free Ultimate license for one year, SaaS or self-managed; annual renewal, program requirements may change; renewal must be claimed by the person who created the subscription in the Customer Portal. Source: same page.
- Seats: up to 20; more than 20 by contacting nonprofits@gitlab.com, case by case. Source: same page.
- Excluded: unregistered organizations; political or religious nonprofits generally avoided; GitLab support is not included. Source: same page.
- No open source license requirement appears on the join page. This differs from GitLab for Open Source, which is a separate program with public projects (discount factors for open source are documented on the compute minutes page, program terms not fetched). Source: https://docs.gitlab.com/ci/pipelines/compute_minutes/
- Capacity: first come first served each year until a donation limit is reached, then applications close. Source: https://about.gitlab.com/solutions/nonprofit/
- Education program terms: not fetched, UNVERIFIED.
- Does a generic nonprofit qualify? Yes if it is a registered 501(c)(3) or equivalent in good standing and not political or religious oriented; otherwise no. Whether non-US equivalents are accepted case by case is stated as "jurisdictional equivalent" but the exact list is UNVERIFIED.

## 5. Cost and control comparison

Prices: GitLab Premium $29 per user per month billed annually; Ultimate custom pricing only (https://about.gitlab.com/pricing/, fetched 2026-11-23). GitHub Team $4 per user per month (from the GitHub research file, https://github.com/pricing). Azure DevOps Basic: 5 free users then $6 per user per month, as given in the question, not re-verified here.

| Users | Azure DevOps Basic | GitHub Free personal (shared) | GitHub Team | GitLab Free personal namespace (shared) | GitLab Free private group | GitLab Premium | GitLab Nonprofits (Ultimate) |
|---|---|---|---|---|---|---|---|
| 5 | $0 (5 free) | $0 | 5 x $4 = $20 | $0 | $0 | 5 x $29 = $145 | $0 |
| 10 | (10 - 5) x $6 = $30 | $0 | 10 x $4 = $40 | $0 | not allowed (over 5, read-only) | 10 x $29 = $290 | $0 |
| 20 | (20 - 5) x $6 = $90 | $0 | 20 x $4 = $80 | $0 | not allowed | 20 x $29 = $580 | $0 (20 seats is the cap) |

Monthly figures in USD. Premium is billed annually: 5 users = $1,740 per year, 10 = $3,480, 20 = $6,960 (arithmetic).

Control comparison:

- SSO: SAML SSO is Premium and Ultimate only (https://docs.gitlab.com/user/group/saml_sso/). Personal namespaces have no group-level SSO by nature (SSO is configured on groups). Identity: personal accounts belong to individuals, not the nonprofit.
- Audit: only successful sign-in events are available on all tiers; group and project audit events are Premium and Ultimate (https://docs.gitlab.com/user/compliance/audit_events/). Personal namespaces have no group audit events (not documented otherwise).
- Offboarding on personal projects: the owner removes the member per project. Forks and webhooks persist after removal (documented), and clones persist (general Git behavior).
- Roles: GitLab personal projects use role-based membership (better than GitHub). Required approvals, code owners, user or group based branch protections and push rules need Premium or Ultimate, so on Free there is no enforced review gate.
- CI: 400 minutes per owner namespace on Free is a bottleneck for a shared project (all runs consume the owner's pool); self-managed runners avoid it.
- Bus factor: deleting the owner removes the personal projects; mitigate by transferring projects to a group (Owner can do it) before the owner leaves, but a Free private group is limited to 5 users.
- Best fit: apply to GitLab for Nonprofits, which gives Ultimate up to 20 seats, then hold projects in a group so ownership is not tied to a person.

## Sources

- https://about.gitlab.com/pricing/
- https://about.gitlab.com/solutions/nonprofit/
- https://about.gitlab.com/solutions/nonprofit/join/
- https://about.gitlab.com/terms/
- https://handbook.gitlab.com/handbook/legal/policies/website-terms-of-use/
- https://docs.gitlab.com/user/free_user_limit/
- https://docs.gitlab.com/user/namespace/
- https://docs.gitlab.com/user/permissions/
- https://docs.gitlab.com/user/project/members/
- https://docs.gitlab.com/user/project/working_with_projects/
- https://docs.gitlab.com/user/profile/account/delete_account/
- https://docs.gitlab.com/user/gitlab_com/
- https://docs.gitlab.com/ci/pipelines/compute_minutes/
- https://docs.gitlab.com/ci/runners/hosted_runners/linux/
- https://docs.gitlab.com/ci/runners/runners_scope/
- https://docs.gitlab.com/ci/debugging/
- https://docs.gitlab.com/security/identity_verification/
- https://docs.gitlab.com/user/project/merge_requests/approvals/
- https://docs.gitlab.com/user/project/repository/branches/protected/
- https://docs.gitlab.com/user/project/repository/push_rules/
- https://docs.gitlab.com/user/application_security/secret_detection/
- https://docs.gitlab.com/user/application_security/sast/
- https://docs.gitlab.com/user/packages/package_registry/
