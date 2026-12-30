# Environment inventory commands

**Observed:** 2026-12-25 20:17–20:18 America/New_York  
**Constraint:** read-only. No software was installed. No existing service was started or stopped.

Selected commands and sanitized results:

```text
sw_vers
  ProductName: macOS
  ProductVersion: 26.5.1
  BuildVersion: 25F80

uname -m
  arm64

sysctl -n machdep.cpu.brand_string
  Apple M2 Pro

sysctl -n hw.memsize
  17179869184

sysctl -n hw.ncpu
  12

df -h /Users/tom
  /dev/disk3s5  460Gi  379Gi  54Gi  88%

node -v
  v22.22.3

fnm list
  v20.20.2
  v22.22.3 default
  v22.23.1
  system

/opt/homebrew/opt/node/bin/node -v
  v26.8.1

fnm list-remote --filter v26 --latest
  v26.15.1 (Lithium)

ollama --version
  client 0.22.0; no running Ollama instance

colima status
  colima is not running

docker info
  Cannot connect to the Docker daemon at unix:///Users/tom/.colima/default/docker.sock

command -v openclaw
  not found

ls ~/.openclaw ~/.config/openclaw ~/.clawdbot
  none of these paths exist

lsof listen check
  18789 free
  18791 free
```

Ollama model manifests present on disk:

```text
registry.ollama.ai/library/llama3.1/8b
registry.ollama.ai/library/llama3.2/3b
registry.ollama.ai/library/llama3.2/1b
```

Hugging Face hub top-level entries:

```text
models--adefossez--HTDemucs-ft
models--pyannote--speaker-diarization-community-1
```

Homebrew Node SQLite probe:

```text
node v26.8.1, sqlite 3.53.4
PATH node v22.22.3, sqlite 3.51.3
```

The machine serial number was observed by `system_profiler` and omitted from research records.
