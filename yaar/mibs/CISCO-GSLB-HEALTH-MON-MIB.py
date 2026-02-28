# SNMP MIB module (CISCO-GSLB-HEALTH-MON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GSLB-HEALTH-MON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:17 2026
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

(cgdAnswerId,) = mibBuilder.importSymbols(
    "CISCO-GSLB-DNS-MIB",
    "cgdAnswerId")

(CiscoGslbKalapType,
 CiscoGslbKeepaliveMethod,
 CiscoGslbKeepaliveRate,
 CiscoGslbKeepaliveStatus,
 CiscoGslbKeepaliveTargetType,
 CiscoGslbTerminationMethod) = mibBuilder.importSymbols(
    "CISCO-GSLB-TC-MIB",
    "CiscoGslbKalapType",
    "CiscoGslbKeepaliveMethod",
    "CiscoGslbKeepaliveRate",
    "CiscoGslbKeepaliveStatus",
    "CiscoGslbKeepaliveTargetType",
    "CiscoGslbTerminationMethod")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(sysName,) = mibBuilder.importSymbols(
    "SNMPv2-MIB",
    "sysName")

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

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoGslbHealthMonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600)
)
if mibBuilder.loadTexts:
    ciscoGslbHealthMonMIB.setRevisions(
        ("2007-04-09 00:00",
         "2006-12-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGslbHealthMonMIB.setLastUpdated("200704090000Z")
if mibBuilder.loadTexts:
    ciscoGslbHealthMonMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGslbHealthMonMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoGslbHealthMonMIB.setDescription("The MIB defines objects related to global keepalive properties in GSLB devices. It contains the tables for keep alive configuration and statistics. It also defines related notifications. Acronyms and their description: Keepalive : Keepalive is a method by which the GSLB device periodically checks to see if a resource associated with an answer is still active. The action of checking is known as a keepalive probe. Shared -keepalive : The GSLB device supports the use of shared keepalives to minimize traffic between the GSLB device and the SLBs(Server Load Balancing) that it is monitoring. A shared keepalive identifies a common IP address or resource that provides status for multiple answers. Shared keepalives periodically provide state information (online, offline) of the resources to the GSLB device. VIP : Virtual IP Addresses are used by SLBs to represent content hosted on one or more servers under their control. The use of VIPs is to route content to the proper requesting host without exposing the device's internal IP address. CAPP : Content Application Peering Protocol(CAPP) is a protocol used for intercommunication between content switching devices. Answer : Refers to resources to which the GSLB device resolves DNS requests that it receives. There are three possible types of answers: Virtual IP (VIP) : Addresses associated with a SLB, a web server, a cache, etc. Name Server (NS) : Configured DNS name server on the network that can answer queries that the GSLB device can not resolve. Content Routing : A device which uses a Agent (CRA) resolution process called DNS race to send identical and simultaneous responses back to client D-proxy for proximity determination. HTTPHEAD : The HTTP HEAD keepalive type sends a TCP format HTTP HEAD request to a web server at an address you specify, returning the online status of the device (in the form of a 200 response) as well as information on the web page status and content size.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGslbHealthMonMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoGslbHealthMonMIBNotifs = _CiscoGslbHealthMonMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 0)
)
_CiscoGslbHealthMonMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGslbHealthMonMIBObjects = _CiscoGslbHealthMonMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1)
)
_CghMonNotifControl_ObjectIdentity = ObjectIdentity
cghMonNotifControl = _CghMonNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 1)
)


class _CghMonKalNotifEnable_Type(TruthValue):
    """Custom type cghMonKalNotifEnable based on TruthValue"""
    defaultValue = 2


_CghMonKalNotifEnable_Type.__name__ = "TruthValue"
_CghMonKalNotifEnable_Object = MibScalar
cghMonKalNotifEnable = _CghMonKalNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 1, 1),
    _CghMonKalNotifEnable_Type()
)
cghMonKalNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cghMonKalNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalNotifEnable.setDescription("This object defines the administrative state of sending notifications to signal the transition of the status of keepalives.")
_CghMonNotifObjects_ObjectIdentity = ObjectIdentity
cghMonNotifObjects = _CghMonNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 2)
)
_CghMonKalPrevStatus_Type = CiscoGslbKeepaliveStatus
_CghMonKalPrevStatus_Object = MibScalar
cghMonKalPrevStatus = _CghMonKalPrevStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 2, 1),
    _CghMonKalPrevStatus_Type()
)
cghMonKalPrevStatus.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cghMonKalPrevStatus.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalPrevStatus.setDescription("This object is used for sending the value of cghMonKalStatus before transitioning to new state.")
_CghMonKalGeneralConfig_ObjectIdentity = ObjectIdentity
cghMonKalGeneralConfig = _CghMonKalGeneralConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3)
)


class _CghMonNsQueryDomainName_Type(SnmpAdminString):
    """Custom type cghMonNsQueryDomainName based on SnmpAdminString"""
    defaultValue = OctetString(".")


_CghMonNsQueryDomainName_Type.__name__ = "SnmpAdminString"
_CghMonNsQueryDomainName_Object = MibScalar
cghMonNsQueryDomainName = _CghMonNsQueryDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 1),
    _CghMonNsQueryDomainName_Type()
)
cghMonNsQueryDomainName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cghMonNsQueryDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cghMonNsQueryDomainName.setDescription("This object specifies the default doman name for a keepalive identified by cghMonKalMethod value of 'ns'.")


class _CghMonCappHash_Type(SnmpAdminString):
    """Custom type cghMonCappHash based on SnmpAdminString"""
    defaultValue = OctetString("hash-not-set")


_CghMonCappHash_Type.__name__ = "SnmpAdminString"
_CghMonCappHash_Object = MibScalar
cghMonCappHash = _CghMonCappHash_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 2),
    _CghMonCappHash_Type()
)
cghMonCappHash.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cghMonCappHash.setStatus("current")
if mibBuilder.loadTexts:
    cghMonCappHash.setDescription("This object specifies the default alphanumeric value used to encrypt CAPP data. A keepalive with cghMonKalMethod as 'kalap' uses CAPP for inter-communication between GSLB devices.")


class _CghMonHttpHeadPath_Type(SnmpAdminString):
    """Custom type cghMonHttpHeadPath based on SnmpAdminString"""
    defaultValue = OctetString("/")


