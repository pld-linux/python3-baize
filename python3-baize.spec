#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Powerful and exquisite WSGI/ASGI framework/toolkit
Summary(pl.UTF-8):	W pełni funkcjonalny i znakomity szkielet WSGI/ASGI
Name:		python3-baize
Version:	0.23.1
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/baize/
Source0:	https://files.pythonhosted.org/packages/source/b/baize/baize-%{version}.tar.gz
# Source0-md5:	e87b3fa72a9c465902d98d2d3a36acea
URL:		https://pypi.org/project/baize/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	python3-mypy
BuildRequires:	python3-pdm-backend >= 2.4.4
%if %{with tests}
# coverage is optional
#BuildRequires:	python3-coverage >= 7.9.1
#BuildRequires:	python3-coverage-conditional-plugin >= 0.9.0
BuildRequires:	python3-httpx >= 0.28.1
BuildRequires:	python3-pytest >= 8.4.1
BuildRequires:	python3-pytest-asyncio >= 1.0.0
#BuildRequires:	python3-pytest-cov >= 6.2.1
BuildRequires:	python3-starlette >= 0.47.1
BuildRequires:	python3-setuptools >= 1:80.9.0
%endif
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.9
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Powerful and exquisite WSGI/ASGI framework/toolkit. Only relies on the
standard library.

%description -l pl.UTF-8
W pełni funkcjonalny i znakomity szkielet WSGI/ASGI. Wymaga jedynie
biblioteki standardowej.

%prep
%setup -q -n baize-%{version}

%build
%py3_build_pyproject

%if %{with tests}
# test_request_headers (both asgi and wsgi) fail on different accept-encoding header
# ("br, zstd" additionally supported)
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS=pytest_asyncio.plugin \
%{__python3} -m pytest tests -k 'not test_request_headers'
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/.gitignore

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%{py3_sitedir}/*__mypyc.cpython-*.so
%dir %{py3_sitedir}/baize
%{py3_sitedir}/baize/*.py
%{py3_sitedir}/baize/*.cpython-*.so
%{py3_sitedir}/baize/py.typed
%{py3_sitedir}/baize/__pycache__
%dir %{py3_sitedir}/baize/asgi
%{py3_sitedir}/baize/asgi/*.py
%{py3_sitedir}/baize/asgi/*.cpython-*.so
%{py3_sitedir}/baize/asgi/__pycache__
%dir %{py3_sitedir}/baize/wsgi
%{py3_sitedir}/baize/wsgi/*.py
%{py3_sitedir}/baize/wsgi/*.cpython-*.so
%{py3_sitedir}/baize/wsgi/__pycache__
%{py3_sitedir}/baize-%{version}.dist-info
