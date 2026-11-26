Name:           copr-clean
Version:        1.0.3
Release:        1%{?dist}
Summary:        Scan and clean up broken COPR repositories

License:        MIT
URL:            https://github.com/Gowthaman585/copr-clean
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildArch:      noarch
Requires:       python3

%description
copr-clean scans locally enabled COPR repositories, validates them
against the live Fedora COPR API, and helps remove ones that no
longer exist upstream.

%prep
%setup -q

%build
# it's a plain Python script

%install
mkdir -p %{buildroot}%{_bindir}
install -m 0755 start-scan.py %{buildroot}%{_bindir}/copr-clean

%files
%{_bindir}/copr-clean
%license LICENSE
%doc README.md

%changelog
* Thu Nov 26 2026 Gowthaman M <gowthamanm585@gmail.com> - 1.0.3-1
- Removing the package itself from the system along with removing entries for dead repo's

* Fri Oct 16 2026 Gowthaman M <gowthamanm585@gmail.com> - 1.0.2-1
- Improved handling for unexpected responses from the copr api

* Sat Sep 05 2026 Gowthaman M <gowthamanm585@gmail.com> - 1.0.1-1
- Initial release
