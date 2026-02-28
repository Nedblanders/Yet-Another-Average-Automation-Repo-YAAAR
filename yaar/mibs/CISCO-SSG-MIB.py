# SNMP MIB module (CISCO-SSG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SSG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:24 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoPort,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoSsgMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260)
)
if mibBuilder.loadTexts:
    ciscoSsgMIB.setRevisions(
        ("2005-12-22 00:00",
         "2003-10-17 00:00",
         "2002-03-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSsgMIB.setLastUpdated("200512220000Z")
if mibBuilder.loadTexts:
    ciscoSsgMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSsgMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ssg@cisco.com")
if mibBuilder.loadTexts:
    ciscoSsgMIB.setDescription("The MIB Module manages Service Selection Gateway(SSG) devices. Service Selection Gateway(SSG) is a switching solution for service providers who offer intranet,extranet, and Internet connections to subscribers using broadband access technology such as digital subscriber lines, cable modems, or wireless to allow simultaneous access to network services. Acronyms and terms: SSD Service Selection Dashboard SESM Subscriber Edge Service Manager GGSN Gateway GPRS Support Node APN Access Point Name")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSsgMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSsgMIBNotifications = _CiscoSsgMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 0)
)
_CiscoSsgMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSsgMIBObjects = _CiscoSsgMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1)
)
_CssgCfgObjects_ObjectIdentity = ObjectIdentity
cssgCfgObjects = _CssgCfgObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1)
)
_CssgCfgSsgEnabled_Type = TruthValue
_CssgCfgSsgEnabled_Object = MibScalar
cssgCfgSsgEnabled = _CssgCfgSsgEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 1),
    _CssgCfgSsgEnabled_Type()
)
cssgCfgSsgEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgSsgEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgSsgEnabled.setDescription("An indication of whether SSG Service is enabled.")


class _CssgCfgAutoDomainMode_Type(Integer32):
    """Custom type cssgCfgAutoDomainMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("basic", 2),
          ("extended", 3))
    )


_CssgCfgAutoDomainMode_Type.__name__ = "Integer32"
_CssgCfgAutoDomainMode_Object = MibScalar
cssgCfgAutoDomainMode = _CssgCfgAutoDomainMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 2),
    _CssgCfgAutoDomainMode_Type()
)
cssgCfgAutoDomainMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAutoDomainMode.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAutoDomainMode.setDescription("An indication of whether Auto-Domain feature is enabled. This feature allows a user to be automatically connected to a service based on the APN or structured username.")
_CssgCfgLocalForwardingEnabled_Type = TruthValue
_CssgCfgLocalForwardingEnabled_Object = MibScalar
cssgCfgLocalForwardingEnabled = _CssgCfgLocalForwardingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 3),
    _CssgCfgLocalForwardingEnabled_Type()
)
cssgCfgLocalForwardingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgLocalForwardingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgLocalForwardingEnabled.setDescription("An indication of whether Local Forwarding is enabled. This feature enables SSG to forward packets locally between connected subscribers.")


class _CssgCfgAutoLogOffMode_Type(Integer32):
    """Custom type cssgCfgAutoLogOffMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("icmp", 2),
          ("arp", 3))
    )


_CssgCfgAutoLogOffMode_Type.__name__ = "Integer32"
_CssgCfgAutoLogOffMode_Object = MibScalar
cssgCfgAutoLogOffMode = _CssgCfgAutoLogOffMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 4),
    _CssgCfgAutoLogOffMode_Type()
)
cssgCfgAutoLogOffMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAutoLogOffMode.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAutoLogOffMode.setDescription("An indication of whether Auto Logoff feature is enabled. This feature enables SSG to initiate logoff if connectivity to a host is lost. Connectivity to a host is checked using ARP or ICMP ping mechanisms.")
_CssgCfgRadiusProxyEnabled_Type = TruthValue
_CssgCfgRadiusProxyEnabled_Object = MibScalar
cssgCfgRadiusProxyEnabled = _CssgCfgRadiusProxyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 5),
    _CssgCfgRadiusProxyEnabled_Type()
)
cssgCfgRadiusProxyEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgRadiusProxyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgRadiusProxyEnabled.setDescription("An indication of whether Radius-Proxy feature is enabled. This feature allows SSG to act as a generic Radius Proxy for non-SSD clients such as GGSN.")
_CssgCfgTcpRedirectEnabled_Type = TruthValue
_CssgCfgTcpRedirectEnabled_Object = MibScalar
cssgCfgTcpRedirectEnabled = _CssgCfgTcpRedirectEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 6),
    _CssgCfgTcpRedirectEnabled_Type()
)
cssgCfgTcpRedirectEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirectEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirectEnabled.setDescription("An indication of whether TCP redirect is enabled. This feature redirects certain TCP packets to captive portals.")
_CssgCfgAutoDomainNatEnabled_Type = TruthValue
_CssgCfgAutoDomainNatEnabled_Object = MibScalar
cssgCfgAutoDomainNatEnabled = _CssgCfgAutoDomainNatEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 7),
    _CssgCfgAutoDomainNatEnabled_Type()
)
cssgCfgAutoDomainNatEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAutoDomainNatEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAutoDomainNatEnabled.setDescription("An indication of whether NAT(Network Address Translation) is enabled for autodomain users. This feature determines whether the subscriber gets the autodomain service assigned IP Address.")
_CssgCfgPortBundleHostKeyEnabled_Type = TruthValue
_CssgCfgPortBundleHostKeyEnabled_Object = MibScalar
cssgCfgPortBundleHostKeyEnabled = _CssgCfgPortBundleHostKeyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 8),
    _CssgCfgPortBundleHostKeyEnabled_Type()
)
cssgCfgPortBundleHostKeyEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgPortBundleHostKeyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgPortBundleHostKeyEnabled.setDescription("An indication of whether PortBundle-Host Key feature is enabled. This feature enables SESM to identify subscribers based on the PortBundle(combination of IP Address, and a range of ports) assigned by the SSG.")
_CssgCfgTransPassThroughEnabled_Type = TruthValue
_CssgCfgTransPassThroughEnabled_Object = MibScalar
cssgCfgTransPassThroughEnabled = _CssgCfgTransPassThroughEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 9),
    _CssgCfgTransPassThroughEnabled_Type()
)
cssgCfgTransPassThroughEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTransPassThroughEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTransPassThroughEnabled.setDescription("An indication of whether Transparent pass through feature is enabled. This feature allows an unauthenticated subscriber traffic to be routed through SSG in either direction.")
_CssgCfgAutoLogOffInterval_Type = TimeInterval
_CssgCfgAutoLogOffInterval_Object = MibScalar
cssgCfgAutoLogOffInterval = _CssgCfgAutoLogOffInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 10),
    _CssgCfgAutoLogOffInterval_Type()
)
cssgCfgAutoLogOffInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAutoLogOffInterval.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAutoLogOffInterval.setDescription("The time-interval at which connectivity to a host is checked. If the host is not reachable, SSG logs off the host if auto-logff feature is enabled.")


class _CssgCfgAutoLogOffIcmpRetries_Type(Unsigned32):
    """Custom type cssgCfgAutoLogOffIcmpRetries based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CssgCfgAutoLogOffIcmpRetries_Type.__name__ = "Unsigned32"
_CssgCfgAutoLogOffIcmpRetries_Object = MibScalar
cssgCfgAutoLogOffIcmpRetries = _CssgCfgAutoLogOffIcmpRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 11),
    _CssgCfgAutoLogOffIcmpRetries_Type()
)
cssgCfgAutoLogOffIcmpRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAutoLogOffIcmpRetries.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAutoLogOffIcmpRetries.setDescription("The number of ICMP ping retries SSG does to check connectivity to a host.")


class _CssgCfgMaxServicesPerUser_Type(Unsigned32):
    """Custom type cssgCfgMaxServicesPerUser based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CssgCfgMaxServicesPerUser_Type.__name__ = "Unsigned32"
_CssgCfgMaxServicesPerUser_Object = MibScalar
cssgCfgMaxServicesPerUser = _CssgCfgMaxServicesPerUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 12),
    _CssgCfgMaxServicesPerUser_Type()
)
cssgCfgMaxServicesPerUser.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgMaxServicesPerUser.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgMaxServicesPerUser.setDescription("The maximum number of services allowed per user.")
_CssgCfgAccountingEnabled_Type = TruthValue
_CssgCfgAccountingEnabled_Object = MibScalar
cssgCfgAccountingEnabled = _CssgCfgAccountingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 13),
    _CssgCfgAccountingEnabled_Type()
)
cssgCfgAccountingEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAccountingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAccountingEnabled.setDescription("An indication of whether Acccounting is enabled in SSG. If enabled, SSG generates Accounting Records and sends to AAA Server.")
_CssgCfgDefaultNetworkType_Type = InetAddressType
_CssgCfgDefaultNetworkType_Object = MibScalar
cssgCfgDefaultNetworkType = _CssgCfgDefaultNetworkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 14),
    _CssgCfgDefaultNetworkType_Type()
)
cssgCfgDefaultNetworkType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgDefaultNetworkType.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgDefaultNetworkType.setDescription("A value that represents the type of the IP Address stored in the object cssgCfgDefaultNetwork.")
_CssgCfgDefaultNetwork_Type = InetAddress
_CssgCfgDefaultNetwork_Object = MibScalar
cssgCfgDefaultNetwork = _CssgCfgDefaultNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 15),
    _CssgCfgDefaultNetwork_Type()
)
cssgCfgDefaultNetwork.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgDefaultNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgDefaultNetwork.setDescription("The IP Address or subnet that users will be able to access without authentication. This is the address where the Cisco SSD/SESM resides.")
_CssgCfgRadiusAuthenPort_Type = CiscoPort
_CssgCfgRadiusAuthenPort_Object = MibScalar
cssgCfgRadiusAuthenPort = _CssgCfgRadiusAuthenPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 16),
    _CssgCfgRadiusAuthenPort_Type()
)
cssgCfgRadiusAuthenPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgRadiusAuthenPort.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgRadiusAuthenPort.setDescription("The port on which SSG receives access request packets from Radius clients.")
_CssgCfgRadiusAccountingPort_Type = CiscoPort
_CssgCfgRadiusAccountingPort_Object = MibScalar
cssgCfgRadiusAccountingPort = _CssgCfgRadiusAccountingPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 17),
    _CssgCfgRadiusAccountingPort_Type()
)
cssgCfgRadiusAccountingPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgRadiusAccountingPort.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgRadiusAccountingPort.setDescription("The port on which SSG receives accounting packets from Radius clients.")
_CssgCfgRadiusFwdAcctPktsEnabled_Type = TruthValue
_CssgCfgRadiusFwdAcctPktsEnabled_Object = MibScalar
cssgCfgRadiusFwdAcctPktsEnabled = _CssgCfgRadiusFwdAcctPktsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 18),
    _CssgCfgRadiusFwdAcctPktsEnabled_Type()
)
cssgCfgRadiusFwdAcctPktsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgRadiusFwdAcctPktsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgRadiusFwdAcctPktsEnabled.setDescription("An indication of whether SSG forwards Accounting Packets received from Radius Clients to AAA Server.")


