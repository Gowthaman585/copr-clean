Name:           copr-clean
Version:        1.0.3
Release:        1%{?dist}
Summary:        Scan and clean up broken COPR repositories

License:        MIT
URL:            https://github.com/Gowthaman585/copr-clean
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel
BuildRequires:  pyproject-rpm-macros

%description
copr-clean scans locally enabled COPR repositories, validates them
against the live Fedora COPR API, and helps remove ones that no
longer exist upstream, together with the packages installed from them.

%prep
%autosetup -n %{name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files copr_clean

%check
%pyproject_check_import

%files -f %{pyproject_files}
%license LICENSE
%doc README.md
%{_bindir}/copr-clean

%changelog
* Thu Nov 26 2026 Gowthaman M <gowthamanm585@gmail.com> - 1.0.3-1
- Removing the package itself from the system along with removing entries for dead repo's
- Switch packaging to pyproject macros (install the copr_clean package and its entry point)

* Fri Oct 16 2026 Gowthaman M <gowthamanm585@gmail.com> - 1.0.2-1
- Improved handling for unexpected responses from the copr api

* Sat Sep 05 2026 Gowthaman M <gowthamanm585@gmail.com> - 1.0.1-1
- Initial release
