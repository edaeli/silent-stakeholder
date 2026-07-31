# Prints who you are in the parallel build, and what you may write.
# Usage:  pwsh scripts/whoami.ps1

$branch = (git rev-parse --abbrev-ref HEAD 2>$null)

$lanes = @{
  'block-a' = @{
    Name  = 'A - Ingest, data, provenance'
    Owns  = @('src/ingest.py', 'config/apps.json', 'scripts/')
    Brief = 'docs/blocks/BLOCK-A.md'
  }
  'block-b' = @{
    Name  = 'B - Latent need quality'
    Owns  = @('src/needs.py', 'src/embedding.py', 'tests/test_needs.py')
    Brief = 'docs/blocks/BLOCK-B.md'
  }
  'block-c' = @{
    Name  = 'C - Gap verdicts and calibration'
    Owns  = @('src/gaps.py', 'src/confidence.py', 'config/pipeline.json', 'eval/',
              'tests/test_gaps.py', 'tests/test_confidence.py')
    Brief = 'docs/blocks/BLOCK-C.md'
  }
  'block-d' = @{
    Name  = 'D - Verification, demo, defense'
    Owns  = @('src/verify.py', 'src/rank.py', 'src/run.py', 'app.py',
              'tests/test_verify.py', 'tests/test_rank.py', 'tests/test_run.py')
    Brief = 'docs/blocks/BLOCK-D.md'
  }
}

Write-Host ""
if ($lanes.ContainsKey($branch)) {
  $lane = $lanes[$branch]
  Write-Host "  You are BLOCK $($lane.Name)" -ForegroundColor Cyan
  Write-Host "  Branch: $branch"
  Write-Host ""
  Write-Host "  You may write:" -ForegroundColor Green
  $lane.Owns | ForEach-Object { Write-Host "      $_" -ForegroundColor Green }
  Write-Host "      docs/status/$($branch.ToUpper().Replace('BLOCK-','BLOCK-')).md   (yours alone)" -ForegroundColor Green
  Write-Host "      docs/contracts/  docs/blocks/" -ForegroundColor Green
  Write-Host ""
  Write-Host "  Your mission: $($lane.Brief)" -ForegroundColor Cyan
}
elseif ($branch -eq 'main') {
  Write-Host "  You are the INTEGRATION LEAD (main)." -ForegroundColor Magenta
  Write-Host "  You own the frozen contracts and run the merge trains."
}
else {
  Write-Host "  Unknown branch '$branch'." -ForegroundColor Yellow
  Write-Host "  Expected one of: block-a, block-b, block-c, block-d, main"
}

Write-Host ""
Write-Host "  FROZEN - lead only: src/schema.py, src/config.py, src/llm.py," -ForegroundColor Yellow
Write-Host "                      src/io_utils.py, pyproject.toml" -ForegroundColor Yellow
Write-Host "  Need a change there? Write docs/contracts/REQ-<block>-<n>-<slug>.md" -ForegroundColor Yellow
Write-Host ""
Write-Host "  NEVER: git clean | git rebase | git switch | git reset --hard | push to main" -ForegroundColor Red
Write-Host "  git clean deletes ~60MB of ingested data that is NOT in git." -ForegroundColor Red
Write-Host ""
Write-Host "  Rules: .claude/skills/parallel-git-protocol/SKILL.md"
Write-Host "  Everyone's missions: docs/PROMPTS.md"
Write-Host ""