class _CssgCfgAccountingInterval_Type(Unsigned32):
    """Custom type cssgCfgAccountingInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 2147483647),
    )


_CssgCfgAccountingInterval_Type.__name__ = "Unsigned32"
_CssgCfgAccountingInterval_Object = MibScalar
cssgCfgAccountingInterval = _CssgCfgAccountingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 19),
    _CssgCfgAccountingInterval_Type()
)
cssgCfgAccountingInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAccountingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAccountingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cssgCfgAccountingInterval.setDescription("The interval at which Accounting records are sent to AAA Server.")
_CssgCfgTCPRedirGrpForUnAuthUsers_Type = DisplayString
_CssgCfgTCPRedirGrpForUnAuthUsers_Object = MibScalar
cssgCfgTCPRedirGrpForUnAuthUsers = _CssgCfgTCPRedirGrpForUnAuthUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 20),
    _CssgCfgTCPRedirGrpForUnAuthUsers_Type()
)
cssgCfgTCPRedirGrpForUnAuthUsers.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTCPRedirGrpForUnAuthUsers.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTCPRedirGrpForUnAuthUsers.setDescription("The TCP Redirect Group to which Unauthenticated users are directed.")
_CssgCfgTCPRedirGrpForUnAuthServ_Type = DisplayString
_CssgCfgTCPRedirGrpForUnAuthServ_Object = MibScalar
cssgCfgTCPRedirGrpForUnAuthServ = _CssgCfgTCPRedirGrpForUnAuthServ_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 21),
    _CssgCfgTCPRedirGrpForUnAuthServ_Type()
)
cssgCfgTCPRedirGrpForUnAuthServ.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTCPRedirGrpForUnAuthServ.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTCPRedirGrpForUnAuthServ.setDescription("The TCP Redirect Group to which unauthorized service access users are directed.")
_CssgCfgTcpRedirGrpForSMTP_Type = DisplayString
_CssgCfgTcpRedirGrpForSMTP_Object = MibScalar
cssgCfgTcpRedirGrpForSMTP = _CssgCfgTcpRedirGrpForSMTP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 22),
    _CssgCfgTcpRedirGrpForSMTP_Type()
)
cssgCfgTcpRedirGrpForSMTP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirGrpForSMTP.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirGrpForSMTP.setDescription("TCP Redirect Group to which SMTP traffic is redirected.")
_CssgCfgTcpRedirGrpForInitialCapt_Type = DisplayString
_CssgCfgTcpRedirGrpForInitialCapt_Object = MibScalar
cssgCfgTcpRedirGrpForInitialCapt = _CssgCfgTcpRedirGrpForInitialCapt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 23),
    _CssgCfgTcpRedirGrpForInitialCapt_Type()
)
cssgCfgTcpRedirGrpForInitialCapt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirGrpForInitialCapt.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirGrpForInitialCapt.setDescription("The TCP Redirect Group for initial captivation.")
_CssgCfgTcpRedirGrpForAdvCapt_Type = DisplayString
_CssgCfgTcpRedirGrpForAdvCapt_Object = MibScalar
cssgCfgTcpRedirGrpForAdvCapt = _CssgCfgTcpRedirGrpForAdvCapt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 24),
    _CssgCfgTcpRedirGrpForAdvCapt_Type()
)
cssgCfgTcpRedirGrpForAdvCapt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirGrpForAdvCapt.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTcpRedirGrpForAdvCapt.setDescription("The TCP Redirect Group for advertising captivation.")


class _CssgCfgRadiusClntRbtNotifEnabled_Type(TruthValue):
    """Custom type cssgCfgRadiusClntRbtNotifEnabled based on TruthValue"""
    defaultValue = 2


_CssgCfgRadiusClntRbtNotifEnabled_Type.__name__ = "TruthValue"
_CssgCfgRadiusClntRbtNotifEnabled_Object = MibScalar
cssgCfgRadiusClntRbtNotifEnabled = _CssgCfgRadiusClntRbtNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 25),
    _CssgCfgRadiusClntRbtNotifEnabled_Type()
)
cssgCfgRadiusClntRbtNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgRadiusClntRbtNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgRadiusClntRbtNotifEnabled.setDescription("An indication of whether SSG generates notification if a Radius Client reboots.")


class _CssgCfgAAAServerDownNotifEnabled_Type(TruthValue):
    """Custom type cssgCfgAAAServerDownNotifEnabled based on TruthValue"""
    defaultValue = 2


_CssgCfgAAAServerDownNotifEnabled_Type.__name__ = "TruthValue"
_CssgCfgAAAServerDownNotifEnabled_Object = MibScalar
cssgCfgAAAServerDownNotifEnabled = _CssgCfgAAAServerDownNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 26),
    _CssgCfgAAAServerDownNotifEnabled_Type()
)
cssgCfgAAAServerDownNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgAAAServerDownNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgAAAServerDownNotifEnabled.setDescription("An indication of whether SSG generates notification if connectivity to AAA is lost or if it goes down.")


class _CssgCfgTalEnabled_Type(TruthValue):
    """Custom type cssgCfgTalEnabled based on TruthValue"""
    defaultValue = 2


_CssgCfgTalEnabled_Type.__name__ = "TruthValue"
_CssgCfgTalEnabled_Object = MibScalar
cssgCfgTalEnabled = _CssgCfgTalEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 1, 27),
    _CssgCfgTalEnabled_Type()
)
cssgCfgTalEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgCfgTalEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgCfgTalEnabled.setDescription("An indication of whether Transparent Auto Logon feature is enabled on SSG.")
_CssgStatsObjects_ObjectIdentity = ObjectIdentity
cssgStatsObjects = _CssgStatsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 2)
)
_CssgStatsLoginAttempts_Type = Counter32
_CssgStatsLoginAttempts_Object = MibScalar
cssgStatsLoginAttempts = _CssgStatsLoginAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 2, 1),
    _CssgStatsLoginAttempts_Type()
)
cssgStatsLoginAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgStatsLoginAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cssgStatsLoginAttempts.setDescription("The number of login attempts onto SSG.")
_CssgStatsLoginsSuccessful_Type = Counter32
_CssgStatsLoginsSuccessful_Object = MibScalar
cssgStatsLoginsSuccessful = _CssgStatsLoginsSuccessful_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 2, 2),
    _CssgStatsLoginsSuccessful_Type()
)
cssgStatsLoginsSuccessful.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgStatsLoginsSuccessful.setStatus("current")
if mibBuilder.loadTexts:
    cssgStatsLoginsSuccessful.setDescription("The number of successful logins onto SSG.")
_CssgStatsActiveSessions_Type = Gauge32
_CssgStatsActiveSessions_Object = MibScalar
cssgStatsActiveSessions = _CssgStatsActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 2, 3),
    _CssgStatsActiveSessions_Type()
)
cssgStatsActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgStatsActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    cssgStatsActiveSessions.setDescription("The current number of active connections on SSG.")
_CssgStatsActiveHosts_Type = Gauge32
_CssgStatsActiveHosts_Object = MibScalar
cssgStatsActiveHosts = _CssgStatsActiveHosts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 2, 4),
    _CssgStatsActiveHosts_Type()
)
cssgStatsActiveHosts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgStatsActiveHosts.setStatus("current")
if mibBuilder.loadTexts:
    cssgStatsActiveHosts.setDescription("The current number of active Hosts on SSG.")
_CssgStatsActiveServices_Type = Gauge32
_CssgStatsActiveServices_Object = MibScalar
cssgStatsActiveServices = _CssgStatsActiveServices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 2, 5),
    _CssgStatsActiveServices_Type()
)
cssgStatsActiveServices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgStatsActiveServices.setStatus("current")
if mibBuilder.loadTexts:
    cssgStatsActiveServices.setDescription("The current number of active services on SSG.")
_CssgStatsPODs_Type = Counter32
_CssgStatsPODs_Object = MibScalar
cssgStatsPODs = _CssgStatsPODs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 2, 6),
    _CssgStatsPODs_Type()
)
cssgStatsPODs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgStatsPODs.setStatus("current")
if mibBuilder.loadTexts:
    cssgStatsPODs.setDescription("The number of Packets of Death sent to Radius Client.")
_CssgService_ObjectIdentity = ObjectIdentity
cssgService = _CssgService_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3)
)
_CssgServiceTable_Object = MibTable
cssgServiceTable = _CssgServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cssgServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceTable.setDescription("A list of SSG Services which subscribers have logged onto. A Service entry in this table is transient data and gets removed when the last subscriber using this Service logs off.")
_CssgServiceEntry_Object = MibTableRow
cssgServiceEntry = _CssgServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1)
)
cssgServiceEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgServiceName"),
)
if mibBuilder.loadTexts:
    cssgServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceEntry.setDescription("Detailed information concerning a Service.")


class _CssgServiceName_Type(DisplayString):
    """Custom type cssgServiceName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgServiceName_Type.__name__ = "DisplayString"
_CssgServiceName_Object = MibTableColumn
cssgServiceName = _CssgServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 1),
    _CssgServiceName_Type()
)
cssgServiceName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgServiceName.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceName.setDescription("The name of the service profile.")


class _CssgServiceMode_Type(Integer32):
    """Custom type cssgServiceMode based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("concurrent", 2),
          ("sequential", 3))
    )


_CssgServiceMode_Type.__name__ = "Integer32"
_CssgServiceMode_Object = MibTableColumn
cssgServiceMode = _CssgServiceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 2),
    _CssgServiceMode_Type()
)
cssgServiceMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceMode.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceMode.setDescription("An optional attribute which defines whether the user is able to log in to a service while simultaneously connected to other services (concurrent) or cannot access any other services while using this service (sequential). The default is concurrent.")


class _CssgServiceType_Type(Integer32):
    """Custom type cssgServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("passthrough", 2),
          ("tunnel", 3),
          ("proxy", 4))
    )


_CssgServiceType_Type.__name__ = "Integer32"
_CssgServiceType_Object = MibTableColumn
cssgServiceType = _CssgServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 3),
    _CssgServiceType_Type()
)
cssgServiceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceType.setDescription("This attribute indicates the type of service. pass-through - Indicates that the user authentication is not done during logon to this service. This is the default. tunnel - Indicates that this is a L2TP tunneled service. proxy - Indicates that the SSG performs user authentication during logon to this service.")
_CssgServiceIdleTimeout_Type = Unsigned32
_CssgServiceIdleTimeout_Object = MibTableColumn
cssgServiceIdleTimeout = _CssgServiceIdleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 4),
    _CssgServiceIdleTimeout_Type()
)
cssgServiceIdleTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceIdleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cssgServiceIdleTimeout.setDescription("The idle timeout of a session in seconds. A value of 0 indicates that there is no timeout.")
_CssgServiceSessionTimeout_Type = Unsigned32
_CssgServiceSessionTimeout_Object = MibTableColumn
cssgServiceSessionTimeout = _CssgServiceSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 5),
    _CssgServiceSessionTimeout_Type()
)
cssgServiceSessionTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceSessionTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cssgServiceSessionTimeout.setDescription("The maximum length of a session in seconds. A value of 0 indicates that there is no timeout.")
_CssgServiceActiveSessions_Type = Gauge32
_CssgServiceActiveSessions_Object = MibTableColumn
cssgServiceActiveSessions = _CssgServiceActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 6),
    _CssgServiceActiveSessions_Type()
)
cssgServiceActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceActiveSessions.setDescription("The active number of connections to this service.")
_CssgServiceDNSPrimaryIpType_Type = InetAddressType
_CssgServiceDNSPrimaryIpType_Object = MibTableColumn
cssgServiceDNSPrimaryIpType = _CssgServiceDNSPrimaryIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 7),
    _CssgServiceDNSPrimaryIpType_Type()
)
cssgServiceDNSPrimaryIpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceDNSPrimaryIpType.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceDNSPrimaryIpType.setDescription("The IP address type of Primary DNS Server for this service.")
_CssgServiceDNSPrimary_Type = InetAddress
_CssgServiceDNSPrimary_Object = MibTableColumn
cssgServiceDNSPrimary = _CssgServiceDNSPrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 8),
    _CssgServiceDNSPrimary_Type()
)
cssgServiceDNSPrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceDNSPrimary.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceDNSPrimary.setDescription("The primary DNS server for this service.")
_CssgServiceDNSSecondaryIpType_Type = InetAddressType
_CssgServiceDNSSecondaryIpType_Object = MibTableColumn
cssgServiceDNSSecondaryIpType = _CssgServiceDNSSecondaryIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 9),
    _CssgServiceDNSSecondaryIpType_Type()
)
cssgServiceDNSSecondaryIpType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceDNSSecondaryIpType.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceDNSSecondaryIpType.setDescription("The IP Address type of Secondary DNS Server for this service.")
_CssgServiceDNSSecondary_Type = InetAddress
_CssgServiceDNSSecondary_Object = MibTableColumn
cssgServiceDNSSecondary = _CssgServiceDNSSecondary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 10),
    _CssgServiceDNSSecondary_Type()
)
cssgServiceDNSSecondary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceDNSSecondary.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceDNSSecondary.setDescription("The Secondary DNS Server for this service.")
_CssgServiceUpstreamQOSEnabled_Type = TruthValue
_CssgServiceUpstreamQOSEnabled_Object = MibTableColumn
cssgServiceUpstreamQOSEnabled = _CssgServiceUpstreamQOSEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 11),
    _CssgServiceUpstreamQOSEnabled_Type()
)
cssgServiceUpstreamQOSEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceUpstreamQOSEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceUpstreamQOSEnabled.setReference("The rate-limit features of Committed Access Rate(CAR).")
if mibBuilder.loadTexts:
    cssgServiceUpstreamQOSEnabled.setDescription("An indication of whether upstream policing is enabled for this service.")
