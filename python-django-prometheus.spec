Name:		python-django-prometheus
Version:	2.5.0
Release:	1
Summary:	Django middlewares to monitor your application with Prometheus.io.
License:	Apache-2.0
Group:		Development/Python
URL:		http://github.com/korfuri/django-prometheus
Source0:	django_prometheus-2.5.0.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Django middlewares to monitor your application with Prometheus.io.

%prep
%setup -q -n django_prometheus-2.5.0
# pytest-runner is only there so setup.py test can run. ABF has no network.
sed -i '/setup_requires=\["pytest-runner"\]/d' setup.py

%files
%license LICENSE
%doc README.md
%{python_sitelib}/django_prometheus
%{python_sitelib}/django_prometheus-2.5.0.dist-info
