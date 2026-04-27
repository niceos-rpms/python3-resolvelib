Name:           python3-resolvelib
Version:        1.1.0
Release:        1%{?dist}
Summary:        A library for resolving dependencies
Summary(ru):    Библиотека для разрешения зависимостей
License:        ISC
URL:            https://github.com/sarugaku/resolvelib
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        python3-resolvelib-1.1.0.tar.gz

BuildRequires:  python3
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3

Provides:       python%{python3_version}dist(resolvelib)

%description
resolvelib is a Python library for dependency resolution. It is used by various tooling and
package managers to determine a set of compatible package versions.

%description -l ru
resolvelib — библиотека Python для разрешения зависимостей. Используется различными инструментами
и пакетными менеджерами для определения набора совместимых версий пакетов.

%prep
%autosetup -p1 -n resolvelib-%{version}

%build
%{pyproject_wheel}

%install
%{pyproject_install}

%check
%{__python3} test.py

%files
%defattr(-,root,root,-)
%license LICENSE
%doc README.rst
%{python3_sitelib}/resolvelib
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.1.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
