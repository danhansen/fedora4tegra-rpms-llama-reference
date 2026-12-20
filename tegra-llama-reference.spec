# Preserve the exact cross-OS reference, including original ELF build IDs/RPATHs.
# This package is explicitly prebuilt; it does not claim a Fedora source rebuild.
%global debug_package %{nil}
%global _build_id_links none
%global __brp_strip %{nil}
%global __brp_strip_comment_note %{nil}
%global __brp_strip_static_archive %{nil}
%global __brp_strip_lto %{nil}
%global __os_install_post_build_reproducibility %{nil}
%global __brp_mangle_shebangs %{nil}
# Private reference cuBLAS/ggml must not satisfy unrelated system dependencies.
%global __provides_exclude_from ^%{_libexecdir}/tegra-llama-reference/.*$
%global __requires_exclude ^(lib(ggml(-base|-cpu|-cuda)?|llama)[.]so.*|libcublas(Lt)?[.]so[.]12.*)$

Name: tegra-llama-reference
Version: 6000
Release: 1%{?dist}
Summary: Unchanged prebuilt llama.cpp CUDA 12.2 cross-OS inference reference
License: MIT AND Apache-2.0 AND LicenseRef-NVIDIA-Proprietary
URL: https://github.com/ggml-org/llama.cpp
ExclusiveArch: aarch64
Source0: llama-reference-b6000-cuda122-sm72.tar.xz
Source1: README.md
BuildRequires: jq
Requires: python3
Requires: bash
Requires: tegra-l4t-compute >= 36.4.4
Requires: smollm2-360m-instruct-f16 >= 0

%description
The byte-identical Ubuntu-built SM72 llama.cpp b6000 reference used for matched
Ubuntu/Fedora inference comparisons. CUDA runtime is static and cuBLAS 12.2 is
private; no libcuda/driver or kernel module is bundled. This RPM packages a pinned
prebuilt input, not a claimed source rebuild. The FP16 GGUF is a separate data RPM.

%prep
set -o pipefail
printf '%%s  %%s\n' 423dfa36ab1314553963a6eedc96639a61517d4f4e07fddaa74921b5c97b8566 "%{SOURCE0}" | sha256sum -c -
%setup -q -n llama-b6000-cuda122-sm72
printf '%%s  %%s\n' de09d5eac10ebb7846f6893bd9874910ce34afefead256246a18196ac466483a bundle-manifest.json | sha256sum -c -
jq -r '.files | to_entries[] | select(.value.sha256 and (.key | startswith("models/") | not)) | "\(.value.sha256)  \(.key)"' bundle-manifest.json | sha256sum -c -
jq -r '.files | to_entries[] | select(.value.symlink) | [.key, .value.symlink] | @tsv' bundle-manifest.json | while IFS=$'\t' read -r name target; do
    test "$(readlink -- "$name")" = "$target"
done
test ! -e models

%build
# Deliberately preserve the already-qualified cross-OS binary reference.

%install
destination=%{buildroot}%{_libexecdir}/tegra-llama-reference
mkdir -p "$destination"
cp -a . "$destination/"
mkdir "$destination/models"
ln -s %{_datadir}/tegra-models/SmolLM2-360M-Instruct-f16.gguf "$destination/models/SmolLM2-360M-Instruct-f16.gguf"
mkdir -p %{buildroot}%{_licensedir}/%{name}
cp -a licenses/. %{buildroot}%{_licensedir}/%{name}/
install -D -m 0644 %{SOURCE1} %{buildroot}%{_docdir}/%{name}/README.md

%check
set -o pipefail
cd %{buildroot}%{_libexecdir}/tegra-llama-reference
jq -r '.files | to_entries[] | select(.value.sha256 and (.key | startswith("models/") | not)) | "\(.value.sha256)  \(.key)"' bundle-manifest.json | sha256sum -c -
test "$(readlink models/SmolLM2-360M-Instruct-f16.gguf)" = %{_datadir}/tegra-models/SmolLM2-360M-Instruct-f16.gguf
# No target executable or CUDA code is run during this payload-only build.

%files
%license %{_licensedir}/%{name}
%doc %{_docdir}/%{name}
%{_libexecdir}/tegra-llama-reference

%changelog
* Sun Nov 08 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 6000-1
- Preserve the exact Ubuntu/Fedora CUDA 12.2 SM72 inference reference as an RPM
