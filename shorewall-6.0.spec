Name:           shorewall
Version:        6.0.0~alpha6
Release:        1%{?dist}
Summary:        Shoreline Firewall (Shorewall) with native nftables backend
License:        GPL-2.0-or-later
URL:            https://www.shorewall.org/
BuildArch:      noarch
Requires:       shorewall-core = %{version}-%{release}
Requires:       perl-interpreter, perl(Digest::SHA), nftables, iproute, iproute-tc, bc

%description
Shorewall 6.0 with native nftables backend (BACKEND=nft) and iptables fallback.

%package core
Summary:        Shorewall core libraries and CLI
Requires:       nftables, iproute, bc, kmod

%description core
Core POSIX shell libraries and CLI for Shorewall 6.0.

%package -n shorewall6
Summary:        Shorewall IPv6 firewall compiler
Requires:       shorewall = %{version}-%{release}
Requires:       perl(IO::Socket::INET6)

%description -n shorewall6
IPv6 firewall compiler for Shorewall 6.0.

%package lite
Summary:        Shorewall Lite runtime (no compiler)
Requires:       shorewall-core = %{version}-%{release}
Requires:       nftables, iproute, bc

%description lite
Shorewall Lite runtime for executing remotely compiled IPv4 firewall scripts.

%package -n shorewall6-lite
Summary:        Shorewall6 Lite runtime (no compiler)
Requires:       shorewall-core = %{version}-%{release}
Requires:       nftables, iproute

%description -n shorewall6-lite
Shorewall6 Lite runtime for executing remotely compiled IPv6 firewall scripts.

%package init
Summary:        Shorewall initialization and NetworkManager/ifup integration
Requires:       shorewall-core = %{version}-%{release}

%description init
Closes the firewall prior to bringing up network interfaces and integrates
with NetworkManager / ifupdown events.

%package py
Summary:        Shorewall Python nftables compiler engine
Requires:       shorewall-core = %{version}-%{release}
Requires:       python3 >= 3.7, nftables, iproute, procps-ng

%description py
Python nftables compiler engine (shorewall-py, from sol1/shorewall-nft 0.4.5).

%package -n shorewall6-py
Summary:        Shorewall IPv6 Python nftables compiler engine
Requires:       shorewall-py = %{version}-%{release}

%description -n shorewall6-py
IPv6 CLI entrypoint and systemd unit for shorewall-py.

%install
rm -rf %{buildroot}
cat > %{_builddir}/shorewallrc.redhat <<'RC'
HOST=redhat
PREFIX=/usr
SHAREDIR=/usr/share
LIBEXECDIR=/usr/libexec
PERLLIBDIR=/usr/share/shorewall
CONFDIR=/etc
SBINDIR=/usr/sbin
MANDIR=/usr/share/man
INITDIR=/etc/rc.d/init.d
INITSOURCE=init.fedora.sh
INITFILE=$PRODUCT
AUXINITSOURCE=
AUXINITFILE=
SERVICEDIR=/usr/lib/systemd/system
SYSTEMD=/usr/lib/systemd/system
SERVICEFILE=$PRODUCT.service
SYSCONFFILE=sysconfig
SYSCONFDIR=/etc/sysconfig
SPARSE=
ANNOTATED=
VARLIB=/var/lib
VARDIR=$VARLIB/$PRODUCT
DEFAULT_PAGER=
RC

(cd /tmp/src/shorewall-core  && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)
(cd /tmp/src/shorewall       && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)
(cd /tmp/src/shorewall6      && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)
(cd /tmp/src/shorewall-lite  && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)
(cd /tmp/src/shorewall6-lite && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)
(cd /tmp/src/shorewall-init  && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)
(cd /tmp/src/shorewall-py    && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)
(cd /tmp/src/shorewall6-py   && DESTDIR=%{buildroot} sh install.sh %{_builddir}/shorewallrc.redhat)

%files core
/usr/sbin/shorewall
/usr/libexec/shorewall/wait4ifup
/usr/share/shorewall/coreversion
/usr/share/shorewall/functions
/usr/share/shorewall/lib.base
/usr/share/shorewall/lib.cli
/usr/share/shorewall/lib.common
/usr/share/shorewall/lib.core
/usr/share/shorewall/version
/usr/share/shorewall/shorewallrc
/usr/share/man/man8/shorewall.8*

%files
%config(noreplace) /etc/shorewall/*
%config(noreplace) /etc/sysconfig/shorewall
/etc/logrotate.d/shorewall
/etc/rc.d/init.d/shorewall
/usr/lib/systemd/system/shorewall.service
/usr/libexec/shorewall/compiler.pl
/usr/libexec/shorewall/getparams
/usr/share/shorewall/Shorewall
/usr/share/shorewall/action.*
/usr/share/shorewall/actions.std
/usr/share/shorewall/configfiles
/usr/share/shorewall/configpath
/usr/share/shorewall/deprecated
/usr/share/shorewall/helpers
/usr/share/shorewall/lib.cli-std
/usr/share/shorewall/lib.runtime
/usr/share/shorewall/macro.*
/usr/share/shorewall/prog.*
/usr/share/man/man5/shorewall*
/var/lib/shorewall

%files -n shorewall6
%config(noreplace) /etc/shorewall6/*
%config(noreplace) /etc/sysconfig/shorewall6
/etc/logrotate.d/shorewall6
/etc/rc.d/init.d/shorewall6
/usr/lib/systemd/system/shorewall6.service
/usr/sbin/shorewall6
/usr/share/shorewall6
/usr/share/man/man5/shorewall6*
/usr/share/man/man8/shorewall6*
/var/lib/shorewall6

%files lite
%config(noreplace) /etc/shorewall-lite/*
%config(noreplace) /etc/sysconfig/shorewall-lite
/etc/logrotate.d/shorewall-lite
/etc/rc.d/init.d/shorewall-lite
/usr/lib/systemd/system/shorewall-lite.service
/usr/libexec/shorewall-lite
/usr/sbin/shorewall-lite
/usr/share/shorewall-lite
/usr/share/man/man5/shorewall-lite*
/usr/share/man/man8/shorewall-lite*
/var/lib/shorewall-lite

%files -n shorewall6-lite
%config(noreplace) /etc/shorewall6-lite/*
%config(noreplace) /etc/sysconfig/shorewall6-lite
/etc/logrotate.d/shorewall6-lite
/etc/rc.d/init.d/shorewall6-lite
/usr/lib/systemd/system/shorewall6-lite.service
/usr/libexec/shorewall6-lite
/usr/sbin/shorewall6-lite
/usr/share/shorewall6-lite
/usr/share/man/man5/shorewall6-lite*
/usr/share/man/man8/shorewall6-lite*
/var/lib/shorewall6-lite

%files init
%config(noreplace) /etc/sysconfig/shorewall-init
/etc/NetworkManager/dispatcher.d/01-shorewall
/etc/logrotate.d/shorewall-init
/etc/rc.d/init.d/shorewall-init
/usr/lib/systemd/system/shorewall-init.service
/usr/libexec/shorewall-init
/usr/sbin/shorewall-init
/usr/share/shorewall-init
/usr/share/man/man8/shorewall-init.8*

%files py
/usr/sbin/shorewall-py
/usr/libexec/shorewall-py
/usr/lib/systemd/system/shorewall-py.service

%files -n shorewall6-py
/usr/sbin/shorewall6-py
/usr/lib/systemd/system/shorewall6-py.service