_CssgServiceDownStreamQOSEnabled_Type = TruthValue
_CssgServiceDownStreamQOSEnabled_Object = MibTableColumn
cssgServiceDownStreamQOSEnabled = _CssgServiceDownStreamQOSEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 12),
    _CssgServiceDownStreamQOSEnabled_Type()
)
cssgServiceDownStreamQOSEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceDownStreamQOSEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceDownStreamQOSEnabled.setReference("The rate-limit features of Committed Access Rate(CAR).")
if mibBuilder.loadTexts:
    cssgServiceDownStreamQOSEnabled.setDescription("An indication of whether downstream policing is enabled for this service.")
_CssgServiceOpenGarden_Type = TruthValue
_CssgServiceOpenGarden_Object = MibTableColumn
cssgServiceOpenGarden = _CssgServiceOpenGarden_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 13),
    _CssgServiceOpenGarden_Type()
)
cssgServiceOpenGarden.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceOpenGarden.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceOpenGarden.setDescription("An indication of whether this is a Open Garden service. An Open Garden Service is a service that can be accessed without authentication.")
_CssgServicePrepaid_Type = TruthValue
_CssgServicePrepaid_Object = MibTableColumn
cssgServicePrepaid = _CssgServicePrepaid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 1, 1, 14),
    _CssgServicePrepaid_Type()
)
cssgServicePrepaid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServicePrepaid.setStatus("current")
if mibBuilder.loadTexts:
    cssgServicePrepaid.setDescription("An indication of whether this service is a prepaid service.")
_CssgServiceRouteTable_Object = MibTable
cssgServiceRouteTable = _CssgServiceRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cssgServiceRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceRouteTable.setDescription("A list of route entries that belong to a particular service.")
_CssgServiceRouteEntry_Object = MibTableRow
cssgServiceRouteEntry = _CssgServiceRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 2, 1)
)
cssgServiceRouteEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgServiceName"),
    (0, "CISCO-SSG-MIB", "cssgServiceRouteType"),
    (0, "CISCO-SSG-MIB", "cssgServiceRouteAddr"),
    (0, "CISCO-SSG-MIB", "cssgServiceRouteMaskType"),
    (0, "CISCO-SSG-MIB", "cssgServiceRouteMask"),
)
if mibBuilder.loadTexts:
    cssgServiceRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceRouteEntry.setDescription("An entry in Services Route Table.")
_CssgServiceRouteType_Type = InetAddressType
_CssgServiceRouteType_Object = MibTableColumn
cssgServiceRouteType = _CssgServiceRouteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 2, 1, 1),
    _CssgServiceRouteType_Type()
)
cssgServiceRouteType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgServiceRouteType.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceRouteType.setDescription("A value that represents the type of the address stored in cssgServiceServRouteAddr.")
_CssgServiceRouteAddr_Type = InetAddress
_CssgServiceRouteAddr_Object = MibTableColumn
cssgServiceRouteAddr = _CssgServiceRouteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 2, 1, 2),
    _CssgServiceRouteAddr_Type()
)
cssgServiceRouteAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgServiceRouteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceRouteAddr.setDescription("The IP Address of the networks available to the user of this service.")
_CssgServiceRouteMaskType_Type = InetAddressType
_CssgServiceRouteMaskType_Object = MibTableColumn
cssgServiceRouteMaskType = _CssgServiceRouteMaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 2, 1, 3),
    _CssgServiceRouteMaskType_Type()
)
cssgServiceRouteMaskType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgServiceRouteMaskType.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceRouteMaskType.setDescription("A value that represents the type of the address stored in cssgServiceServRouteMask.")
_CssgServiceRouteMask_Type = InetAddress
_CssgServiceRouteMask_Object = MibTableColumn
cssgServiceRouteMask = _CssgServiceRouteMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 2, 1, 4),
    _CssgServiceRouteMask_Type()
)
cssgServiceRouteMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgServiceRouteMask.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceRouteMask.setDescription("Indicate the mask to be ANDed with the destination address before being compared to the value in cssgServiceRouteAddr.")


class _CssgServiceRoutePermission_Type(Integer32):
    """Custom type cssgServiceRoutePermission based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("permit", 1),
          ("deny", 2))
    )


_CssgServiceRoutePermission_Type.__name__ = "Integer32"
_CssgServiceRoutePermission_Object = MibTableColumn
cssgServiceRoutePermission = _CssgServiceRoutePermission_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 3, 2, 1, 5),
    _CssgServiceRoutePermission_Type()
)
cssgServiceRoutePermission.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgServiceRoutePermission.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceRoutePermission.setDescription("Indicates the action on packets, when the destination address matches with the cssgServiceRouteAddr.")
_CssgExcludedAPN_ObjectIdentity = ObjectIdentity
cssgExcludedAPN = _CssgExcludedAPN_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 4)
)
_CssgExcludedAPNTable_Object = MibTable
cssgExcludedAPNTable = _CssgExcludedAPNTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cssgExcludedAPNTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedAPNTable.setDescription("A list of APNs excluded from using auto-main feature of SSG.")
_CssgExcludedAPNEntry_Object = MibTableRow
cssgExcludedAPNEntry = _CssgExcludedAPNEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 4, 1, 1)
)
cssgExcludedAPNEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgExcludedAPNName"),
)
if mibBuilder.loadTexts:
    cssgExcludedAPNEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedAPNEntry.setDescription("Information concerning an APN.")


class _CssgExcludedAPNName_Type(DisplayString):
    """Custom type cssgExcludedAPNName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgExcludedAPNName_Type.__name__ = "DisplayString"
_CssgExcludedAPNName_Object = MibTableColumn
cssgExcludedAPNName = _CssgExcludedAPNName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 4, 1, 1, 1),
    _CssgExcludedAPNName_Type()
)
cssgExcludedAPNName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgExcludedAPNName.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedAPNName.setDescription("The name of the excluded APN.")
_CssgExcludedAPNRowStatus_Type = RowStatus
_CssgExcludedAPNRowStatus_Object = MibTableColumn
cssgExcludedAPNRowStatus = _CssgExcludedAPNRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 4, 1, 1, 2),
    _CssgExcludedAPNRowStatus_Type()
)
cssgExcludedAPNRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgExcludedAPNRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedAPNRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgExcludedDomain_ObjectIdentity = ObjectIdentity
cssgExcludedDomain = _CssgExcludedDomain_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 5)
)
_CssgExcludedDomainTable_Object = MibTable
cssgExcludedDomainTable = _CssgExcludedDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cssgExcludedDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedDomainTable.setDescription("A list of Domain names excluded from using auto-domain feature of SSG.")
_CssgExcludedDomainEntry_Object = MibTableRow
cssgExcludedDomainEntry = _CssgExcludedDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 5, 1, 1)
)
cssgExcludedDomainEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgExcludedDomainName"),
)
if mibBuilder.loadTexts:
    cssgExcludedDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedDomainEntry.setDescription("Information concerning an excluded Domain.")


class _CssgExcludedDomainName_Type(DisplayString):
    """Custom type cssgExcludedDomainName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgExcludedDomainName_Type.__name__ = "DisplayString"
_CssgExcludedDomainName_Object = MibTableColumn
cssgExcludedDomainName = _CssgExcludedDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 5, 1, 1, 1),
    _CssgExcludedDomainName_Type()
)
cssgExcludedDomainName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgExcludedDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedDomainName.setDescription("The name of the excluded Domain.")
_CssgExcludedDomainRowStatus_Type = RowStatus
_CssgExcludedDomainRowStatus_Object = MibTableColumn
cssgExcludedDomainRowStatus = _CssgExcludedDomainRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 5, 1, 1, 2),
    _CssgExcludedDomainRowStatus_Type()
)
cssgExcludedDomainRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgExcludedDomainRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgExcludedDomainRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgTcpRedirect_ObjectIdentity = ObjectIdentity
cssgTcpRedirect = _CssgTcpRedirect_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6)
)
_CssgTcpRedirectGrpTable_Object = MibTable
cssgTcpRedirectGrpTable = _CssgTcpRedirectGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpTable.setDescription("A list of TCP Redirect group. A TCP Redirect group is a list of one more servers that make up a captive portal group.")
_CssgTcpRedirectGrpEntry_Object = MibTableRow
cssgTcpRedirectGrpEntry = _CssgTcpRedirectGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 1, 1)
)
cssgTcpRedirectGrpEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgTcpRedirectGrpName"),
    (0, "CISCO-SSG-MIB", "cssgTcpRedirectGrpServerAddrType"),
    (0, "CISCO-SSG-MIB", "cssgTcpRedirectGrpServerAddr"),
    (0, "CISCO-SSG-MIB", "cssgTcpRedirectGrpServerPort"),
)
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpEntry.setDescription("Detailed information concerning a TCP Redirect group.")


class _CssgTcpRedirectGrpName_Type(DisplayString):
    """Custom type cssgTcpRedirectGrpName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgTcpRedirectGrpName_Type.__name__ = "DisplayString"