_CghMonHttpHeadPath_Type.__name__ = "SnmpAdminString"
_CghMonHttpHeadPath_Object = MibScalar
cghMonHttpHeadPath = _CghMonHttpHeadPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 3),
    _CghMonHttpHeadPath_Type()
)
cghMonHttpHeadPath.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cghMonHttpHeadPath.setStatus("current")
if mibBuilder.loadTexts:
    cghMonHttpHeadPath.setDescription("This object specifies the default path relative to the server website, for a keepalive with cghMonKalMethod as 'httphead'.")


class _CghMonHttpHeadConnTermMethod_Type(CiscoGslbTerminationMethod):
    """Custom type cghMonHttpHeadConnTermMethod based on CiscoGslbTerminationMethod"""
    defaultValue = 2


_CghMonHttpHeadConnTermMethod_Type.__name__ = "CiscoGslbTerminationMethod"
_CghMonHttpHeadConnTermMethod_Object = MibScalar
cghMonHttpHeadConnTermMethod = _CghMonHttpHeadConnTermMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 4),
    _CghMonHttpHeadConnTermMethod_Type()
)
cghMonHttpHeadConnTermMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cghMonHttpHeadConnTermMethod.setStatus("current")
if mibBuilder.loadTexts:
    cghMonHttpHeadConnTermMethod.setDescription("This object specifies the default connection termination method for a keepalive with cghMonKalMethod as 'httphead'.")


class _CghMonTcpConnTermMethod_Type(CiscoGslbTerminationMethod):
    """Custom type cghMonTcpConnTermMethod based on CiscoGslbTerminationMethod"""
    defaultValue = 2


_CghMonTcpConnTermMethod_Type.__name__ = "CiscoGslbTerminationMethod"
_CghMonTcpConnTermMethod_Object = MibScalar
cghMonTcpConnTermMethod = _CghMonTcpConnTermMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 5),
    _CghMonTcpConnTermMethod_Type()
)
cghMonTcpConnTermMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cghMonTcpConnTermMethod.setStatus("current")
if mibBuilder.loadTexts:
    cghMonTcpConnTermMethod.setDescription("This object specifies the default connection termination method for a keepalive with cghMonKalMethod as 'tcp'.")


class _CghMonCraDecay_Type(Unsigned32):
    """Custom type cghMonCraDecay based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonCraDecay_Type.__name__ = "Unsigned32"
_CghMonCraDecay_Object = MibScalar
cghMonCraDecay = _CghMonCraDecay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 6),
    _CghMonCraDecay_Type()
)
cghMonCraDecay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cghMonCraDecay.setStatus("current")
if mibBuilder.loadTexts:
    cghMonCraDecay.setDescription("This object is used for a keepalive with cghMonKalMethod as 'cra', to specify how heavily GSLB should weigh recent DNS Round Trip Time (RTT) probe results relative to earlier RTT metrics, with 1 indicating that recent results should not be weighed any more than previous RTT results.")
_CghMonTotalConfiguredProbes_Type = Unsigned32
_CghMonTotalConfiguredProbes_Object = MibScalar
cghMonTotalConfiguredProbes = _CghMonTotalConfiguredProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 7),
    _CghMonTotalConfiguredProbes_Type()
)
cghMonTotalConfiguredProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonTotalConfiguredProbes.setStatus("current")
if mibBuilder.loadTexts:
    cghMonTotalConfiguredProbes.setDescription("This object specifies the total number of keepalive probes configured on the GSLB device by the administrator. This value corresponds to the number of entries in the cghMonKalConfigTable.")
_CghMonDroppedKalNotifs_Type = Unsigned32
_CghMonDroppedKalNotifs_Object = MibScalar
cghMonDroppedKalNotifs = _CghMonDroppedKalNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 8),
    _CghMonDroppedKalNotifs_Type()
)
cghMonDroppedKalNotifs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonDroppedKalNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cghMonDroppedKalNotifs.setUnits("traps")
if mibBuilder.loadTexts:
    cghMonDroppedKalNotifs.setDescription("The value of this object is the total number of ciscoGslbKalEventStatus notifications dropped since the network management portion of the system was last re-initialized. These notifications are dropped when the limit configured in cghMonKalTrapRateLimit is reached.")


class _CghMonKalTrapRateLimit_Type(Unsigned32):
    """Custom type cghMonKalTrapRateLimit based on Unsigned32"""
    defaultValue = 25

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalTrapRateLimit_Type.__name__ = "Unsigned32"
_CghMonKalTrapRateLimit_Object = MibScalar
cghMonKalTrapRateLimit = _CghMonKalTrapRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 9),
    _CghMonKalTrapRateLimit_Type()
)
cghMonKalTrapRateLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalTrapRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalTrapRateLimit.setUnits("traps per minute")
if mibBuilder.loadTexts:
    cghMonKalTrapRateLimit.setDescription("This object specifies the maximum rate at which the ciscoGslbKalEventStatus notifications can be sent.")
_CghMonKalParameterTable_Object = MibTable
cghMonKalParameterTable = _CghMonKalParameterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10)
)
if mibBuilder.loadTexts:
    cghMonKalParameterTable.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterTable.setDescription("This table is used to configure the default parameters associated with each keepalive method, identified by cghMonKalParameterMethod.")
_CghMonKalParameterEntry_Object = MibTableRow
cghMonKalParameterEntry = _CghMonKalParameterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1)
)
cghMonKalParameterEntry.setIndexNames(
    (0, "CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterMethod"),
)
if mibBuilder.loadTexts:
    cghMonKalParameterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterEntry.setDescription("An entry in cghMonKalParameterTable. Each entry contains default values for a keepalive probe method, identified by cghMonKalParameterMethod. Entries can be added/modified/deleted by administrator action. If the value of cghMonKalParameterStorageType is 'permanent' then the corresponding entry cannot be deleted.")
_CghMonKalParameterMethod_Type = CiscoGslbKeepaliveMethod
_CghMonKalParameterMethod_Object = MibTableColumn
cghMonKalParameterMethod = _CghMonKalParameterMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 1),
    _CghMonKalParameterMethod_Type()
)
cghMonKalParameterMethod.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cghMonKalParameterMethod.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterMethod.setDescription("This object specifies the method used for the keepalive.")
_CghMonKalParameterRate_Type = CiscoGslbKeepaliveRate
_CghMonKalParameterRate_Object = MibTableColumn
cghMonKalParameterRate = _CghMonKalParameterRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 2),
    _CghMonKalParameterRate_Type()
)
cghMonKalParameterRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterRate.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterRate.setDescription("This object specifies the global rate setting for a keepalive method, identified by cghMonKalParameterMethod. It is not valid when cghMonKalParameterMethod is 'ns' or 'cra'.")


class _CghMonKalParameterMinimumFrequency_Type(Unsigned32):
    """Custom type cghMonKalParameterMinimumFrequency based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalParameterMinimumFrequency_Type.__name__ = "Unsigned32"
