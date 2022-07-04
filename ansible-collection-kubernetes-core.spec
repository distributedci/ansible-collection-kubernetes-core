Name:           ansible-collection-kubernetes-core
Version:        2.3.2
Release:        1
Summary:        Kubernetes Collection for Ansible.
License:        UNKNOWN
URL:            https://galaxy.ansible.com/community/kubernetes
Source0:        https://galaxy.ansible.com/download/kubernetes-core-%{version}.tar.gz
BuildArch:      noarch

Requires:       ansible


%description
Kubernetes Collection for Ansible (replace community-kubernetes).

%prep
%autosetup -c ansible-collection-kubernetes-core-%{version}-%{release}

%build


%install
install -d -m 0755 %{buildroot}/%{_datadir}/ansible/collections/ansible_collections/kubernetes/core/
cp -rp * %{buildroot}/%{_datadir}/ansible/collections/ansible_collections/kubernetes/core/

%files
%license LICENSE
%doc README.md
%{_datadir}/ansible/collections/ansible_collections/kubernetes/core/


%changelog