_CssgTcpRedirectGrpName_Object = MibTableColumn
cssgTcpRedirectGrpName = _CssgTcpRedirectGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 1, 1, 1),
    _CssgTcpRedirectGrpName_Type()
)
cssgTcpRedirectGrpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpName.setDescription("The name of the redirect-group.")
_CssgTcpRedirectGrpServerAddrType_Type = InetAddressType
_CssgTcpRedirectGrpServerAddrType_Object = MibTableColumn
cssgTcpRedirectGrpServerAddrType = _CssgTcpRedirectGrpServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 1, 1, 2),
    _CssgTcpRedirectGrpServerAddrType_Type()
)
cssgTcpRedirectGrpServerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpServerAddrType.setDescription("A value that represents the typeof the address stored in cssgTcpRedirectGrpServerAddr object.")
_CssgTcpRedirectGrpServerAddr_Type = InetAddress
_CssgTcpRedirectGrpServerAddr_Object = MibTableColumn
cssgTcpRedirectGrpServerAddr = _CssgTcpRedirectGrpServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 1, 1, 3),
    _CssgTcpRedirectGrpServerAddr_Type()
)
cssgTcpRedirectGrpServerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpServerAddr.setDescription("The IP address of the server in the server-group.")
_CssgTcpRedirectGrpServerPort_Type = CiscoPort
_CssgTcpRedirectGrpServerPort_Object = MibTableColumn
cssgTcpRedirectGrpServerPort = _CssgTcpRedirectGrpServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 1, 1, 4),
    _CssgTcpRedirectGrpServerPort_Type()
)
cssgTcpRedirectGrpServerPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpServerPort.setDescription("The port of the server to which TCP traffic to be redirected.")
_CssgTcpRedirectGrpRowStatus_Type = RowStatus
_CssgTcpRedirectGrpRowStatus_Object = MibTableColumn
cssgTcpRedirectGrpRowStatus = _CssgTcpRedirectGrpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 1, 1, 5),
    _CssgTcpRedirectGrpRowStatus_Type()
)
cssgTcpRedirectGrpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirectGrpRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgNetworkGrpTable_Object = MibTable
cssgNetworkGrpTable = _CssgNetworkGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cssgNetworkGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpTable.setDescription("A list of network groups. When a network-group, a list of networks, associated with a TCP Redirect group, subscribers attempting to connect to these networks will be redirected to the TCP redirect group.")
_CssgNetworkGrpEntry_Object = MibTableRow
cssgNetworkGrpEntry = _CssgNetworkGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2, 1)
)
cssgNetworkGrpEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgNetworkGrpName"),
    (0, "CISCO-SSG-MIB", "cssgNetworkGrpNetIpType"),
    (0, "CISCO-SSG-MIB", "cssgNetworkGrpNetIpAddr"),
    (0, "CISCO-SSG-MIB", "cssgNetworkGrpNetMaskType"),
    (0, "CISCO-SSG-MIB", "cssgNetworkGrpNetMask"),
)
if mibBuilder.loadTexts:
    cssgNetworkGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpEntry.setDescription("Detailed information concerning a network group entry.")


class _CssgNetworkGrpName_Type(DisplayString):
    """Custom type cssgNetworkGrpName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgNetworkGrpName_Type.__name__ = "DisplayString"
_CssgNetworkGrpName_Object = MibTableColumn
cssgNetworkGrpName = _CssgNetworkGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2, 1, 1),
    _CssgNetworkGrpName_Type()
)
cssgNetworkGrpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgNetworkGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpName.setDescription("The name of the network group. A network group, which is a group of networks, is associated with a Server group for traffic redirection i.e., packets to the networks in the network group will be directed to the servers in the server group.")
_CssgNetworkGrpNetIpType_Type = InetAddressType
_CssgNetworkGrpNetIpType_Object = MibTableColumn
cssgNetworkGrpNetIpType = _CssgNetworkGrpNetIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2, 1, 2),
    _CssgNetworkGrpNetIpType_Type()
)
cssgNetworkGrpNetIpType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetIpType.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetIpType.setDescription("A value that represents the type of the IP Address in the object cssgNetworkGrpNetIpAddr.")
_CssgNetworkGrpNetIpAddr_Type = InetAddress
_CssgNetworkGrpNetIpAddr_Object = MibTableColumn
cssgNetworkGrpNetIpAddr = _CssgNetworkGrpNetIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2, 1, 3),
    _CssgNetworkGrpNetIpAddr_Type()
)
cssgNetworkGrpNetIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetIpAddr.setDescription("The IP address of a network in this network group.")
_CssgNetworkGrpNetMaskType_Type = InetAddressType
_CssgNetworkGrpNetMaskType_Object = MibTableColumn
cssgNetworkGrpNetMaskType = _CssgNetworkGrpNetMaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2, 1, 4),
    _CssgNetworkGrpNetMaskType_Type()
)
cssgNetworkGrpNetMaskType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetMaskType.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetMaskType.setDescription("A value that represents the type of the address stored in cssgNetworkGrpNetMask.")
_CssgNetworkGrpNetMask_Type = InetAddress
_CssgNetworkGrpNetMask_Object = MibTableColumn
cssgNetworkGrpNetMask = _CssgNetworkGrpNetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2, 1, 5),
    _CssgNetworkGrpNetMask_Type()
)
cssgNetworkGrpNetMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetMask.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetMask.setDescription("Indicate the mask to be ANDed with the destination address before being compared to the value in cssgNetworkGrpNetIpAddr.")
_CssgNetworkGrpNetRowStatus_Type = RowStatus
_CssgNetworkGrpNetRowStatus_Object = MibTableColumn
cssgNetworkGrpNetRowStatus = _CssgNetworkGrpNetRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 2, 1, 6),
    _CssgNetworkGrpNetRowStatus_Type()
)
cssgNetworkGrpNetRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgNetworkGrpNetRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgPortGrpTable_Object = MibTable
cssgPortGrpTable = _CssgPortGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 3)
)
if mibBuilder.loadTexts:
    cssgPortGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortGrpTable.setDescription("A list of port groups.")
_CssgPortGrpEntry_Object = MibTableRow
cssgPortGrpEntry = _CssgPortGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 3, 1)
)
cssgPortGrpEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgPortGrpName"),
    (0, "CISCO-SSG-MIB", "cssgPortGrpPortNo"),
)
if mibBuilder.loadTexts:
    cssgPortGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortGrpEntry.setDescription("A Port group entry.")


class _CssgPortGrpName_Type(DisplayString):
    """Custom type cssgPortGrpName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgPortGrpName_Type.__name__ = "DisplayString"
_CssgPortGrpName_Object = MibTableColumn
cssgPortGrpName = _CssgPortGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 3, 1, 1),
    _CssgPortGrpName_Type()
)
cssgPortGrpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgPortGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortGrpName.setDescription("The name of the port group. The port group defines a list of ports traffic to whom can be redirected to a TCP Redirect group.")
_CssgPortGrpPortNo_Type = CiscoPort
_CssgPortGrpPortNo_Object = MibTableColumn
cssgPortGrpPortNo = _CssgPortGrpPortNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 3, 1, 2),
    _CssgPortGrpPortNo_Type()
)
cssgPortGrpPortNo.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgPortGrpPortNo.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortGrpPortNo.setDescription("A port in the port group.")
_CssgPortGrpPortRowStatus_Type = RowStatus
_CssgPortGrpPortRowStatus_Object = MibTableColumn
cssgPortGrpPortRowStatus = _CssgPortGrpPortRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 3, 1, 3),
    _CssgPortGrpPortRowStatus_Type()
)
cssgPortGrpPortRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgPortGrpPortRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortGrpPortRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'.")
_CssgTcpRedirNetworkGrpMapTable_Object = MibTable
cssgTcpRedirNetworkGrpMapTable = _CssgTcpRedirNetworkGrpMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 4)
)
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkGrpMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkGrpMapTable.setDescription("A list of Network and Server Group associations.")
_CssgTcpRedirNetworkGrpMapEntry_Object = MibTableRow
cssgTcpRedirNetworkGrpMapEntry = _CssgTcpRedirNetworkGrpMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 4, 1)
)
cssgTcpRedirNetworkGrpMapEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgTcpRedirectGrpName"),
)
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkGrpMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkGrpMapEntry.setDescription("Detailed information concerning a Server and Network group association.")


class _CssgTcpRedirNetworkMapGrpName_Type(DisplayString):
    """Custom type cssgTcpRedirNetworkMapGrpName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgTcpRedirNetworkMapGrpName_Type.__name__ = "DisplayString"
_CssgTcpRedirNetworkMapGrpName_Object = MibTableColumn
cssgTcpRedirNetworkMapGrpName = _CssgTcpRedirNetworkMapGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 4, 1, 1),
    _CssgTcpRedirNetworkMapGrpName_Type()
)
cssgTcpRedirNetworkMapGrpName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkMapGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkMapGrpName.setDescription("A network group name. A network group is a set of network groups that can be associated with TCP Redirect for traffic redirection.")
_CssgTcpRedirNetworkGrpMapRowStat_Type = RowStatus
_CssgTcpRedirNetworkGrpMapRowStat_Object = MibTableColumn
cssgTcpRedirNetworkGrpMapRowStat = _CssgTcpRedirNetworkGrpMapRowStat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 4, 1, 2),
    _CssgTcpRedirNetworkGrpMapRowStat_Type()
)
cssgTcpRedirNetworkGrpMapRowStat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkGrpMapRowStat.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirNetworkGrpMapRowStat.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgTcpRedirPortGrpMapTable_Object = MibTable
cssgTcpRedirPortGrpMapTable = _CssgTcpRedirPortGrpMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 5)
)
if mibBuilder.loadTexts:
    cssgTcpRedirPortGrpMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortGrpMapTable.setDescription("A list of Server and Port Group associations.")
_CssgTcpRedirPortGrpMapEntry_Object = MibTableRow
cssgTcpRedirPortGrpMapEntry = _CssgTcpRedirPortGrpMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 5, 1)
)
cssgTcpRedirPortGrpMapEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgTcpRedirectGrpName"),
)
if mibBuilder.loadTexts:
    cssgTcpRedirPortGrpMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortGrpMapEntry.setDescription("An instance of Server and Port group association.")


class _CssgTcpRedirPortMapGrpName_Type(DisplayString):
    """Custom type cssgTcpRedirPortMapGrpName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CssgTcpRedirPortMapGrpName_Type.__name__ = "DisplayString"
_CssgTcpRedirPortMapGrpName_Object = MibTableColumn
cssgTcpRedirPortMapGrpName = _CssgTcpRedirPortMapGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 5, 1, 1),
    _CssgTcpRedirPortMapGrpName_Type()
)
cssgTcpRedirPortMapGrpName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgTcpRedirPortMapGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortMapGrpName.setDescription("The name of the Port Group. A Port Group is a set of ports that can be associated with a TCP Redirect Group for traffic redirection.")
_CssgTcpRedirPortGrpMapRowStat_Type = RowStatus
_CssgTcpRedirPortGrpMapRowStat_Object = MibTableColumn
cssgTcpRedirPortGrpMapRowStat = _CssgTcpRedirPortGrpMapRowStat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 5, 1, 2),
    _CssgTcpRedirPortGrpMapRowStat_Type()
)
cssgTcpRedirPortGrpMapRowStat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgTcpRedirPortGrpMapRowStat.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortGrpMapRowStat.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgTcpRedirPortNoMapTable_Object = MibTable
cssgTcpRedirPortNoMapTable = _CssgTcpRedirPortNoMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 6)
)
if mibBuilder.loadTexts:
    cssgTcpRedirPortNoMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortNoMapTable.setDescription("A list of Ports nos and the corresponding Server group which they are associated with.")
_CssgTcpRedirPortNoMapEntry_Object = MibTableRow
cssgTcpRedirPortNoMapEntry = _CssgTcpRedirPortNoMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 6, 1)
)
cssgTcpRedirPortNoMapEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgTcpRedirectGrpName"),
)
if mibBuilder.loadTexts:
    cssgTcpRedirPortNoMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortNoMapEntry.setDescription("An instance of a Server group and Port association.")