_CghMonKalParameterMinimumFrequency_Object = MibTableColumn
cghMonKalParameterMinimumFrequency = _CghMonKalParameterMinimumFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 3),
    _CghMonKalParameterMinimumFrequency_Type()
)
cghMonKalParameterMinimumFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterMinimumFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterMinimumFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    cghMonKalParameterMinimumFrequency.setDescription("This object specifies the minimum interval with which the GSLB device attempts to schedule keepalives. It is valid when cghMonKalParameterMethod is 'cra' or 'ns'. And also, it is valid when cghMonKalParameterMethod is 'tcp', 'icmp', 'httphead' or 'kalap', provided cghMonKalParameterRate is 'standard'.")


class _CghMonKalParameterResponseTimeout_Type(Unsigned32):
    """Custom type cghMonKalParameterResponseTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalParameterResponseTimeout_Type.__name__ = "Unsigned32"
_CghMonKalParameterResponseTimeout_Object = MibTableColumn
cghMonKalParameterResponseTimeout = _CghMonKalParameterResponseTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 4),
    _CghMonKalParameterResponseTimeout_Type()
)
cghMonKalParameterResponseTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterResponseTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterResponseTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cghMonKalParameterResponseTimeout.setDescription("This object specifies the length of time allowed before retransmission of data to a device that is not responding to a request. This object is valid when cghMonKalParameterMethod is 'tcp' or 'httphead', provided cghMonKalParameterRate is 'standard'.")


class _CghMonKalParameterFastRetries_Type(Unsigned32):
    """Custom type cghMonKalParameterFastRetries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalParameterFastRetries_Type.__name__ = "Unsigned32"
_CghMonKalParameterFastRetries_Object = MibTableColumn
cghMonKalParameterFastRetries = _CghMonKalParameterFastRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 5),
    _CghMonKalParameterFastRetries_Type()
)
cghMonKalParameterFastRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterFastRetries.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterFastRetries.setUnits("retries")
if mibBuilder.loadTexts:
    cghMonKalParameterFastRetries.setDescription("This object specifies the number of times that the GSLB device retransmits a packet before declaring an answer offline. This object is valid when cghMonKalParameterRate is 'fast'.")


class _CghMonKalParameterFastSuccessfulProbes_Type(Unsigned32):
    """Custom type cghMonKalParameterFastSuccessfulProbes based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalParameterFastSuccessfulProbes_Type.__name__ = "Unsigned32"
_CghMonKalParameterFastSuccessfulProbes_Object = MibTableColumn
cghMonKalParameterFastSuccessfulProbes = _CghMonKalParameterFastSuccessfulProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 6),
    _CghMonKalParameterFastSuccessfulProbes_Type()
)
cghMonKalParameterFastSuccessfulProbes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterFastSuccessfulProbes.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterFastSuccessfulProbes.setUnits("probes")
if mibBuilder.loadTexts:
    cghMonKalParameterFastSuccessfulProbes.setDescription("This object specifies the number of consecutive successful keepalive attempts (probes) that must be recognized by the GSLB device before bringing an answer back online (and reintroducing it into the GSLB network). This object is valid when cghMonKalParameterRate is 'fast'.")


class _CghMonKalParameterDestPort_Type(InetPortNumber):
    """Custom type cghMonKalParameterDestPort based on InetPortNumber"""
    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalParameterDestPort_Type.__name__ = "InetPortNumber"
_CghMonKalParameterDestPort_Object = MibTableColumn
cghMonKalParameterDestPort = _CghMonKalParameterDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 7),
    _CghMonKalParameterDestPort_Type()
)
cghMonKalParameterDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterDestPort.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalParameterDestPort.setDescription("This object specifies the port on the remote device, identified by cgdAnswerAddress, to which the keepalive is sent. This object is valid when cghMonKalParameterMethod is 'tcp' or 'httphead'.")


class _CghMonKalParameterStorageType_Type(StorageType):
    """Custom type cghMonKalParameterStorageType based on StorageType"""
    defaultValue = 3


_CghMonKalParameterStorageType_Type.__name__ = "StorageType"
_CghMonKalParameterStorageType_Object = MibTableColumn
cghMonKalParameterStorageType = _CghMonKalParameterStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 8),
    _CghMonKalParameterStorageType_Type()
)
cghMonKalParameterStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterStorageType.setDescription("This object specifies the storage type for this conceptual row. If the value of this object in the row is 'permanent', then that corresponding row cannot be deleted, it can only be modified.")
_CghMonKalParameterRowStatus_Type = RowStatus
_CghMonKalParameterRowStatus_Object = MibTableColumn
cghMonKalParameterRowStatus = _CghMonKalParameterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 3, 10, 1, 9),
    _CghMonKalParameterRowStatus_Type()
)
cghMonKalParameterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalParameterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalParameterRowStatus.setDescription("This object is used to create/delete an entry in the cghMonKalParameterTable.")
_CghMonKal_ObjectIdentity = ObjectIdentity
cghMonKal = _CghMonKal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4)
)
_CghMonKalConfigTable_Object = MibTable
cghMonKalConfigTable = _CghMonKalConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cghMonKalConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalConfigTable.setDescription("This table is used for configuring keepalives. It consists a list of configuration entries for each keepalive configured.")
_CghMonKalConfigEntry_Object = MibTableRow
cghMonKalConfigEntry = _CghMonKalConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1)
)
cghMonKalConfigEntry.setIndexNames(
    (0, "CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalId"),
)
if mibBuilder.loadTexts:
    cghMonKalConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalConfigEntry.setDescription("An entry containing configuration entities for a keepalive instance. Entries can be added/deleted/modified by administrator action. The following objects are mandatory for a row creation: cghMonKalMethod cghMonKalTargetType.")


class _CghMonKalId_Type(Unsigned32):
    """Custom type cghMonKalId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalId_Type.__name__ = "Unsigned32"
