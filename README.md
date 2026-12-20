# Prebuilt cross-OS inference reference

This package deliberately preserves the original Ubuntu 20.04/GCC9.4-built
llama.cpp b6000 + static CUDA 12.2.140 runtime + private cuBLAS 12.2.5.6.
It is NOT a Fedora/CUDA12.6 source build. The installed CUDA12.6 driver supplies
libcuda; no driver is bundled. All binary/source/license identities remain in
the original bundle-manifest.json/provenance, which are installed unchanged.

The prebuilt archive is a lookaside input, not committed to Git. Its SHA256 is
423dfa36ab1314553963a6eedc96639a61517d4f4e07fddaa74921b5c97b8566.
It was archived from the qualified PoC reference with GNU tar, excluding models,
sorted names, numeric root ownership, mtime @1794096000 and xz -T2 -1. No ELF,
script, provenance or license bytes changed. Original manifest SHA256:
de09d5eac10ebb7846f6893bd9874910ce34afefead256246a18196ac466483a.

The model comes from the separate smollm2-360m-instruct-f16 data RPM; a symlink
preserves the reference's models path. Private libraries never enter ld.so.conf
or global RPM Provides. Normal ELF auto-Requires retain the real driver/system
dependencies, excluding only the private ggml/llama/cuBLAS SONAMEs in this RPM.

Run the original entry points as a normal user:

```
/usr/libexec/tegra-llama-reference/run llama-bench --help
python3 /usr/libexec/tegra-llama-reference/smoke.py --output /var/tmp/llama-smoke
```

Do not set XAVIER_CUDA_DRIVER_DIR on Fedora; it is the Ubuntu compatibility-driver
override for the matched comparison. The original smoke test checks the entire
manifest including the separately installed model, verifies CUDA/full offload,
and retains output. It is not a controlled benchmark or proof of total CPU/GPU
memory use. Matched frequency/power policy and repeated performance tests remain
part of hardware acceptance. New-image acceptance is not inherited from the PoC.

Original proprietary notices are preserved. Public binary redistribution/COPR
eligibility requires separate policy/license review; a local build is not that
authorization. A future source-rebuilt inference package must have a distinct
identity and benchmark baseline rather than silently replacing this reference.