_CssgTcpRedirPortNo_Type = CiscoPort
_CssgTcpRedirPortNo_Object = MibTableColumn
cssgTcpRedirPortNo = _CssgTcpRedirPortNo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 6, 1, 1),
    _CssgTcpRedirPortNo_Type()
)
cssgTcpRedirPortNo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgTcpRedirPortNo.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortNo.setDescription("The Port No associated with the Service Group name.")
_CssgTcpRedirPortNoMapRowStat_Type = RowStatus
_CssgTcpRedirPortNoMapRowStat_Object = MibTableColumn
cssgTcpRedirPortNoMapRowStat = _CssgTcpRedirPortNoMapRowStat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 6, 6, 1, 2),
    _CssgTcpRedirPortNoMapRowStat_Type()
)
cssgTcpRedirPortNoMapRowStat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgTcpRedirPortNoMapRowStat.setStatus("current")
if mibBuilder.loadTexts:
    cssgTcpRedirPortNoMapRowStat.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. cssgTcpRedirPortNo is a mandatory object for a create request. To delete a row, set this object to 'destroy'.")
_CssgServiceIfBinds_ObjectIdentity = ObjectIdentity
cssgServiceIfBinds = _CssgServiceIfBinds_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 7)
)
_CssgServiceIfBindTable_Object = MibTable
cssgServiceIfBindTable = _CssgServiceIfBindTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cssgServiceIfBindTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceIfBindTable.setDescription("In SSG, a Service can be configured to use a particular interface/ip address. This table is a list of services and the interface to which they are bound.")
_CssgServiceIfBindEntry_Object = MibTableRow
cssgServiceIfBindEntry = _CssgServiceIfBindEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 7, 1, 1)
)
cssgServiceIfBindEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgServiceName"),
)
if mibBuilder.loadTexts:
    cssgServiceIfBindEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceIfBindEntry.setDescription("A Interface-Service Bind entry.")
_CssgServiceIfIndex_Type = InterfaceIndex
_CssgServiceIfIndex_Object = MibTableColumn
cssgServiceIfIndex = _CssgServiceIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 7, 1, 1, 1),
    _CssgServiceIfIndex_Type()
)
cssgServiceIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgServiceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceIfIndex.setDescription("The interface index to which the Service is bound.")
_CssgServiceIfRowStatus_Type = RowStatus
_CssgServiceIfRowStatus_Object = MibTableColumn
cssgServiceIfRowStatus = _CssgServiceIfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 7, 1, 1, 2),
    _CssgServiceIfRowStatus_Type()
)
cssgServiceIfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgServiceIfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgServiceIfRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. cssgServiceIfIndex is a mandatory object for a create request. To delete a row, set this object to 'destroy'.")
_CssgRadiusClients_ObjectIdentity = ObjectIdentity
cssgRadiusClients = _CssgRadiusClients_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 8)
)
_CssgRadiusClientTable_Object = MibTable
cssgRadiusClientTable = _CssgRadiusClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cssgRadiusClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgRadiusClientTable.setDescription("A list of non-SSD clients to which SSG act as Radius proxy.")
_CssgRadiusClientEntry_Object = MibTableRow
cssgRadiusClientEntry = _CssgRadiusClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 8, 1, 1)
)
cssgRadiusClientEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgRadiusClientAddrType"),
    (0, "CISCO-SSG-MIB", "cssgRadiusClientAddr"),
)
if mibBuilder.loadTexts:
    cssgRadiusClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgRadiusClientEntry.setDescription("Detailed information concerning a Radius client entry.")
_CssgRadiusClientAddrType_Type = InetAddressType
_CssgRadiusClientAddrType_Object = MibTableColumn
cssgRadiusClientAddrType = _CssgRadiusClientAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 8, 1, 1, 1),
    _CssgRadiusClientAddrType_Type()
)
cssgRadiusClientAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgRadiusClientAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cssgRadiusClientAddrType.setDescription("The type of the address stored in cssgRadiusClientAddr.")
_CssgRadiusClientAddr_Type = InetAddress
_CssgRadiusClientAddr_Object = MibTableColumn
cssgRadiusClientAddr = _CssgRadiusClientAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 8, 1, 1, 2),
    _CssgRadiusClientAddr_Type()
)
cssgRadiusClientAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgRadiusClientAddr.setStatus("current")
if mibBuilder.loadTexts:
    cssgRadiusClientAddr.setDescription("The network layer address of the Radius client to which SSG acts as Radius Proxy.")
_CssgRadiusClientRowStatus_Type = RowStatus
_CssgRadiusClientRowStatus_Object = MibTableColumn
cssgRadiusClientRowStatus = _CssgRadiusClientRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 8, 1, 1, 3),
    _CssgRadiusClientRowStatus_Type()
)
cssgRadiusClientRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgRadiusClientRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgRadiusClientRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgPortMap_ObjectIdentity = ObjectIdentity
cssgPortMap = _CssgPortMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9)
)
_CssgPortMapLength_Type = Unsigned32
_CssgPortMapLength_Object = MibScalar
cssgPortMapLength = _CssgPortMapLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 1),
    _CssgPortMapLength_Type()
)
cssgPortMapLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgPortMapLength.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapLength.setDescription("The length of the port-bundle i.e, no of ports in a bundle.")
_CssgPortMapTable_Object = MibTable
cssgPortMapTable = _CssgPortMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 2)
)
if mibBuilder.loadTexts:
    cssgPortMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapTable.setDescription("The list of TCP Port-maps.")
_CssgPortMapEntry_Object = MibTableRow
cssgPortMapEntry = _CssgPortMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 2, 1)
)
cssgPortMapEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgPortMapSourceIpType"),
    (0, "CISCO-SSG-MIB", "cssgPortMapSourceIp"),
)
if mibBuilder.loadTexts:
    cssgPortMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapEntry.setDescription("An entry in the cssgPortMapTable.")
_CssgPortMapSourceIpType_Type = InetAddressType
_CssgPortMapSourceIpType_Object = MibTableColumn
cssgPortMapSourceIpType = _CssgPortMapSourceIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 2, 1, 1),
    _CssgPortMapSourceIpType_Type()
)
cssgPortMapSourceIpType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgPortMapSourceIpType.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapSourceIpType.setDescription("A value that represents the type of the IP address stored in cssgPortMapSourceIP object.")
_CssgPortMapSourceIp_Type = InetAddress
_CssgPortMapSourceIp_Object = MibTableColumn
cssgPortMapSourceIp = _CssgPortMapSourceIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 2, 1, 2),
    _CssgPortMapSourceIp_Type()
)
cssgPortMapSourceIp.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgPortMapSourceIp.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapSourceIp.setDescription("Specifies SSG source IP addresses to be used while NATting packets from downstream traffic i.e., traffic from Subscriber to SSG.")
_CssgPortMapPortRangeFrom_Type = CiscoPort
_CssgPortMapPortRangeFrom_Object = MibTableColumn
cssgPortMapPortRangeFrom = _CssgPortMapPortRangeFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 2, 1, 3),
    _CssgPortMapPortRangeFrom_Type()
)
cssgPortMapPortRangeFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgPortMapPortRangeFrom.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapPortRangeFrom.setDescription("The lower limit of the range ports in the Port Map.")
_CssgPortMapPortRangeTo_Type = CiscoPort
_CssgPortMapPortRangeTo_Object = MibTableColumn
cssgPortMapPortRangeTo = _CssgPortMapPortRangeTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 2, 1, 4),
    _CssgPortMapPortRangeTo_Type()
)
cssgPortMapPortRangeTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgPortMapPortRangeTo.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapPortRangeTo.setDescription("The upper limit of the range ports in the Port Map.")
_CssgPortMapRowStatus_Type = RowStatus
_CssgPortMapRowStatus_Object = MibTableColumn
cssgPortMapRowStatus = _CssgPortMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 9, 2, 1, 5),
    _CssgPortMapRowStatus_Type()
)
cssgPortMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cssgPortMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cssgPortMapRowStatus.setDescription("The status of this table entry. This object can also be used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. cssgPortMapPortRangeFrom and cssgPortMapPortRangeTo are mandatory objects in a create request. To delete a row, set this object to 'destroy'.")
_CssgTal_ObjectIdentity = ObjectIdentity
cssgTal = _CssgTal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10)
)
_CssgTalWaitingForAuthUsers_Type = Gauge32
_CssgTalWaitingForAuthUsers_Object = MibScalar
cssgTalWaitingForAuthUsers = _CssgTalWaitingForAuthUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 1),
    _CssgTalWaitingForAuthUsers_Type()
)
cssgTalWaitingForAuthUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalWaitingForAuthUsers.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalWaitingForAuthUsers.setDescription("The number of currently existing users waiting for authorization.")
_CssgTalUnidentifiedUsers_Type = Gauge32
_CssgTalUnidentifiedUsers_Object = MibScalar
cssgTalUnidentifiedUsers = _CssgTalUnidentifiedUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 2),
    _CssgTalUnidentifiedUsers_Type()
)
cssgTalUnidentifiedUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalUnidentifiedUsers.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUnidentifiedUsers.setDescription("The number of currently existing unidentified users. These are users for which there was no response received from AAA and hence it is not clear if they are valid users.")
_CssgTalSuspectUsers_Type = Gauge32
_CssgTalSuspectUsers_Object = MibScalar
cssgTalSuspectUsers = _CssgTalSuspectUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 3),
    _CssgTalSuspectUsers_Type()
)
cssgTalSuspectUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalSuspectUsers.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalSuspectUsers.setDescription("The number of currently existing Suspect Users.")
_CssgTalPassthroughUsers_Type = Gauge32
_CssgTalPassthroughUsers_Object = MibScalar
cssgTalPassthroughUsers = _CssgTalPassthroughUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 4),
    _CssgTalPassthroughUsers_Type()
)
cssgTalPassthroughUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalPassthroughUsers.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalPassthroughUsers.setDescription("The number of currently existing transparent pass-through users.")
_CssgTalMaxAuthRate_Type = Unsigned32
_CssgTalMaxAuthRate_Object = MibScalar
cssgTalMaxAuthRate = _CssgTalMaxAuthRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 5),
    _CssgTalMaxAuthRate_Type()
)
cssgTalMaxAuthRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalMaxAuthRate.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalMaxAuthRate.setDescription("Maximum rate of authorization requests per second. At a given time, the maximum rate of authorization requests will overwrite the previous value.")
_CssgTalMaxAuthRateTimestamp_Type = DateAndTime
_CssgTalMaxAuthRateTimestamp_Object = MibScalar
cssgTalMaxAuthRateTimestamp = _CssgTalMaxAuthRateTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 6),
    _CssgTalMaxAuthRateTimestamp_Type()
)
cssgTalMaxAuthRateTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalMaxAuthRateTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalMaxAuthRateTimestamp.setDescription("This is the local time on the SSG when the Maximum rate of authorization requests per second, indicated by cssgTalMaxAuthRate, was recorded.")
_CssgTalMinAuthRate_Type = Unsigned32
_CssgTalMinAuthRate_Object = MibScalar
cssgTalMinAuthRate = _CssgTalMinAuthRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 7),
    _CssgTalMinAuthRate_Type()
)
cssgTalMinAuthRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalMinAuthRate.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalMinAuthRate.setDescription("Minimum rate of authorization requests per second. At a given time, the minimum rate of authorization requests will overwrite the previous value.")
_CssgTalMinAuthRateTimestamp_Type = DateAndTime
_CssgTalMinAuthRateTimestamp_Object = MibScalar
cssgTalMinAuthRateTimestamp = _CssgTalMinAuthRateTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 8),
    _CssgTalMinAuthRateTimestamp_Type()
)
cssgTalMinAuthRateTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalMinAuthRateTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalMinAuthRateTimestamp.setDescription("This is the local time on the SSG when the Minimum rate of authorization requests per second, indicated by cssgTalMinAuthRate, was recorded.")
_CssgTalCurrentAuthRate_Type = Unsigned32
_CssgTalCurrentAuthRate_Object = MibScalar
cssgTalCurrentAuthRate = _CssgTalCurrentAuthRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 9),
    _CssgTalCurrentAuthRate_Type()
)
cssgTalCurrentAuthRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalCurrentAuthRate.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalCurrentAuthRate.setDescription("The last recorded rate of authorization requests per second, on SSG.")
_CssgTalCurrentAuthRateTimestamp_Type = DateAndTime
_CssgTalCurrentAuthRateTimestamp_Object = MibScalar
cssgTalCurrentAuthRateTimestamp = _CssgTalCurrentAuthRateTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 10),
    _CssgTalCurrentAuthRateTimestamp_Type()
)
cssgTalCurrentAuthRateTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalCurrentAuthRateTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalCurrentAuthRateTimestamp.setDescription("This is the local time on the SSG when cssgTalCurrentAuthRate, was recorded.")