_CghMonKalId_Object = MibTableColumn
cghMonKalId = _CghMonKalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 1),
    _CghMonKalId_Type()
)
cghMonKalId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cghMonKalId.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalId.setDescription("This object uniquely identifies a keepalive.")
_CghMonKalTargetType_Type = CiscoGslbKeepaliveTargetType
_CghMonKalTargetType_Object = MibTableColumn
cghMonKalTargetType = _CghMonKalTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 2),
    _CghMonKalTargetType_Type()
)
cghMonKalTargetType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalTargetType.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalTargetType.setDescription("This object specifies the answer type to which this keepalive is associated.")
_CghMonKalMethod_Type = CiscoGslbKeepaliveMethod
_CghMonKalMethod_Object = MibTableColumn
cghMonKalMethod = _CghMonKalMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 3),
    _CghMonKalMethod_Type()
)
cghMonKalMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalMethod.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalMethod.setDescription("This object specifies the keepalive method.")
_CghMonKalAnswerId_Type = Unsigned32
_CghMonKalAnswerId_Object = MibTableColumn
cghMonKalAnswerId = _CghMonKalAnswerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 4),
    _CghMonKalAnswerId_Type()
)
cghMonKalAnswerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalAnswerId.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalAnswerId.setReference("cgdAnswerTable from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalAnswerId.setDescription("This object is used to associate an answer with this keepalive instance. Its value must be same as the value configured in cgdAnswerTable. This object is mandatory for a row creation, the only expection being when cghMonKalTargetType has a value 'shared'.")


class _CghMonKalPrimaryTargetType_Type(InetAddressType):
    """Custom type cghMonKalPrimaryTargetType based on InetAddressType"""
    defaultValue = 1


_CghMonKalPrimaryTargetType_Type.__name__ = "InetAddressType"
_CghMonKalPrimaryTargetType_Object = MibTableColumn
cghMonKalPrimaryTargetType = _CghMonKalPrimaryTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 5),
    _CghMonKalPrimaryTargetType_Type()
)
cghMonKalPrimaryTargetType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalPrimaryTargetType.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalPrimaryTargetType.setDescription("This object specifies the primary target device IP address type used by this keepalive.")


class _CghMonKalPrimaryTarget_Type(InetAddress):
    """Custom type cghMonKalPrimaryTarget based on InetAddress"""
    defaultValue = OctetString("")


_CghMonKalPrimaryTarget_Type.__name__ = "InetAddress"
_CghMonKalPrimaryTarget_Object = MibTableColumn
cghMonKalPrimaryTarget = _CghMonKalPrimaryTarget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 6),
    _CghMonKalPrimaryTarget_Type()
)
cghMonKalPrimaryTarget.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalPrimaryTarget.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalPrimaryTarget.setDescription("This object specifies the primary target device IP address used by this keepalive. The type of IP address is identified by cghMonKalPrimaryTargetType. This object is mandatory provided cghMonKalTargetType is 'shared'.")


class _CghMonKalEnable_Type(TruthValue):
    """Custom type cghMonKalEnable based on TruthValue"""
    defaultValue = 2


_CghMonKalEnable_Type.__name__ = "TruthValue"
_CghMonKalEnable_Object = MibTableColumn
cghMonKalEnable = _CghMonKalEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 7),
    _CghMonKalEnable_Type()
)
cghMonKalEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalEnable.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalEnable.setDescription("This object is used to activate/deactivate a keepalive by setting the state to either 'true'/'false' respectively.")


class _CghMonKalDelay_Type(Unsigned32):
    """Custom type cghMonKalDelay based on Unsigned32"""
    defaultValue = 0


_CghMonKalDelay_Type.__name__ = "Unsigned32"
_CghMonKalDelay_Object = MibTableColumn
cghMonKalDelay = _CghMonKalDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 8),
    _CghMonKalDelay_Type()
)
cghMonKalDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalDelay.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cghMonKalDelay.setDescription("This object specifies one-way delay time in milliseconds. This value is used by the GSLB device to calculate a static round-trip time (RTT), with the one-way delay constituting one-half of the round-trip time. This object is valid when cghMonKalMethod is 'cra' provided cghMonKalEnable is 'false'.")


class _CghMonKalKalapType_Type(CiscoGslbKalapType):
    """Custom type cghMonKalKalapType based on CiscoGslbKalapType"""
    defaultValue = 2


_CghMonKalKalapType_Type.__name__ = "CiscoGslbKalapType"
_CghMonKalKalapType_Object = MibTableColumn
cghMonKalKalapType = _CghMonKalKalapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 9),
    _CghMonKalKalapType_Type()
)
cghMonKalKalapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalKalapType.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalKalapType.setDescription("This object specifies the type of kalap for a keepalive. This object is valid when cghMonKalTargetType is 'kalap'.")


