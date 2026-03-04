# Contributing to ICS/OT Hardening Framework

Thank you for your interest in contributing! This project depends on community expertise from ICS/OT security professionals around the world.

## Ways to Contribute

- **New Controls** — Add hardening controls for technologies not yet covered
- **Vendor Guides** — Add vendor-specific hardening steps (Siemens, Rockwell, Schneider, etc.)
- **Tools** — Improve existing tools or contribute new automation scripts
- **Bug Reports** — Report inaccurate guidance or broken scripts
- **Translations** — Translate documentation to other languages

## Contribution Process

1. **Fork** the repository
2. **Create a branch**: `git checkout -b feature/siemens-s7-hardening`
3. **Commit your changes**: `git commit -m 'Add Siemens S7-1500 hardening guide'`
4. **Push to your fork**: `git push origin feature/siemens-s7-hardening`
5. **Open a Pull Request** with a clear description of changes

## Content Standards

### For Controls & Guides
- Reference the applicable standard (IEC 62443, NIST SP 800-82, NERC CIP, etc.)
- Include implementation steps that are actionable
- Note any operational risk or caveats for OT environments
- Provide rollback procedures where applicable

### For Tools/Scripts
- Include docstring with description, author, and usage
- Add error handling — OT tools must never crash silently
- Test on isolated/lab environment before submitting
- Add to requirements.txt if new dependencies are needed

### Safety First
> ⚠️ All tool contributions must include a safety disclaimer. OT environments are live production systems. Scripts must default to passive/read-only behavior unless explicitly enabled.

## Code of Conduct

- Be professional and respectful
- Provide context for your suggestions
- Avoid sharing real credential samples, private IP ranges, or real-world vulnerability details

## Contact

**Ali AlEnezi**
- GitHub: [@SiteQ8](https://github.com/SiteQ8)
- Email: [Site@hotmail.com](mailto:Site@hotmail.com)