class _CssgTalResetAuthRates_Type(Integer32):
    """Custom type cssgTalResetAuthRates based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("reset", 2))
    )


_CssgTalResetAuthRates_Type.__name__ = "Integer32"
_CssgTalResetAuthRates_Object = MibScalar
cssgTalResetAuthRates = _CssgTalResetAuthRates_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 11),
    _CssgTalResetAuthRates_Type()
)
cssgTalResetAuthRates.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalResetAuthRates.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalResetAuthRates.setDescription("Setting this variable to 'reset' indicates that the Minimum and Maximum rates of authorization would be reset to the last recorded rate of authorization requests per second. Setting it to 'unknown' will not result in any changes. An snmp-get on this value will always return 'unknown'.")
_CssgTalMaxPendingAuthReqs_Type = Unsigned32
_CssgTalMaxPendingAuthReqs_Object = MibScalar
cssgTalMaxPendingAuthReqs = _CssgTalMaxPendingAuthReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 12),
    _CssgTalMaxPendingAuthReqs_Type()
)
cssgTalMaxPendingAuthReqs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalMaxPendingAuthReqs.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalMaxPendingAuthReqs.setDescription("The maximum number of outstanding TAL authorization requests allowed on SSG. If the number of authorization requests goes beyond this value, SSG does a SYS log message and any packets received that would result in SSG sending a new radius request will be dropped at the CEF path itself. When this value is set, it will be applicable from that point onwards. If the number of existing requests exceeds the new values, these requests will not be discarded.")
_CssgTalMaxAuthReqsRate_Type = Unsigned32
_CssgTalMaxAuthReqsRate_Object = MibScalar
cssgTalMaxAuthReqsRate = _CssgTalMaxAuthReqsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 13),
    _CssgTalMaxAuthReqsRate_Type()
)
cssgTalMaxAuthReqsRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalMaxAuthReqsRate.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalMaxAuthReqsRate.setDescription("The maximum number of authorization requests per second allowed on SSG. If this value is set, SSG throttles the authorization requests sent per second as per this value.")


class _CssgTalDropPakDuringAuthorization_Type(TruthValue):
    """Custom type cssgTalDropPakDuringAuthorization based on TruthValue"""
    defaultValue = 2


_CssgTalDropPakDuringAuthorization_Type.__name__ = "TruthValue"
_CssgTalDropPakDuringAuthorization_Object = MibScalar
cssgTalDropPakDuringAuthorization = _CssgTalDropPakDuringAuthorization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 14),
    _CssgTalDropPakDuringAuthorization_Type()
)
cssgTalDropPakDuringAuthorization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalDropPakDuringAuthorization.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalDropPakDuringAuthorization.setDescription("The value 'true' indicates that any packets that are received from the user during user authorization would be dropped. The value 'false' indicates that the packets will not be dropped.")


class _CssgTalUnidentifiedUserAllowTraff_Type(TruthValue):
    """Custom type cssgTalUnidentifiedUserAllowTraff based on TruthValue"""
    defaultValue = 2


_CssgTalUnidentifiedUserAllowTraff_Type.__name__ = "TruthValue"
_CssgTalUnidentifiedUserAllowTraff_Object = MibScalar
cssgTalUnidentifiedUserAllowTraff = _CssgTalUnidentifiedUserAllowTraff_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 15),
    _CssgTalUnidentifiedUserAllowTraff_Type()
)
cssgTalUnidentifiedUserAllowTraff.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalUnidentifiedUserAllowTraff.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUnidentifiedUserAllowTraff.setDescription("The value 'true' indicates that traffic from/to unidentified users would be allowed. A value of 'false' indicates that traffic from/to unidentified users will not be allowed.")


class _CssgTalMaxSuspectUsers_Type(Unsigned32):
    """Custom type cssgTalMaxSuspectUsers based on Unsigned32"""
    defaultValue = 5000


_CssgTalMaxSuspectUsers_Type.__name__ = "Unsigned32"
_CssgTalMaxSuspectUsers_Object = MibScalar
cssgTalMaxSuspectUsers = _CssgTalMaxSuspectUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 16),
    _CssgTalMaxSuspectUsers_Type()
)
cssgTalMaxSuspectUsers.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalMaxSuspectUsers.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalMaxSuspectUsers.setDescription("The maximum number of suspect users allowed.")


class _CssgTalSuspectUserTimeout_Type(Unsigned32):
    """Custom type cssgTalSuspectUserTimeout based on Unsigned32"""
    defaultValue = 60


_CssgTalSuspectUserTimeout_Type.__name__ = "Unsigned32"
_CssgTalSuspectUserTimeout_Object = MibScalar
cssgTalSuspectUserTimeout = _CssgTalSuspectUserTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 17),
    _CssgTalSuspectUserTimeout_Type()
)
cssgTalSuspectUserTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalSuspectUserTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalSuspectUserTimeout.setDescription("The timeout value for a suspect user in minutes. If a packet is received for a suspect user, then packets from/to this user will be dropped/tcp-redirected, until a value of cssgTalSuspectUserTimeout is reached. After this timeout, any new traffic received by SSG from the suspect user will trigger the TAL procedure all over again.")


class _CssgTalUnidentifiedUserTimeout_Type(Unsigned32):
    """Custom type cssgTalUnidentifiedUserTimeout based on Unsigned32"""
    defaultValue = 10


_CssgTalUnidentifiedUserTimeout_Type.__name__ = "Unsigned32"
_CssgTalUnidentifiedUserTimeout_Object = MibScalar
cssgTalUnidentifiedUserTimeout = _CssgTalUnidentifiedUserTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 18),
    _CssgTalUnidentifiedUserTimeout_Type()
)
cssgTalUnidentifiedUserTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cssgTalUnidentifiedUserTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUnidentifiedUserTimeout.setDescription("The timeout value for an unidentified user in minutes. After this time expiry, authorization will be done again when a packet is received from this user.")
_CssgTalUserInfoTable_Object = MibTable
cssgTalUserInfoTable = _CssgTalUserInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 19)
)
if mibBuilder.loadTexts:
    cssgTalUserInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUserInfoTable.setDescription("A list of all the transparent users, along with their user-state.")
_CssgTalUserInfoEntry_Object = MibTableRow
cssgTalUserInfoEntry = _CssgTalUserInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 19, 1)
)
cssgTalUserInfoEntry.setIndexNames(
    (0, "CISCO-SSG-MIB", "cssgTalUserIPAddressType"),
    (0, "CISCO-SSG-MIB", "cssgTalUserIPAddress"),
)
if mibBuilder.loadTexts:
    cssgTalUserInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUserInfoEntry.setDescription("A conceptual row in the TAL user info table.")
_CssgTalUserIPAddressType_Type = InetAddressType
_CssgTalUserIPAddressType_Object = MibTableColumn
cssgTalUserIPAddressType = _CssgTalUserIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 19, 1, 1),
    _CssgTalUserIPAddressType_Type()
)
cssgTalUserIPAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgTalUserIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUserIPAddressType.setDescription("This is the IP address type of a particular transparent user and is used as index (together with cssgTalUserIPAddress) to identify a unique entry in the Tal User Info table.")
_CssgTalUserIPAddress_Type = InetAddress
_CssgTalUserIPAddress_Object = MibTableColumn
cssgTalUserIPAddress = _CssgTalUserIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 19, 1, 2),
    _CssgTalUserIPAddress_Type()
)
cssgTalUserIPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cssgTalUserIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUserIPAddress.setDescription("IP Address of the transparent user.")


class _CssgTalUserState_Type(Integer32):
    """Custom type cssgTalUserState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("authorizing", 2),
          ("unidentified", 3),
          ("suspect", 4),
          ("passthrough", 5))
    )


_CssgTalUserState_Type.__name__ = "Integer32"
_CssgTalUserState_Object = MibTableColumn
cssgTalUserState = _CssgTalUserState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 1, 10, 19, 1, 3),
    _CssgTalUserState_Type()
)
cssgTalUserState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cssgTalUserState.setStatus("current")
if mibBuilder.loadTexts:
    cssgTalUserState.setDescription("The state of the transparent user.")
_CiscoSsgMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSsgMIBConformance = _CiscoSsgMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3)
)
_CiscoSsgMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSsgMIBCompliances = _CiscoSsgMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 1)
)
_CiscoSsgMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSsgMIBGroups = _CiscoSsgMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2)
)

# Managed Objects groups

ciscoSsgCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 1)
)
ciscoSsgCfgGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgCfgSsgEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoDomainMode"),
        ("CISCO-SSG-MIB", "cssgCfgLocalForwardingEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoLogOffMode"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusProxyEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirectEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoDomainNatEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgPortBundleHostKeyEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgTransPassThroughEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoLogOffInterval"),
        ("CISCO-SSG-MIB", "cssgCfgAutoLogOffIcmpRetries"),
        ("CISCO-SSG-MIB", "cssgCfgMaxServicesPerUser"),
        ("CISCO-SSG-MIB", "cssgCfgAccountingEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgDefaultNetworkType"),
        ("CISCO-SSG-MIB", "cssgCfgDefaultNetwork"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusAuthenPort"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusAccountingPort"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusFwdAcctPktsEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAccountingInterval"),
        ("CISCO-SSG-MIB", "cssgCfgTCPRedirGrpForUnAuthUsers"),
        ("CISCO-SSG-MIB", "cssgCfgTCPRedirGrpForUnAuthServ"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirGrpForSMTP"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirGrpForInitialCapt"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirGrpForAdvCapt"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusClntRbtNotifEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAAAServerDownNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoSsgCfgGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSsgCfgGroup.setDescription("A collection of configurable parameters in SSG MIB.")

ciscoSsgStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 2)
)
ciscoSsgStatsGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgStatsLoginAttempts"),
        ("CISCO-SSG-MIB", "cssgStatsLoginsSuccessful"),
        ("CISCO-SSG-MIB", "cssgStatsActiveSessions"),
        ("CISCO-SSG-MIB", "cssgStatsActiveHosts"),
        ("CISCO-SSG-MIB", "cssgStatsActiveServices"),
        ("CISCO-SSG-MIB", "cssgStatsPODs"))
)
if mibBuilder.loadTexts:
    ciscoSsgStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgStatsGroup.setDescription("A collection of statistics objects for SSG MIB.")

ciscoSsgServicesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 3)
)
ciscoSsgServicesGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgServiceMode"),
        ("CISCO-SSG-MIB", "cssgServiceType"),
        ("CISCO-SSG-MIB", "cssgServiceIdleTimeout"),
        ("CISCO-SSG-MIB", "cssgServiceSessionTimeout"),
        ("CISCO-SSG-MIB", "cssgServiceActiveSessions"),
        ("CISCO-SSG-MIB", "cssgServiceDNSPrimaryIpType"),
        ("CISCO-SSG-MIB", "cssgServiceDNSPrimary"),
        ("CISCO-SSG-MIB", "cssgServiceDNSSecondaryIpType"),
        ("CISCO-SSG-MIB", "cssgServiceDNSSecondary"),
        ("CISCO-SSG-MIB", "cssgServiceUpstreamQOSEnabled"),
        ("CISCO-SSG-MIB", "cssgServiceDownStreamQOSEnabled"),
        ("CISCO-SSG-MIB", "cssgServiceOpenGarden"),
        ("CISCO-SSG-MIB", "cssgServicePrepaid"),
        ("CISCO-SSG-MIB", "cssgServiceRoutePermission"))
)
if mibBuilder.loadTexts:
    ciscoSsgServicesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgServicesGroup.setDescription("A collection of objects pertaining to Services.")

ciscoSsgExclusionsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 4)
)
ciscoSsgExclusionsGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgExcludedAPNRowStatus"),
        ("CISCO-SSG-MIB", "cssgExcludedDomainRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSsgExclusionsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgExclusionsGroup.setDescription("A collection of objects pertaining to excluded APN/Domain.")

ciscoSsgTcpRedirectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 5)
)
ciscoSsgTcpRedirectGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgTcpRedirectGrpRowStatus"),
        ("CISCO-SSG-MIB", "cssgNetworkGrpNetRowStatus"),
        ("CISCO-SSG-MIB", "cssgPortGrpPortRowStatus"),
        ("CISCO-SSG-MIB", "cssgTcpRedirNetworkMapGrpName"),
        ("CISCO-SSG-MIB", "cssgTcpRedirNetworkGrpMapRowStat"),
        ("CISCO-SSG-MIB", "cssgTcpRedirPortMapGrpName"),
        ("CISCO-SSG-MIB", "cssgTcpRedirPortGrpMapRowStat"),
        ("CISCO-SSG-MIB", "cssgTcpRedirPortNo"),
        ("CISCO-SSG-MIB", "cssgTcpRedirPortNoMapRowStat"))
)
if mibBuilder.loadTexts:
    ciscoSsgTcpRedirectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgTcpRedirectGroup.setDescription("A collection of objects pertaining to TCP Redirect.")

ciscoSsgServiceInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 6)
)
ciscoSsgServiceInterfaceGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgServiceIfIndex"),
        ("CISCO-SSG-MIB", "cssgServiceIfRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSsgServiceInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgServiceInterfaceGroup.setDescription("A collection of objects pertaining to Service-Interface bind.")

ciscoSsgRadiusClientsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 7)
)
ciscoSsgRadiusClientsGroup.setObjects(
    ("CISCO-SSG-MIB", "cssgRadiusClientRowStatus")
)
if mibBuilder.loadTexts:
    ciscoSsgRadiusClientsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgRadiusClientsGroup.setDescription("A collection of objects pertaining to Radius Client.")

ciscoSsgPortMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 8)
)
ciscoSsgPortMapGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgPortMapLength"),
        ("CISCO-SSG-MIB", "cssgPortMapPortRangeFrom"),
        ("CISCO-SSG-MIB", "cssgPortMapPortRangeTo"),
        ("CISCO-SSG-MIB", "cssgPortMapRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSsgPortMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgPortMapGroup.setDescription("A collection of objects pertaining to Port Map Group.")

ciscoSsgCfgGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 10)
)
ciscoSsgCfgGroupRev1.setObjects(
      *(("CISCO-SSG-MIB", "cssgCfgSsgEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoDomainMode"),
        ("CISCO-SSG-MIB", "cssgCfgLocalForwardingEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoLogOffMode"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusProxyEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirectEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoDomainNatEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgPortBundleHostKeyEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgTransPassThroughEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAutoLogOffInterval"),
        ("CISCO-SSG-MIB", "cssgCfgAutoLogOffIcmpRetries"),
        ("CISCO-SSG-MIB", "cssgCfgMaxServicesPerUser"),
        ("CISCO-SSG-MIB", "cssgCfgAccountingEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgDefaultNetworkType"),
        ("CISCO-SSG-MIB", "cssgCfgDefaultNetwork"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusAuthenPort"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusAccountingPort"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusFwdAcctPktsEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAccountingInterval"),
        ("CISCO-SSG-MIB", "cssgCfgTCPRedirGrpForUnAuthUsers"),
        ("CISCO-SSG-MIB", "cssgCfgTCPRedirGrpForUnAuthServ"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirGrpForSMTP"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirGrpForInitialCapt"),
        ("CISCO-SSG-MIB", "cssgCfgTcpRedirGrpForAdvCapt"),
        ("CISCO-SSG-MIB", "cssgCfgRadiusClntRbtNotifEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgAAAServerDownNotifEnabled"),
        ("CISCO-SSG-MIB", "cssgCfgTalEnabled"))
)
if mibBuilder.loadTexts:
    ciscoSsgCfgGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgCfgGroupRev1.setDescription("A collection of configurable parameters in SSG MIB.")

ciscoSsgTalUserInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 11)
)
ciscoSsgTalUserInfoGroup.setObjects(
      *(("CISCO-SSG-MIB", "cssgTalWaitingForAuthUsers"),
        ("CISCO-SSG-MIB", "cssgTalUnidentifiedUsers"),
        ("CISCO-SSG-MIB", "cssgTalSuspectUsers"),
        ("CISCO-SSG-MIB", "cssgTalPassthroughUsers"),
        ("CISCO-SSG-MIB", "cssgTalMaxAuthRate"),
        ("CISCO-SSG-MIB", "cssgTalMaxAuthRateTimestamp"),
        ("CISCO-SSG-MIB", "cssgTalMinAuthRate"),
        ("CISCO-SSG-MIB", "cssgTalMinAuthRateTimestamp"),
        ("CISCO-SSG-MIB", "cssgTalCurrentAuthRate"),
        ("CISCO-SSG-MIB", "cssgTalCurrentAuthRateTimestamp"),
        ("CISCO-SSG-MIB", "cssgTalResetAuthRates"),
        ("CISCO-SSG-MIB", "cssgTalMaxPendingAuthReqs"),
        ("CISCO-SSG-MIB", "cssgTalMaxAuthReqsRate"),
        ("CISCO-SSG-MIB", "cssgTalDropPakDuringAuthorization"),
        ("CISCO-SSG-MIB", "cssgTalUnidentifiedUserAllowTraff"),
        ("CISCO-SSG-MIB", "cssgTalMaxSuspectUsers"),
        ("CISCO-SSG-MIB", "cssgTalSuspectUserTimeout"),
        ("CISCO-SSG-MIB", "cssgTalUnidentifiedUserTimeout"),
        ("CISCO-SSG-MIB", "cssgTalUserState"))
)
if mibBuilder.loadTexts:
    ciscoSsgTalUserInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSsgTalUserInfoGroup.setDescription("A collection of objects pertaining to Transparent Auto-Logon Group.")


# Notification objects

ciscoSsgRadiusClientReboot = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 0, 1)
)
if mibBuilder.loadTexts:
    ciscoSsgRadiusClientReboot.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSsgRadiusClientReboot.setDescription("The notification is sent when the connectivity to GGSN is lost.")

ciscoSsgRadiusAAAServerDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 0, 2)
)
if mibBuilder.loadTexts:
    ciscoSsgRadiusAAAServerDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSsgRadiusAAAServerDown.setDescription("The notification is sent when the connectivity to AAA is lost or when AAA Server is down.")


# Notifications groups

ciscoSsgNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 2, 9)
)
ciscoSsgNotificationGroup.setObjects(
      *(("CISCO-SSG-MIB", "ciscoSsgRadiusClientReboot"),
        ("CISCO-SSG-MIB", "ciscoSsgRadiusAAAServerDown"))
)
if mibBuilder.loadTexts:
    ciscoSsgNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSsgNotificationGroup.setDescription("A collection of notifications generated by SSG.")


# Agent capabilities


# Module compliance

ciscoSsgMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 1, 1)
)
ciscoSsgMIBCompliance.setObjects(
      *(("CISCO-SSG-MIB", "ciscoSsgCfgGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgStatsGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgServicesGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgExclusionsGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgTcpRedirectGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgServiceInterfaceGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgRadiusClientsGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgPortMapGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoSsgMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSsgMIBCompliance.setDescription("The compliance statement for entities which implement CISCO-SSG-MIB.")

ciscoSsgMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 260, 3, 1, 2)
)
ciscoSsgMIBComplianceRev1.setObjects(
      *(("CISCO-SSG-MIB", "ciscoSsgCfgGroupRev1"),
        ("CISCO-SSG-MIB", "ciscoSsgStatsGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgServicesGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgExclusionsGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgTcpRedirectGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgServiceInterfaceGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgRadiusClientsGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgPortMapGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgNotificationGroup"),
        ("CISCO-SSG-MIB", "ciscoSsgTalUserInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoSsgMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSsgMIBComplianceRev1.setDescription("The compliance statement for entities which implement CISCO-SSG-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SSG-MIB",
    **{"ciscoSsgMIB": ciscoSsgMIB,
       "ciscoSsgMIBNotifications": ciscoSsgMIBNotifications,
       "ciscoSsgRadiusClientReboot": ciscoSsgRadiusClientReboot,
       "ciscoSsgRadiusAAAServerDown": ciscoSsgRadiusAAAServerDown,
       "ciscoSsgMIBObjects": ciscoSsgMIBObjects,
       "cssgCfgObjects": cssgCfgObjects,
       "cssgCfgSsgEnabled": cssgCfgSsgEnabled,
       "cssgCfgAutoDomainMode": cssgCfgAutoDomainMode,
       "cssgCfgLocalForwardingEnabled": cssgCfgLocalForwardingEnabled,
       "cssgCfgAutoLogOffMode": cssgCfgAutoLogOffMode,
       "cssgCfgRadiusProxyEnabled": cssgCfgRadiusProxyEnabled,
       "cssgCfgTcpRedirectEnabled": cssgCfgTcpRedirectEnabled,
       "cssgCfgAutoDomainNatEnabled": cssgCfgAutoDomainNatEnabled,
       "cssgCfgPortBundleHostKeyEnabled": cssgCfgPortBundleHostKeyEnabled,
       "cssgCfgTransPassThroughEnabled": cssgCfgTransPassThroughEnabled,
       "cssgCfgAutoLogOffInterval": cssgCfgAutoLogOffInterval,
       "cssgCfgAutoLogOffIcmpRetries": cssgCfgAutoLogOffIcmpRetries,
       "cssgCfgMaxServicesPerUser": cssgCfgMaxServicesPerUser,
       "cssgCfgAccountingEnabled": cssgCfgAccountingEnabled,
       "cssgCfgDefaultNetworkType": cssgCfgDefaultNetworkType,
       "cssgCfgDefaultNetwork": cssgCfgDefaultNetwork,
       "cssgCfgRadiusAuthenPort": cssgCfgRadiusAuthenPort,
       "cssgCfgRadiusAccountingPort": cssgCfgRadiusAccountingPort,
       "cssgCfgRadiusFwdAcctPktsEnabled": cssgCfgRadiusFwdAcctPktsEnabled,
       "cssgCfgAccountingInterval": cssgCfgAccountingInterval,
       "cssgCfgTCPRedirGrpForUnAuthUsers": cssgCfgTCPRedirGrpForUnAuthUsers,
       "cssgCfgTCPRedirGrpForUnAuthServ": cssgCfgTCPRedirGrpForUnAuthServ,
       "cssgCfgTcpRedirGrpForSMTP": cssgCfgTcpRedirGrpForSMTP,
       "cssgCfgTcpRedirGrpForInitialCapt": cssgCfgTcpRedirGrpForInitialCapt,
       "cssgCfgTcpRedirGrpForAdvCapt": cssgCfgTcpRedirGrpForAdvCapt,
       "cssgCfgRadiusClntRbtNotifEnabled": cssgCfgRadiusClntRbtNotifEnabled,
       "cssgCfgAAAServerDownNotifEnabled": cssgCfgAAAServerDownNotifEnabled,
       "cssgCfgTalEnabled": cssgCfgTalEnabled,
       "cssgStatsObjects": cssgStatsObjects,
       "cssgStatsLoginAttempts": cssgStatsLoginAttempts,
       "cssgStatsLoginsSuccessful": cssgStatsLoginsSuccessful,
       "cssgStatsActiveSessions": cssgStatsActiveSessions,
       "cssgStatsActiveHosts": cssgStatsActiveHosts,
       "cssgStatsActiveServices": cssgStatsActiveServices,
       "cssgStatsPODs": cssgStatsPODs,
       "cssgService": cssgService,
       "cssgServiceTable": cssgServiceTable,
       "cssgServiceEntry": cssgServiceEntry,
       "cssgServiceName": cssgServiceName,
       "cssgServiceMode": cssgServiceMode,
       "cssgServiceType": cssgServiceType,
       "cssgServiceIdleTimeout": cssgServiceIdleTimeout,
       "cssgServiceSessionTimeout": cssgServiceSessionTimeout,
       "cssgServiceActiveSessions": cssgServiceActiveSessions,
       "cssgServiceDNSPrimaryIpType": cssgServiceDNSPrimaryIpType,
       "cssgServiceDNSPrimary": cssgServiceDNSPrimary,
       "cssgServiceDNSSecondaryIpType": cssgServiceDNSSecondaryIpType,
       "cssgServiceDNSSecondary": cssgServiceDNSSecondary,
       "cssgServiceUpstreamQOSEnabled": cssgServiceUpstreamQOSEnabled,
       "cssgServiceDownStreamQOSEnabled": cssgServiceDownStreamQOSEnabled,
       "cssgServiceOpenGarden": cssgServiceOpenGarden,
       "cssgServicePrepaid": cssgServicePrepaid,
       "cssgServiceRouteTable": cssgServiceRouteTable,
       "cssgServiceRouteEntry": cssgServiceRouteEntry,
       "cssgServiceRouteType": cssgServiceRouteType,
       "cssgServiceRouteAddr": cssgServiceRouteAddr,
       "cssgServiceRouteMaskType": cssgServiceRouteMaskType,
       "cssgServiceRouteMask": cssgServiceRouteMask,
       "cssgServiceRoutePermission": cssgServiceRoutePermission,
       "cssgExcludedAPN": cssgExcludedAPN,
       "cssgExcludedAPNTable": cssgExcludedAPNTable,
       "cssgExcludedAPNEntry": cssgExcludedAPNEntry,
       "cssgExcludedAPNName": cssgExcludedAPNName,
       "cssgExcludedAPNRowStatus": cssgExcludedAPNRowStatus,
       "cssgExcludedDomain": cssgExcludedDomain,
       "cssgExcludedDomainTable": cssgExcludedDomainTable,
       "cssgExcludedDomainEntry": cssgExcludedDomainEntry,
       "cssgExcludedDomainName": cssgExcludedDomainName,
       "cssgExcludedDomainRowStatus": cssgExcludedDomainRowStatus,
       "cssgTcpRedirect": cssgTcpRedirect,
       "cssgTcpRedirectGrpTable": cssgTcpRedirectGrpTable,
       "cssgTcpRedirectGrpEntry": cssgTcpRedirectGrpEntry,
       "cssgTcpRedirectGrpName": cssgTcpRedirectGrpName,
       "cssgTcpRedirectGrpServerAddrType": cssgTcpRedirectGrpServerAddrType,
       "cssgTcpRedirectGrpServerAddr": cssgTcpRedirectGrpServerAddr,
       "cssgTcpRedirectGrpServerPort": cssgTcpRedirectGrpServerPort,
       "cssgTcpRedirectGrpRowStatus": cssgTcpRedirectGrpRowStatus,
       "cssgNetworkGrpTable": cssgNetworkGrpTable,
       "cssgNetworkGrpEntry": cssgNetworkGrpEntry,
       "cssgNetworkGrpName": cssgNetworkGrpName,
       "cssgNetworkGrpNetIpType": cssgNetworkGrpNetIpType,
       "cssgNetworkGrpNetIpAddr": cssgNetworkGrpNetIpAddr,
       "cssgNetworkGrpNetMaskType": cssgNetworkGrpNetMaskType,
       "cssgNetworkGrpNetMask": cssgNetworkGrpNetMask,
       "cssgNetworkGrpNetRowStatus": cssgNetworkGrpNetRowStatus,
       "cssgPortGrpTable": cssgPortGrpTable,
       "cssgPortGrpEntry": cssgPortGrpEntry,
       "cssgPortGrpName": cssgPortGrpName,
       "cssgPortGrpPortNo": cssgPortGrpPortNo,
       "cssgPortGrpPortRowStatus": cssgPortGrpPortRowStatus,
       "cssgTcpRedirNetworkGrpMapTable": cssgTcpRedirNetworkGrpMapTable,
       "cssgTcpRedirNetworkGrpMapEntry": cssgTcpRedirNetworkGrpMapEntry,
       "cssgTcpRedirNetworkMapGrpName": cssgTcpRedirNetworkMapGrpName,
       "cssgTcpRedirNetworkGrpMapRowStat": cssgTcpRedirNetworkGrpMapRowStat,
       "cssgTcpRedirPortGrpMapTable": cssgTcpRedirPortGrpMapTable,
       "cssgTcpRedirPortGrpMapEntry": cssgTcpRedirPortGrpMapEntry,
       "cssgTcpRedirPortMapGrpName": cssgTcpRedirPortMapGrpName,
       "cssgTcpRedirPortGrpMapRowStat": cssgTcpRedirPortGrpMapRowStat,
       "cssgTcpRedirPortNoMapTable": cssgTcpRedirPortNoMapTable,
       "cssgTcpRedirPortNoMapEntry": cssgTcpRedirPortNoMapEntry,
       "cssgTcpRedirPortNo": cssgTcpRedirPortNo,
       "cssgTcpRedirPortNoMapRowStat": cssgTcpRedirPortNoMapRowStat,
       "cssgServiceIfBinds": cssgServiceIfBinds,
       "cssgServiceIfBindTable": cssgServiceIfBindTable,
       "cssgServiceIfBindEntry": cssgServiceIfBindEntry,
       "cssgServiceIfIndex": cssgServiceIfIndex,
       "cssgServiceIfRowStatus": cssgServiceIfRowStatus,
       "cssgRadiusClients": cssgRadiusClients,
       "cssgRadiusClientTable": cssgRadiusClientTable,
       "cssgRadiusClientEntry": cssgRadiusClientEntry,
       "cssgRadiusClientAddrType": cssgRadiusClientAddrType,
       "cssgRadiusClientAddr": cssgRadiusClientAddr,
       "cssgRadiusClientRowStatus": cssgRadiusClientRowStatus,
       "cssgPortMap": cssgPortMap,
       "cssgPortMapLength": cssgPortMapLength,
       "cssgPortMapTable": cssgPortMapTable,
       "cssgPortMapEntry": cssgPortMapEntry,
       "cssgPortMapSourceIpType": cssgPortMapSourceIpType,
       "cssgPortMapSourceIp": cssgPortMapSourceIp,
       "cssgPortMapPortRangeFrom": cssgPortMapPortRangeFrom,
       "cssgPortMapPortRangeTo": cssgPortMapPortRangeTo,
       "cssgPortMapRowStatus": cssgPortMapRowStatus,
       "cssgTal": cssgTal,
       "cssgTalWaitingForAuthUsers": cssgTalWaitingForAuthUsers,
       "cssgTalUnidentifiedUsers": cssgTalUnidentifiedUsers,
       "cssgTalSuspectUsers": cssgTalSuspectUsers,
       "cssgTalPassthroughUsers": cssgTalPassthroughUsers,
       "cssgTalMaxAuthRate": cssgTalMaxAuthRate,
       "cssgTalMaxAuthRateTimestamp": cssgTalMaxAuthRateTimestamp,
       "cssgTalMinAuthRate": cssgTalMinAuthRate,
       "cssgTalMinAuthRateTimestamp": cssgTalMinAuthRateTimestamp,
       "cssgTalCurrentAuthRate": cssgTalCurrentAuthRate,
       "cssgTalCurrentAuthRateTimestamp": cssgTalCurrentAuthRateTimestamp,
       "cssgTalResetAuthRates": cssgTalResetAuthRates,
       "cssgTalMaxPendingAuthReqs": cssgTalMaxPendingAuthReqs,
       "cssgTalMaxAuthReqsRate": cssgTalMaxAuthReqsRate,
       "cssgTalDropPakDuringAuthorization": cssgTalDropPakDuringAuthorization,
       "cssgTalUnidentifiedUserAllowTraff": cssgTalUnidentifiedUserAllowTraff,
       "cssgTalMaxSuspectUsers": cssgTalMaxSuspectUsers,
       "cssgTalSuspectUserTimeout": cssgTalSuspectUserTimeout,
       "cssgTalUnidentifiedUserTimeout": cssgTalUnidentifiedUserTimeout,
       "cssgTalUserInfoTable": cssgTalUserInfoTable,
       "cssgTalUserInfoEntry": cssgTalUserInfoEntry,
       "cssgTalUserIPAddressType": cssgTalUserIPAddressType,
       "cssgTalUserIPAddress": cssgTalUserIPAddress,
       "cssgTalUserState": cssgTalUserState,
       "ciscoSsgMIBConformance": ciscoSsgMIBConformance,
       "ciscoSsgMIBCompliances": ciscoSsgMIBCompliances,
       "ciscoSsgMIBCompliance": ciscoSsgMIBCompliance,
       "ciscoSsgMIBComplianceRev1": ciscoSsgMIBComplianceRev1,
       "ciscoSsgMIBGroups": ciscoSsgMIBGroups,
       "ciscoSsgCfgGroup": ciscoSsgCfgGroup,
       "ciscoSsgStatsGroup": ciscoSsgStatsGroup,
       "ciscoSsgServicesGroup": ciscoSsgServicesGroup,
       "ciscoSsgExclusionsGroup": ciscoSsgExclusionsGroup,
       "ciscoSsgTcpRedirectGroup": ciscoSsgTcpRedirectGroup,
       "ciscoSsgServiceInterfaceGroup": ciscoSsgServiceInterfaceGroup,
       "ciscoSsgRadiusClientsGroup": ciscoSsgRadiusClientsGroup,
       "ciscoSsgPortMapGroup": ciscoSsgPortMapGroup,
       "ciscoSsgNotificationGroup": ciscoSsgNotificationGroup,
       "ciscoSsgCfgGroupRev1": ciscoSsgCfgGroupRev1,
       "ciscoSsgTalUserInfoGroup": ciscoSsgTalUserInfoGroup}
)