class _CghMonKalTagName_Type(SnmpAdminString):
    """Custom type cghMonKalTagName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CghMonKalTagName_Type.__name__ = "SnmpAdminString"
_CghMonKalTagName_Object = MibTableColumn
cghMonKalTagName = _CghMonKalTagName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 10),
    _CghMonKalTagName_Type()
)
cghMonKalTagName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalTagName.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalTagName.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalTagName.setDescription("This object specifies the tag for identifying a specific target, identified by cgdAnswerAddress object, on content switching device. This object is valid when cghMonKalMethod is 'kalap' provided cghMonKalKalapType is 'kalapByTag'.")


class _CghMonKalDestPort_Type(InetPortNumber):
    """Custom type cghMonKalDestPort based on InetPortNumber"""
    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CghMonKalDestPort_Type.__name__ = "InetPortNumber"
_CghMonKalDestPort_Object = MibTableColumn
cghMonKalDestPort = _CghMonKalDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 11),
    _CghMonKalDestPort_Type()
)
cghMonKalDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalDestPort.setDescription("This object specifies the port on the remote device that is to receive the TCP/HTTPHEAD keepalive probe from the GSLB device. The default value for this object is got from cghMonKalParameterDestPort in the default properties table (cghMonKalParameterTable).")


class _CghMonKalCappSecure_Type(TruthValue):
    """Custom type cghMonKalCappSecure based on TruthValue"""
    defaultValue = 2


_CghMonKalCappSecure_Type.__name__ = "TruthValue"
_CghMonKalCappSecure_Object = MibTableColumn
cghMonKalCappSecure = _CghMonKalCappSecure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 12),
    _CghMonKalCappSecure_Type()
)
cghMonKalCappSecure.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalCappSecure.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalCappSecure.setDescription("This object specifies whether or not the keepalive uses CAPP encryption. This object is valid when cghMonKalMethod is 'kalap'.")
_CghMonKalCappHash_Type = SnmpAdminString
_CghMonKalCappHash_Object = MibTableColumn
cghMonKalCappHash = _CghMonKalCappHash_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 13),
    _CghMonKalCappHash_Type()
)
cghMonKalCappHash.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalCappHash.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalCappHash.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalCappHash.setDescription("This object specifies the alphanumeric value used to encrypt interbox communications, which uses CAPP. The same value needs to be the configured on the remote GSLB device, identified by cgdAnswerAddress . This object is valid when cghMonKalMethod is 'kalap' provided cghMonKalCappSecure is 'true'. The default for this object is the value of cghMonCappHash.")
_CghMonKalQueryDomainName_Type = SnmpAdminString
_CghMonKalQueryDomainName_Object = MibTableColumn
cghMonKalQueryDomainName = _CghMonKalQueryDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 14),
    _CghMonKalQueryDomainName_Type()
)
cghMonKalQueryDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalQueryDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalQueryDomainName.setDescription("This object specifies the name of the domain name server to which an ns keepalive is sent. The default for this object is the value of cghMonNsQueryDomainName.")
_CghMonKalPath_Type = SnmpAdminString
_CghMonKalPath_Object = MibTableColumn
cghMonKalPath = _CghMonKalPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 15),
    _CghMonKalPath_Type()
)
cghMonKalPath.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalPath.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalPath.setDescription("This object specifies the server website queried in HTTPHEAD keepalive. The default for this object is the value of cghMonHttpHeadPath.")


class _CghMonKalHostTag_Type(SnmpAdminString):
    """Custom type cghMonKalHostTag based on SnmpAdminString"""
    defaultValue = OctetString("")


_CghMonKalHostTag_Type.__name__ = "SnmpAdminString"
_CghMonKalHostTag_Object = MibTableColumn
cghMonKalHostTag = _CghMonKalHostTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 16),
    _CghMonKalHostTag_Type()
)
cghMonKalHostTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalHostTag.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalHostTag.setDescription("This object specifies an optional domain name that is sent to the VIP as part of the HTTPHEAD query. This tag allows an SLB to resolve the keepalive request to a particular website even when multiple sites are represented by the same VIP. This is object is valid when cghMonKalMethod is 'httphead'.")


class _CghMonKalSecondaryTargetType_Type(InetAddressType):
    """Custom type cghMonKalSecondaryTargetType based on InetAddressType"""
    defaultValue = 1


_CghMonKalSecondaryTargetType_Type.__name__ = "InetAddressType"
_CghMonKalSecondaryTargetType_Object = MibTableColumn
cghMonKalSecondaryTargetType = _CghMonKalSecondaryTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 17),
    _CghMonKalSecondaryTargetType_Type()
)
cghMonKalSecondaryTargetType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalSecondaryTargetType.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalSecondaryTargetType.setDescription("This object specifies the secondary target device IP address type used by this keepalive. This object is valid when cghMonKalMethod is 'kalap'.")


class _CghMonKalSecondaryTarget_Type(InetAddress):
    """Custom type cghMonKalSecondaryTarget based on InetAddress"""
    defaultValue = OctetString("")


_CghMonKalSecondaryTarget_Type.__name__ = "InetAddress"
_CghMonKalSecondaryTarget_Object = MibTableColumn
cghMonKalSecondaryTarget = _CghMonKalSecondaryTarget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 18),
    _CghMonKalSecondaryTarget_Type()
)
cghMonKalSecondaryTarget.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalSecondaryTarget.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalSecondaryTarget.setDescription("This object specifies the secondary target device IP address used by this keepalive. The type of IP address is identified by cghMonKalSecondaryTargetType object. Secondary target is used when the primary target is not available. This object is valid when cghMonKalMethod is 'kalap'.")
_CghMonKalFastRetries_Type = Unsigned32
_CghMonKalFastRetries_Object = MibTableColumn
cghMonKalFastRetries = _CghMonKalFastRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 19),
    _CghMonKalFastRetries_Type()
)
cghMonKalFastRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalFastRetries.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalFastRetries.setUnits("retries")
if mibBuilder.loadTexts:
    cghMonKalFastRetries.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalFastRetries.setDescription("This object specifies the number of times the GSLB device retransmits a keepalive probe before declaring the target, identified by cgdAnswerAddress, offline. The value of this object is by default got from the default properties table (cghMonKalParameterTable), from the row identified by cghMonKalMethod.")
_CghMonKalFastSuccessfulProbes_Type = Unsigned32
_CghMonKalFastSuccessfulProbes_Object = MibTableColumn
cghMonKalFastSuccessfulProbes = _CghMonKalFastSuccessfulProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 20),
    _CghMonKalFastSuccessfulProbes_Type()
)
cghMonKalFastSuccessfulProbes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalFastSuccessfulProbes.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalFastSuccessfulProbes.setUnits("probes")
if mibBuilder.loadTexts:
    cghMonKalFastSuccessfulProbes.setDescription("This object specifies the number of consecutive successful keepalive attempts that must be recognized by the GSLB device before bringing an answer back online. The value of this object is by default got from the default properties table (cghMonKalParameterTable), from the row identified by cghMonKalMethod.")


class _CghMonKalStorageType_Type(StorageType):
    """Custom type cghMonKalStorageType based on StorageType"""
    defaultValue = 3


_CghMonKalStorageType_Type.__name__ = "StorageType"
_CghMonKalStorageType_Object = MibTableColumn
cghMonKalStorageType = _CghMonKalStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 21),
    _CghMonKalStorageType_Type()
)
cghMonKalStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CghMonKalRowStatus_Type = RowStatus
_CghMonKalRowStatus_Object = MibTableColumn
cghMonKalRowStatus = _CghMonKalRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 1, 1, 22),
    _CghMonKalRowStatus_Type()
)
cghMonKalRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalRowStatus.setDescription("This object is used to create/delete an entry in the cghMonKalConfigTable.")
_CghMonKalSharedAnswerTable_Object = MibTable
cghMonKalSharedAnswerTable = _CghMonKalSharedAnswerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cghMonKalSharedAnswerTable.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalSharedAnswerTable.setDescription("This table is used for associating a shared keepalive with an answer.")
_CghMonKalSharedAnswerEntry_Object = MibTableRow
cghMonKalSharedAnswerEntry = _CghMonKalSharedAnswerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 2, 1)
)
cghMonKalSharedAnswerEntry.setIndexNames(
    (0, "CISCO-GSLB-DNS-MIB", "cgdAnswerId"),
    (0, "CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalId"),
)
if mibBuilder.loadTexts:
    cghMonKalSharedAnswerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalSharedAnswerEntry.setDescription("An entry containing the per shared keepalive to answer association. Entries can be added/deleted by administrator action. Entries are added when a shared keepalive is required to be associated with an answer.")


class _CghMonKalShAnsStoragetype_Type(StorageType):
    """Custom type cghMonKalShAnsStoragetype based on StorageType"""
    defaultValue = 3


_CghMonKalShAnsStoragetype_Type.__name__ = "StorageType"
_CghMonKalShAnsStoragetype_Object = MibTableColumn
cghMonKalShAnsStoragetype = _CghMonKalShAnsStoragetype_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 2, 1, 1),
    _CghMonKalShAnsStoragetype_Type()
)
cghMonKalShAnsStoragetype.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalShAnsStoragetype.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalShAnsStoragetype.setDescription("This object specifies the storage type for this conceptual row.")
_CghMonKalShAnsRowStatus_Type = RowStatus
_CghMonKalShAnsRowStatus_Object = MibTableColumn
cghMonKalShAnsRowStatus = _CghMonKalShAnsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 2, 1, 2),
    _CghMonKalShAnsRowStatus_Type()
)
cghMonKalShAnsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cghMonKalShAnsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalShAnsRowStatus.setDescription("This object is used to create/delete an entry in the cghMonKalSharedAnswerTable.")
_CghMonKalStatsTable_Object = MibTable
cghMonKalStatsTable = _CghMonKalStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cghMonKalStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalStatsTable.setDescription("This table provides the statistics of each keepalive configured on the device.")
_CghMonKalStatsEntry_Object = MibTableRow
cghMonKalStatsEntry = _CghMonKalStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    cghMonKalStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalStatsEntry.setDescription("An entry containing statistics for a keepalive instance. Entries are added/deleted when the corresponding entries in the cghMonKalConfigTable are added/deleted.")
_CghMonKalStatus_Type = CiscoGslbKeepaliveStatus
_CghMonKalStatus_Object = MibTableColumn
cghMonKalStatus = _CghMonKalStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 1),
    _CghMonKalStatus_Type()
)
cghMonKalStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalStatus.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalStatus.setDescription("This object provides the status of the keepalive.")
_CghMonKalSentProbes_Type = Counter32
_CghMonKalSentProbes_Object = MibTableColumn
cghMonKalSentProbes = _CghMonKalSentProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 2),
    _CghMonKalSentProbes_Type()
)
cghMonKalSentProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalSentProbes.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalSentProbes.setUnits("probes")
if mibBuilder.loadTexts:
    cghMonKalSentProbes.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalSentProbes.setDescription("This object specifies the total number of keepalive probes sent to the remote device, identified by cgdAnswerAddress. This value of this object is sum of cghMonKalPositiveProbes & cghMonKalNegativeProbes")
_CghMonKalReceivedProbes_Type = Counter32
_CghMonKalReceivedProbes_Object = MibTableColumn
cghMonKalReceivedProbes = _CghMonKalReceivedProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 3),
    _CghMonKalReceivedProbes_Type()
)
cghMonKalReceivedProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalReceivedProbes.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalReceivedProbes.setUnits("probes")
if mibBuilder.loadTexts:
    cghMonKalReceivedProbes.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalReceivedProbes.setDescription("This object specifies the total number of keepalive probes received from the remote device, identified by cgdAnswerAddress object.")
_CghMonKalPositiveProbes_Type = Counter32
_CghMonKalPositiveProbes_Object = MibTableColumn
cghMonKalPositiveProbes = _CghMonKalPositiveProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 4),
    _CghMonKalPositiveProbes_Type()
)
cghMonKalPositiveProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalPositiveProbes.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalPositiveProbes.setUnits("probes")
if mibBuilder.loadTexts:
    cghMonKalPositiveProbes.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalPositiveProbes.setDescription("This object specifies the total number of keepalive probes sent to the remote device, identified by cgdAnswerAddress object, that resulted in a positive response.")
_CghMonKalNegativeProbes_Type = Counter32
_CghMonKalNegativeProbes_Object = MibTableColumn
cghMonKalNegativeProbes = _CghMonKalNegativeProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 5),
    _CghMonKalNegativeProbes_Type()
)
cghMonKalNegativeProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalNegativeProbes.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalNegativeProbes.setUnits("probes")
if mibBuilder.loadTexts:
    cghMonKalNegativeProbes.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalNegativeProbes.setDescription("This object specifies the total number of keepalive probes sent to the remote device, identified by cgdAnswerAddress object, that resulted in a negative response.")
_CghMonKalStatusTransitions_Type = Counter32
_CghMonKalStatusTransitions_Object = MibTableColumn
cghMonKalStatusTransitions = _CghMonKalStatusTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 6),
    _CghMonKalStatusTransitions_Type()
)
cghMonKalStatusTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalStatusTransitions.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalStatusTransitions.setDescription("This object specifies the total number of status transitions of cghMonKalStatus, from 'offline' to 'online' and vice versa.")
_CghMonKalDynamicLoad_Type = Unsigned32
_CghMonKalDynamicLoad_Object = MibTableColumn
cghMonKalDynamicLoad = _CghMonKalDynamicLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 7),
    _CghMonKalDynamicLoad_Type()
)
cghMonKalDynamicLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalDynamicLoad.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalDynamicLoad.setReference("cgdAnswerAddress from CISCO-GSLB-DNS-MIB.")
if mibBuilder.loadTexts:
    cghMonKalDynamicLoad.setDescription("This object speifies the dynamic load value on the remote device, identified by cgdAnswerAddress object, associated with this keepalive.")
_CghMonKalVIPFailovers_Type = Counter32
_CghMonKalVIPFailovers_Object = MibTableColumn
cghMonKalVIPFailovers = _CghMonKalVIPFailovers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 1, 4, 3, 1, 8),
    _CghMonKalVIPFailovers_Type()
)
cghMonKalVIPFailovers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cghMonKalVIPFailovers.setStatus("current")
if mibBuilder.loadTexts:
    cghMonKalVIPFailovers.setDescription("This object specifies the number of times the VIP switched from primary to secondary target and vice versa. The primary and secondary targets are identified by cghMonKalSecondaryTarget and cghMonKalPrimaryTarget objects respectively.")
_CiscoGslbHealthMonMIBConform_ObjectIdentity = ObjectIdentity
ciscoGslbHealthMonMIBConform = _CiscoGslbHealthMonMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2)
)
_CiscoGslbHealthMonMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGslbHealthMonMIBCompliances = _CiscoGslbHealthMonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 1)
)
_CiscoGslbHealthMonMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGslbHealthMonMIBGroups = _CiscoGslbHealthMonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2)
)
cghMonKalConfigEntry.registerAugmentions(
    ("CISCO-GSLB-HEALTH-MON-MIB",
     "cghMonKalStatsEntry")
)
cghMonKalStatsEntry.setIndexNames(*cghMonKalConfigEntry.getIndexNames())

# Managed Objects groups

ciscoGslbGeneralConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 1)
)
ciscoGslbGeneralConfigGroup.setObjects(
      *(("CISCO-GSLB-HEALTH-MON-MIB", "cghMonNsQueryDomainName"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonCappHash"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonHttpHeadPath"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonHttpHeadConnTermMethod"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonCraDecay"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonTcpConnTermMethod"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonTotalConfiguredProbes"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonDroppedKalNotifs"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalTrapRateLimit"))
)
if mibBuilder.loadTexts:
    ciscoGslbGeneralConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbGeneralConfigGroup.setDescription("A collection of objects providing general GSLB keepalive configuration.")

ciscoGslbKalParameterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 2)
)
ciscoGslbKalParameterGroup.setObjects(
      *(("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterRate"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterMinimumFrequency"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterResponseTimeout"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterFastRetries"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterFastSuccessfulProbes"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterDestPort"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterStorageType"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalParameterRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbKalParameterGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbKalParameterGroup.setDescription("A collection of objects providing general GSLB keepalive parameter configuration.")

ciscoGslbKalConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 3)
)
ciscoGslbKalConfigGroup.setObjects(
      *(("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalTargetType"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalMethod"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalAnswerId"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPrimaryTargetType"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPrimaryTarget"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalEnable"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalDelay"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalKalapType"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalTagName"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalDestPort"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalCappSecure"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalCappHash"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalQueryDomainName"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPath"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalHostTag"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalSecondaryTargetType"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalSecondaryTarget"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalFastRetries"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalFastSuccessfulProbes"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalStorageType"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalRowStatus"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalShAnsStoragetype"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalShAnsRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbKalConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbKalConfigGroup.setDescription("A collection of objects providing per keepalive configuration.")

ciscoGslbKalStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 4)
)
ciscoGslbKalStatsGroup.setObjects(
      *(("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalStatus"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalSentProbes"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalReceivedProbes"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPositiveProbes"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalNegativeProbes"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalStatusTransitions"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalDynamicLoad"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalVIPFailovers"))
)
if mibBuilder.loadTexts:
    ciscoGslbKalStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbKalStatsGroup.setDescription("A collection of objects providing per keepalive status and statistics.")

ciscoGslbKalNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 5)
)
ciscoGslbKalNotifControlGroup.setObjects(
    ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalNotifEnable")
)
if mibBuilder.loadTexts:
    ciscoGslbKalNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbKalNotifControlGroup.setDescription("This group of objects controls the sending of notifications defined in this MIB module.")

ciscoGslbKalNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 6)
)
ciscoGslbKalNotifObjectsGroup.setObjects(
    ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPrevStatus")
)
if mibBuilder.loadTexts:
    ciscoGslbKalNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbKalNotifObjectsGroup.setDescription("This group of objects is used to convey information for notifications defined in this MIB module.")

ciscoGslbGeneralConfigRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 8)
)
ciscoGslbGeneralConfigRateLimitGroup.setObjects(
      *(("CISCO-GSLB-HEALTH-MON-MIB", "cghMonDroppedKalNotifs"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalTrapRateLimit"))
)
if mibBuilder.loadTexts:
    ciscoGslbGeneralConfigRateLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbGeneralConfigRateLimitGroup.setDescription("A collection of objects providing information on notifications dropped and rate limit for notifications.")


# Notification objects

ciscoGslbKalEventStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 0, 1)
)
ciscoGslbKalEventStatus.setObjects(
      *(("SNMPv2-MIB", "sysName"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPrimaryTargetType"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPrimaryTarget"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalMethod"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalPrevStatus"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonKalStatus"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "cghMonDroppedKalNotifs"))
)
if mibBuilder.loadTexts:
    ciscoGslbKalEventStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbKalEventStatus.setDescription("This notification is sent when ever the value of cghMonKalStatus changes.")


# Notifications groups

ciscoGslbKalNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 2, 7)
)
ciscoGslbKalNotificationGroup.setObjects(
    ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbKalEventStatus")
)
if mibBuilder.loadTexts:
    ciscoGslbKalNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbKalNotificationGroup.setDescription("A collection of objects providing GSLB events.")


# Agent capabilities


# Module compliance

ciscoGslbHealthMonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 600, 2, 1, 1)
)
ciscoGslbHealthMonMIBCompliance.setObjects(
      *(("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbGeneralConfigGroup"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbKalParameterGroup"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbKalConfigGroup"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbKalStatsGroup"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbKalNotifControlGroup"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbKalNotifObjectsGroup"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbKalNotificationGroup"),
        ("CISCO-GSLB-HEALTH-MON-MIB", "ciscoGslbGeneralConfigRateLimitGroup"))
)
if mibBuilder.loadTexts:
    ciscoGslbHealthMonMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGslbHealthMonMIBCompliance.setDescription("Compliance statement for entities which implement the Cisco GSLB HEALTH MON MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GSLB-HEALTH-MON-MIB",
    **{"ciscoGslbHealthMonMIB": ciscoGslbHealthMonMIB,
       "ciscoGslbHealthMonMIBNotifs": ciscoGslbHealthMonMIBNotifs,
       "ciscoGslbKalEventStatus": ciscoGslbKalEventStatus,
       "ciscoGslbHealthMonMIBObjects": ciscoGslbHealthMonMIBObjects,
       "cghMonNotifControl": cghMonNotifControl,
       "cghMonKalNotifEnable": cghMonKalNotifEnable,
       "cghMonNotifObjects": cghMonNotifObjects,
       "cghMonKalPrevStatus": cghMonKalPrevStatus,
       "cghMonKalGeneralConfig": cghMonKalGeneralConfig,
       "cghMonNsQueryDomainName": cghMonNsQueryDomainName,
       "cghMonCappHash": cghMonCappHash,
       "cghMonHttpHeadPath": cghMonHttpHeadPath,
       "cghMonHttpHeadConnTermMethod": cghMonHttpHeadConnTermMethod,
       "cghMonTcpConnTermMethod": cghMonTcpConnTermMethod,
       "cghMonCraDecay": cghMonCraDecay,
       "cghMonTotalConfiguredProbes": cghMonTotalConfiguredProbes,
       "cghMonDroppedKalNotifs": cghMonDroppedKalNotifs,
       "cghMonKalTrapRateLimit": cghMonKalTrapRateLimit,
       "cghMonKalParameterTable": cghMonKalParameterTable,
       "cghMonKalParameterEntry": cghMonKalParameterEntry,
       "cghMonKalParameterMethod": cghMonKalParameterMethod,
       "cghMonKalParameterRate": cghMonKalParameterRate,
       "cghMonKalParameterMinimumFrequency": cghMonKalParameterMinimumFrequency,
       "cghMonKalParameterResponseTimeout": cghMonKalParameterResponseTimeout,
       "cghMonKalParameterFastRetries": cghMonKalParameterFastRetries,
       "cghMonKalParameterFastSuccessfulProbes": cghMonKalParameterFastSuccessfulProbes,
       "cghMonKalParameterDestPort": cghMonKalParameterDestPort,
       "cghMonKalParameterStorageType": cghMonKalParameterStorageType,
       "cghMonKalParameterRowStatus": cghMonKalParameterRowStatus,
       "cghMonKal": cghMonKal,
       "cghMonKalConfigTable": cghMonKalConfigTable,
       "cghMonKalConfigEntry": cghMonKalConfigEntry,
       "cghMonKalId": cghMonKalId,
       "cghMonKalTargetType": cghMonKalTargetType,
       "cghMonKalMethod": cghMonKalMethod,
       "cghMonKalAnswerId": cghMonKalAnswerId,
       "cghMonKalPrimaryTargetType": cghMonKalPrimaryTargetType,
       "cghMonKalPrimaryTarget": cghMonKalPrimaryTarget,
       "cghMonKalEnable": cghMonKalEnable,
       "cghMonKalDelay": cghMonKalDelay,
       "cghMonKalKalapType": cghMonKalKalapType,
       "cghMonKalTagName": cghMonKalTagName,
       "cghMonKalDestPort": cghMonKalDestPort,
       "cghMonKalCappSecure": cghMonKalCappSecure,
       "cghMonKalCappHash": cghMonKalCappHash,
       "cghMonKalQueryDomainName": cghMonKalQueryDomainName,
       "cghMonKalPath": cghMonKalPath,
       "cghMonKalHostTag": cghMonKalHostTag,
       "cghMonKalSecondaryTargetType": cghMonKalSecondaryTargetType,
       "cghMonKalSecondaryTarget": cghMonKalSecondaryTarget,
       "cghMonKalFastRetries": cghMonKalFastRetries,
       "cghMonKalFastSuccessfulProbes": cghMonKalFastSuccessfulProbes,
       "cghMonKalStorageType": cghMonKalStorageType,
       "cghMonKalRowStatus": cghMonKalRowStatus,
       "cghMonKalSharedAnswerTable": cghMonKalSharedAnswerTable,
       "cghMonKalSharedAnswerEntry": cghMonKalSharedAnswerEntry,
       "cghMonKalShAnsStoragetype": cghMonKalShAnsStoragetype,
       "cghMonKalShAnsRowStatus": cghMonKalShAnsRowStatus,
       "cghMonKalStatsTable": cghMonKalStatsTable,
       "cghMonKalStatsEntry": cghMonKalStatsEntry,
       "cghMonKalStatus": cghMonKalStatus,
       "cghMonKalSentProbes": cghMonKalSentProbes,
       "cghMonKalReceivedProbes": cghMonKalReceivedProbes,
       "cghMonKalPositiveProbes": cghMonKalPositiveProbes,
       "cghMonKalNegativeProbes": cghMonKalNegativeProbes,
       "cghMonKalStatusTransitions": cghMonKalStatusTransitions,
       "cghMonKalDynamicLoad": cghMonKalDynamicLoad,
       "cghMonKalVIPFailovers": cghMonKalVIPFailovers,
       "ciscoGslbHealthMonMIBConform": ciscoGslbHealthMonMIBConform,
       "ciscoGslbHealthMonMIBCompliances": ciscoGslbHealthMonMIBCompliances,
       "ciscoGslbHealthMonMIBCompliance": ciscoGslbHealthMonMIBCompliance,
       "ciscoGslbHealthMonMIBGroups": ciscoGslbHealthMonMIBGroups,
       "ciscoGslbGeneralConfigGroup": ciscoGslbGeneralConfigGroup,
       "ciscoGslbKalParameterGroup": ciscoGslbKalParameterGroup,
       "ciscoGslbKalConfigGroup": ciscoGslbKalConfigGroup,
       "ciscoGslbKalStatsGroup": ciscoGslbKalStatsGroup,
       "ciscoGslbKalNotifControlGroup": ciscoGslbKalNotifControlGroup,
       "ciscoGslbKalNotifObjectsGroup": ciscoGslbKalNotifObjectsGroup,
       "ciscoGslbKalNotificationGroup": ciscoGslbKalNotificationGroup,
       "ciscoGslbGeneralConfigRateLimitGroup": ciscoGslbGeneralConfigRateLimitGroup}
)
