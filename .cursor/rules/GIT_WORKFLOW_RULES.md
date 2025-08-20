# Git Workflow Rules

## Overview
This document outlines the standard Git workflow for Python FastAPI projects, ensuring consistent and proper version control practices.

## Branch Strategy
- **main**: Production-ready code
- **dev**: Development branch for active work
- **feature/***: Feature branches for specific features
- **hotfix/***: Hotfix branches for urgent production fixes

## Complete Workflow Process

### 1. Pre-Commit Checklist
Before committing, ensure:
- [ ] All changes are working as expected
- [ ] No console errors or warnings
- [ ] Code follows project conventions
- [ ] No sensitive data is being committed
- [ ] All necessary files are staged
- [ ] Project passes all tests without errors
- [ ] No confidential information (API keys, passwords, tokens) is being committed
- [ ] No database credentials or connection strings are exposed
- [ ] No personal information or user data is included
- [ ] `.gitignore` file is properly configured and up to date
- [ ] No files that should be ignored are accidentally staged

### 2. Pre-Commit Testing
Before staging changes, ensure the project passes all tests:
```bash
# Navigate to tests directory
cd NumbersMadeEasy/apps/api/tests/

# Run tests to check for errors
poetry run pytest

# Or run with coverage
poetry run pytest --cov=app

# Or run specific test files
poetry run pytest test_auth.py
poetry run pytest test_main.py

# Check for any test failures and fix them before proceeding
```

### 3. Staging Changes
```bash
# Check what files will be staged
git status

# Stage all changes
git add .

# Or stage specific files
git add <filename>

# Verify what's staged (check for unwanted files)
git status

# Check if any ignored files are accidentally staged
git diff --cached --name-only | grep -E "\.(log|tmp|temp|bak|pyc|__pycache__|\.env|\.venv)"
```

### 4. Committing Changes

#### Commit Message Format
Follow the conventional commit format:
```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

#### Commit Types
- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, etc.)
- **refactor**: Code refactoring
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

#### Examples
```bash
# Feature commit
git commit -m "feat(auth): add JWT authentication middleware"

# Bug fix commit
git commit -m "fix(api): resolve database connection timeout issue"

# Documentation commit
git commit -m "docs(readme): update API endpoint documentation"

# Style commit
git commit -m "style(api): format code with black"

# Refactor commit
git commit -m "refactor(api): restructure user endpoints for better performance"
```

#### Best Practices for Commit Messages
- Use present tense ("add" not "added")
- Use imperative mood ("move" not "moves")
- Keep the first line under 50 characters
- Capitalize the first letter
- Don't end with a period
- Be descriptive but concise

### 5. Pushing Changes
```bash
# Push to current branch
git push

# Push to specific branch
git push origin <branch-name>

# Push with upstream tracking (first time)
git push -u origin <branch-name>
```

### 6. Merging with Main

#### Option A: Pull Request (Recommended)
1. **Create Pull Request**
   ```bash
   # Ensure you're on dev branch
   git checkout dev
   
   # Push latest changes
   git push origin dev
   ```

2. **Create PR on GitHub/GitLab**
   - Go to repository on GitHub/GitLab
   - Click "New Pull Request"
   - Set base branch as `main`
   - Set compare branch as `dev`
   - Add description of changes
   - Request review if needed

3. **Merge via Web Interface**
   - Review the PR
   - Resolve any conflicts
   - Click "Merge pull request"
   - Delete the branch if prompted

#### Option B: Direct Merge (Use with caution)
```bash
# Switch to main branch
git checkout main

# Pull latest changes
git pull origin main

# Merge dev into main and give comment if needed
git merge dev

# Push to main
git push origin main
```

### 7. Switching Back to Dev
```bash
# Switch to dev branch
git checkout dev

# Pull latest changes (if others have pushed)
git pull origin dev

# Verify you're on dev
git branch
```

## Complete Workflow Example

```bash
# 1. Pre-commit testing
cd NumbersMadeEasy/apps/api/tests/
poetry run pytest

# 2. Check gitignore and stage changes
git status
git add .

# 3. Verify no unwanted files are staged
git diff --cached --name-only | grep -E "\.(log|tmp|temp|bak|pyc|__pycache__|\.env|\.venv|\.pytest_cache|\.coverage)"

# 4. Commit with proper message
git commit -m "feat(users): add user management endpoints"

# 5. Push to dev
git push origin dev

# 6. Switch to main
git checkout main

# 7. Pull latest main
git pull origin main

# 8. Merge dev into main and give a comment if needed
git merge dev

# 9. Push to main
git push origin main

# 10. Switch back to dev
git checkout dev

# 11. Pull latest dev (if others have pushed)
git pull origin dev
```

## Conflict Resolution

### If Merge Conflicts Occur
1. **Identify conflicts**
   ```bash
   git status
   ```

2. **Open conflicted files** and resolve manually
   - Look for `<<<<<<<`, `=======`, `>>>>>>>` markers
   - Choose which changes to keep
   - Remove conflict markers

3. **Stage resolved files**
   ```bash
   git add <resolved-file>
   ```

4. **Complete the merge**
   ```bash
   git commit -m "merge: resolve conflicts in <filename>"
   ```

## Emergency Procedures

### Undo Last Commit (Before Push)
```bash
git reset --soft HEAD~1
```

### Undo Last Commit (After Push)
```bash
git revert HEAD
git push origin <branch-name>
```

### Abort Merge
```bash
git merge --abort
```

## Branch Management

### Create New Feature Branch
```bash
git checkout dev
git pull origin dev
git checkout -b feature/new-feature-name
```

### Delete Feature Branch
```bash
# After merging to main
git branch -d feature/branch-name
git push origin --delete feature/branch-name
```

## Best Practices

### General
- Always pull before pushing
- Use meaningful commit messages
- Keep commits atomic (one logical change per commit)
- Test before committing
- Review your changes with `git diff`

### Branch Management
- Never commit directly to main
- Keep dev branch stable
- Delete feature branches after merging
- Use descriptive branch names

### Code Quality
- Run tests before committing (`cd NumbersMadeEasy/apps/api/tests/ && poetry run pytest`)
- Run linting before committing (`flake8`, `black`, `isort`)
- Ensure all tests pass
- Follow the project's coding standards
- Document significant changes

## Security Best Practices

### Sensitive Data Protection
- Never commit API keys, passwords, or tokens
- Use environment variables for sensitive configuration
- Check for hardcoded credentials before committing
- Review all staged files for sensitive information

### Pre-Commit Security Check
Before committing, run a security scan:
```bash
# Check for potential secrets in staged files
git diff --cached | grep -i -E "(password|token|key|secret|credential)"

# Check for common sensitive patterns
git diff --cached | grep -i -E "(api_key|access_token|private_key|database_url)"

# Check for email addresses (potential PII)
git diff --cached | grep -E "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# If any matches are found, review and remove sensitive data before committing
```

### Files to Always Check
- Configuration files (`.env`, `config.py`, `settings.py`)
- Database connection files
- Authentication modules
- Log files
- Documentation files

### Gitignore Verification
Before committing, verify the `.gitignore` file is working correctly:
```bash
# Check if any ignored files are being tracked
git ls-files --ignored --exclude-standard

# Check if any files that should be ignored are staged
git diff --cached --name-only | grep -E "\.(log|tmp|temp|bak|pyc|__pycache__|\.env|\.venv|\.pytest_cache|\.coverage)"

# If any files are found, unstage them and add to .gitignore
git reset HEAD <unwanted-file>
echo "<unwanted-file>" >> .gitignore
```

## Troubleshooting

### Common Issues

#### "Your branch is behind"
```bash
git pull origin <branch-name>
```

#### "Permission denied"
- Check if you have write access to the repository
- Ensure your SSH keys are properly configured

#### "Merge conflict"
- Follow the conflict resolution steps above
- When in doubt, ask for help

#### "Detached HEAD"
```bash
git checkout dev
```

## Tools and Aliases

### Useful Git Aliases
Add these to your `.gitconfig`:
```bash
[alias]
    st = status
    co = checkout
    br = branch
    ci = commit
    unstage = reset HEAD --
    last = log -1 HEAD
    visual = !gitk
```

### Git Hooks
Consider setting up pre-commit hooks for:
- Test execution (`cd NumbersMadeEasy/apps/api/tests/ && poetry run pytest`)
- Linting (`flake8`, `black`, `isort`)
- Testing
- Commit message validation
- File size checks
- Security scanning (check for API keys, passwords, tokens)
- Gitignore validation (check for unwanted files)

## Review Checklist

Before completing the workflow, ensure:
- [ ] Project passes all tests without errors
- [ ] All changes are committed with proper messages
- [ ] Code has been tested
- [ ] No sensitive data is included
- [ ] Documentation is updated if needed
- [ ] Changes are pushed to the correct branch
- [ ] Merge conflicts are resolved
- [ ] You're back on the dev branch
- [ ] `.gitignore` file is properly configured
- [ ] No unwanted files (logs, cache, temp files) are committed

---

**Remember**: This workflow ensures code quality, proper version control, and team collaboration. Always follow these rules to maintain a clean and organized repository.
