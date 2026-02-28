# SNMP MIB module (CISCO-GSLB-SYSTEM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GSLB-SYSTEM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:23 2026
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

(CiscoGslbNodeServices,
 CiscoGslbPeerStatus) = mibBuilder.importSymbols(
    "CISCO-GSLB-TC-MIB",
    "CiscoGslbNodeServices",
    "CiscoGslbPeerStatus")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressDNS,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressDNS",
    "InetAddressType")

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

ciscoGslbSystemMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589)
)
if mibBuilder.loadTexts:
    ciscoGslbSystemMIB.setRevisions(
        ("2011-06-06 00:00",
         "2006-12-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemMIB.setLastUpdated("201106060000Z")
if mibBuilder.loadTexts:
    ciscoGslbSystemMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGslbSystemMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoGslbSystemMIB.setDescription("This MIB module defines objects for network and system information of Global Server Load Balancer(GSLB) as a network device. A GSLB device is used to allocate the least-loaded and proximate resource to the requester. The MIB objects define information about GLSB status, GSLB's peers (other GSLB devices available on its network with which it interacts) information & status, GSLB's proximity information related statistics, etc. Further it defines related notifications. Acronyms and their description: DNS : Domain Name Service (RFC1035). D-proxy : Local DNS name server of the client. Proximity : Refers to the distance or delay, in terms of network topology and not geographic distance, between the requesting client's D-proxy and the resources corresponding to that request. Proximity : To respond to DNS requests with the most probing proximate answers, the GSLB device communicates with a probing device located in each proximity zone to gather round-trip time (RTT) metric information measured between the requesting client's D-proxy and the zone. The GSLB device then directs client requests to an available resource with the lowest RTT value. Probed : This is the device to which the GSLB device device sends a proximity probe. This is done to learn the proximity of the device. DRP : Director Response Protocol (DRP) is a simple User Datagram Protocol (UDP) based application developed by Cisco Systems, Inc. DRP enables Cisco Distributed-Director product to perform global load distribution and content routing in a sophisticated manner that accounts for server availability, relative client-to-server topological proximities, and client-to-server link latency to determine the best server. Using routing table intelligence in the network infrastructure, Distributed-Director transparently redirects end-user service requests to the closest server, as determined by client-to-server topological proximity or client-to-server link latency, resulting in increased access performance seen by the end user. Region : Higher-level geographical groupings that may contain one or more locations. Each location should be assigned to a region. Location : Grouping for devices with common geographical attributes. A location is assigned to a region. A location is also assigned to a zone, which is used for proximity probing. Zone : A network can be logically partioned into zones based on the arrangement of devices and network partion characteristics. A zone can be geographically related to data centers in a continent, a country, or a major city. All devices, such as web servers in a data center, that are located in the same zone have the same proximity value when communicating with other areas of the Internet. Within each zone, there is an active probing device that is configured to accept probing instructions from any GSLB device. Probing here refers to the process of measuring RTT from one probing device to a requesting D-proxy.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGslbSystemMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoGslbSystemMIBNotifs = _CiscoGslbSystemMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 0)
)
_CiscoGslbSystemMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGslbSystemMIBObjects = _CiscoGslbSystemMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1)
)
_CgsNotifControl_ObjectIdentity = ObjectIdentity
cgsNotifControl = _CgsNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 1)
)


class _CgsPeerEventNotifEnable_Type(TruthValue):
    """Custom type cgsPeerEventNotifEnable based on TruthValue"""
    defaultValue = 2


_CgsPeerEventNotifEnable_Type.__name__ = "TruthValue"
_CgsPeerEventNotifEnable_Object = MibScalar
cgsPeerEventNotifEnable = _CgsPeerEventNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 1, 1),
    _CgsPeerEventNotifEnable_Type()
)
cgsPeerEventNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsPeerEventNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerEventNotifEnable.setDescription("This object defines the administrative state of sending notifications to signal a GSLB peer status change.")
_CgsNotifObjects_ObjectIdentity = ObjectIdentity
cgsNotifObjects = _CgsNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 2)
)
_CgsPeerPrevStatus_Type = CiscoGslbPeerStatus
_CgsPeerPrevStatus_Object = MibScalar
cgsPeerPrevStatus = _CgsPeerPrevStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 2, 1),
    _CgsPeerPrevStatus_Type()
)
cgsPeerPrevStatus.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgsPeerPrevStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerPrevStatus.setDescription("This object is used for sending the value of cgsPeerStatus before transitioning to new state.")
_CgsGeneral_ObjectIdentity = ObjectIdentity
cgsGeneral = _CgsGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 3)
)
_CgsNodeService_Type = CiscoGslbNodeServices
_CgsNodeService_Object = MibScalar
cgsNodeService = _CgsNodeService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 3, 1),
    _CgsNodeService_Type()
)
cgsNodeService.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsNodeService.setStatus("current")
if mibBuilder.loadTexts:
    cgsNodeService.setDescription("This object specifies the type of role of the GSLB device amongst its peers.")
_CgsNodeCommIfName_Type = SnmpAdminString
_CgsNodeCommIfName_Object = MibScalar
cgsNodeCommIfName = _CgsNodeCommIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 3, 2),
    _CgsNodeCommIfName_Type()
)
cgsNodeCommIfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsNodeCommIfName.setStatus("current")
if mibBuilder.loadTexts:
    cgsNodeCommIfName.setDescription("This object specifies the textual name of the interface used by the GSLB device to communicate with peer GSLB devices. The value of this object must be same as the ifName reported by IF-MIB for the interface instance.")
_CgsNodeCommIfIndex_Type = InterfaceIndexOrZero
_CgsNodeCommIfIndex_Object = MibScalar
cgsNodeCommIfIndex = _CgsNodeCommIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 3, 3),
    _CgsNodeCommIfIndex_Type()
)
cgsNodeCommIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsNodeCommIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgsNodeCommIfIndex.setDescription("This object is used as an identifier for the interface used by the GSLB device to communicate with peer GSLB devices. The value of this object must be same as the ifIndex reported by IF-MIB for the interface identified by cgsNodeCommIfName.")
_CgsNodeStatus_Type = CiscoGslbPeerStatus
_CgsNodeStatus_Object = MibScalar
cgsNodeStatus = _CgsNodeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 3, 4),
    _CgsNodeStatus_Type()
)
cgsNodeStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsNodeStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsNodeStatus.setDescription("This object specifies the status of the GSLB device as known on the GSLB network of peers.")


class _CgsNodeLocation_Type(SnmpAdminString):
    """Custom type cgsNodeLocation based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgsNodeLocation_Type.__name__ = "SnmpAdminString"
_CgsNodeLocation_Object = MibScalar
cgsNodeLocation = _CgsNodeLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 3, 5),
    _CgsNodeLocation_Type()
)
cgsNodeLocation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsNodeLocation.setStatus("current")
if mibBuilder.loadTexts:
    cgsNodeLocation.setDescription("This object specifies the administratively assigned location for the GSLB device.")


class _CgsNodeRegion_Type(SnmpAdminString):
    """Custom type cgsNodeRegion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgsNodeRegion_Type.__name__ = "SnmpAdminString"
_CgsNodeRegion_Object = MibScalar
cgsNodeRegion = _CgsNodeRegion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 3, 6),
    _CgsNodeRegion_Type()
)
cgsNodeRegion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsNodeRegion.setStatus("current")
if mibBuilder.loadTexts:
    cgsNodeRegion.setDescription("This object specifies the administratively assigned region for the GSLB device. This value corresponds to an instance of cgsLocationRegion from cgsLocationTable.")
_CgsPeer_ObjectIdentity = ObjectIdentity
cgsPeer = _CgsPeer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4)
)
_CgsPeerTable_Object = MibTable
cgsPeerTable = _CgsPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cgsPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerTable.setDescription("This table lists the information on peers in the GSLB network of devices.")
_CgsPeerEntry_Object = MibTableRow
cgsPeerEntry = _CgsPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1)
)
cgsPeerEntry.setIndexNames(
    (0, "CISCO-GSLB-SYSTEM-MIB", "cgsPeerAddressType"),
    (0, "CISCO-GSLB-SYSTEM-MIB", "cgsPeerAddress"),
)
if mibBuilder.loadTexts:
    cgsPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerEntry.setDescription("An entry in cgsPeerEntryTable. Each entry contains information on the GSLB peers. Entries are added/deleted when a GSLB peer device is added/deleted in GSLB network of peers.")
_CgsPeerAddressType_Type = InetAddressType
_CgsPeerAddressType_Object = MibTableColumn
cgsPeerAddressType = _CgsPeerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1, 1),
    _CgsPeerAddressType_Type()
)
cgsPeerAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsPeerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerAddressType.setDescription("This object specifies the IP address type of the GSLB peer.")


class _CgsPeerAddress_Type(InetAddress):
    """Custom type cgsPeerAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CgsPeerAddress_Type.__name__ = "InetAddress"
_CgsPeerAddress_Object = MibTableColumn
cgsPeerAddress = _CgsPeerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1, 2),
    _CgsPeerAddress_Type()
)
cgsPeerAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsPeerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerAddress.setDescription("This object specifies the GSLB peer IP address. The type of IP address is identified by cgsPeerAddressType.")


class _CgsPeerLocation_Type(SnmpAdminString):
    """Custom type cgsPeerLocation based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgsPeerLocation_Type.__name__ = "SnmpAdminString"
_CgsPeerLocation_Object = MibTableColumn
cgsPeerLocation = _CgsPeerLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1, 3),
    _CgsPeerLocation_Type()
)
cgsPeerLocation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsPeerLocation.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerLocation.setDescription("This object specifies the administratively assigned location of the GSLB peer. Its value must be same as the value configured in cgsLocationTable.")
_CgsPeerDnsName_Type = InetAddressDNS
_CgsPeerDnsName_Object = MibTableColumn
cgsPeerDnsName = _CgsPeerDnsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1, 4),
    _CgsPeerDnsName_Type()
)
cgsPeerDnsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsPeerDnsName.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerDnsName.setDescription("This object specifies the host name assigned uniquely to a GSLB peer. Its value is same as the value of sysName of the GSLB peer.")
_CgsPeerService_Type = CiscoGslbNodeServices
_CgsPeerService_Object = MibTableColumn
cgsPeerService = _CgsPeerService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1, 5),
    _CgsPeerService_Type()
)
cgsPeerService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsPeerService.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerService.setDescription("This object specifies the type of role the GSLB peer has in a GSLB network of peers. Its value is same as value of cgsNodeService of the GSLB peer.")
_CgsPeerStatus_Type = CiscoGslbPeerStatus
_CgsPeerStatus_Object = MibTableColumn
cgsPeerStatus = _CgsPeerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1, 6),
    _CgsPeerStatus_Type()
)
cgsPeerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsPeerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerStatus.setDescription("This object specifies the status of GSLB peer as known to the reporting GSLB device.")
_CgsPeerVersion_Type = SnmpAdminString
_CgsPeerVersion_Object = MibTableColumn
cgsPeerVersion = _CgsPeerVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 4, 1, 1, 7),
    _CgsPeerVersion_Type()
)
cgsPeerVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsPeerVersion.setStatus("current")
if mibBuilder.loadTexts:
    cgsPeerVersion.setDescription("This object specifies the software version installed on the GSLB peer.")
_CgsProxZoneStats_ObjectIdentity = ObjectIdentity
cgsProxZoneStats = _CgsProxZoneStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5)
)
_CgsProxZoneTable_Object = MibTable
cgsProxZoneTable = _CgsProxZoneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cgsProxZoneTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxZoneTable.setDescription("This table is used for configuring proximity zones. It consists a list of proximity probing statistics for each configured proximity zone.")
_CgsProxZoneEntry_Object = MibTableRow
cgsProxZoneEntry = _CgsProxZoneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1)
)
cgsProxZoneEntry.setIndexNames(
    (0, "CISCO-GSLB-SYSTEM-MIB", "cgsProxZoneName"),
)
if mibBuilder.loadTexts:
    cgsProxZoneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxZoneEntry.setDescription("An entry in cgsProxZoneTable. Each entry contains information on proximity zones and probing statistics. Entries can be added/deleted/modified by administrator action.")


class _CgsProxZoneName_Type(SnmpAdminString):
    """Custom type cgsProxZoneName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgsProxZoneName_Type.__name__ = "SnmpAdminString"
_CgsProxZoneName_Object = MibTableColumn
cgsProxZoneName = _CgsProxZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 1),
    _CgsProxZoneName_Type()
)
cgsProxZoneName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsProxZoneName.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxZoneName.setDescription("This object specifies a name given uniquely for a proximity zone.")


class _CgsProxPrimaryAddressType_Type(InetAddressType):
    """Custom type cgsProxPrimaryAddressType based on InetAddressType"""
    defaultValue = 1


_CgsProxPrimaryAddressType_Type.__name__ = "InetAddressType"
_CgsProxPrimaryAddressType_Object = MibTableColumn
cgsProxPrimaryAddressType = _CgsProxPrimaryAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 2),
    _CgsProxPrimaryAddressType_Type()
)
cgsProxPrimaryAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsProxPrimaryAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxPrimaryAddressType.setDescription("This object specifies the IP address type of the primary device being probed in the proximity zone.")
_CgsProxPrimaryAddress_Type = InetAddress
_CgsProxPrimaryAddress_Object = MibTableColumn
cgsProxPrimaryAddress = _CgsProxPrimaryAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 3),
    _CgsProxPrimaryAddress_Type()
)
cgsProxPrimaryAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsProxPrimaryAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxPrimaryAddress.setDescription("This object specifies the IP address of the primary device being probed in the proximity zone. The type of IP address is identified by cgsProxPrimaryAddressType. This object is mandatory for row creation.")


class _CgsProxSecondaryAddressType_Type(InetAddressType):
    """Custom type cgsProxSecondaryAddressType based on InetAddressType"""
    defaultValue = 1


_CgsProxSecondaryAddressType_Type.__name__ = "InetAddressType"
_CgsProxSecondaryAddressType_Object = MibTableColumn
cgsProxSecondaryAddressType = _CgsProxSecondaryAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 4),
    _CgsProxSecondaryAddressType_Type()
)
cgsProxSecondaryAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsProxSecondaryAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxSecondaryAddressType.setDescription("This object specifies the IP address type of the secondary device that may be probed in the proximity zone.")


class _CgsProxSecondaryAddress_Type(InetAddress):
    """Custom type cgsProxSecondaryAddress based on InetAddress"""
    defaultValue = OctetString("")


_CgsProxSecondaryAddress_Type.__name__ = "InetAddress"
_CgsProxSecondaryAddress_Object = MibTableColumn
cgsProxSecondaryAddress = _CgsProxSecondaryAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 5),
    _CgsProxSecondaryAddress_Type()
)
cgsProxSecondaryAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsProxSecondaryAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxSecondaryAddress.setDescription("This object specifies the IP address of the secondary device that may be probed for proximity in the proximity zone. The type of IP address is identified by cgsProxSecondaryAddressType.")
_CgsProxEchoSentReqs_Type = Counter32
_CgsProxEchoSentReqs_Object = MibTableColumn
cgsProxEchoSentReqs = _CgsProxEchoSentReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 6),
    _CgsProxEchoSentReqs_Type()
)
cgsProxEchoSentReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxEchoSentReqs.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxEchoSentReqs.setUnits("requests")
if mibBuilder.loadTexts:
    cgsProxEchoSentReqs.setDescription("This object indicates the number of DRP echo requests sent by GSLB to all probed devices.")
_CgsProxEchoRcvdResps_Type = Counter32
_CgsProxEchoRcvdResps_Object = MibTableColumn
cgsProxEchoRcvdResps = _CgsProxEchoRcvdResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 7),
    _CgsProxEchoRcvdResps_Type()
)
cgsProxEchoRcvdResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxEchoRcvdResps.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxEchoRcvdResps.setUnits("responses")
if mibBuilder.loadTexts:
    cgsProxEchoRcvdResps.setDescription("This object indicates the number of DRP echo responses received by GLSB from all probed devices.")
_CgsProxSentMeasureReqs_Type = Counter32
_CgsProxSentMeasureReqs_Object = MibTableColumn
cgsProxSentMeasureReqs = _CgsProxSentMeasureReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 8),
    _CgsProxSentMeasureReqs_Type()
)
cgsProxSentMeasureReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxSentMeasureReqs.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxSentMeasureReqs.setUnits("requests")
if mibBuilder.loadTexts:
    cgsProxSentMeasureReqs.setDescription("This object indicates the number of DRP measured requests sent by GSLB to all probed devices.")
_CgsProxRcvdMeasureResps_Type = Counter32
_CgsProxRcvdMeasureResps_Object = MibTableColumn
cgsProxRcvdMeasureResps = _CgsProxRcvdMeasureResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 9),
    _CgsProxRcvdMeasureResps_Type()
)
cgsProxRcvdMeasureResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxRcvdMeasureResps.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxRcvdMeasureResps.setUnits("responses")
if mibBuilder.loadTexts:
    cgsProxRcvdMeasureResps.setDescription("This object indicates the number of DRP measured responses received by GSLB from all probed devices.")
_CgsProxTotalSentReqs_Type = Counter32
_CgsProxTotalSentReqs_Object = MibTableColumn
cgsProxTotalSentReqs = _CgsProxTotalSentReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 10),
    _CgsProxTotalSentReqs_Type()
)
cgsProxTotalSentReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxTotalSentReqs.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxTotalSentReqs.setUnits("requests")
if mibBuilder.loadTexts:
    cgsProxTotalSentReqs.setDescription("This object indicates the total of DRP requests sent by GSLB to probed device in the proximity zone.")
_CgsProxTotalRcvdResps_Type = Counter32
_CgsProxTotalRcvdResps_Object = MibTableColumn
cgsProxTotalRcvdResps = _CgsProxTotalRcvdResps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 11),
    _CgsProxTotalRcvdResps_Type()
)
cgsProxTotalRcvdResps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxTotalRcvdResps.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxTotalRcvdResps.setUnits("responses")
if mibBuilder.loadTexts:
    cgsProxTotalRcvdResps.setDescription("This object indicates the total of DRP responses received by GSLB from all probed devices in the proximity zone.")
_CgsProxSendRate_Type = Unsigned32
_CgsProxSendRate_Object = MibTableColumn
cgsProxSendRate = _CgsProxSendRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 12),
    _CgsProxSendRate_Type()
)
cgsProxSendRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxSendRate.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxSendRate.setUnits("rate per second")
if mibBuilder.loadTexts:
    cgsProxSendRate.setDescription("This object indicates the current transmitted DRP request rate per second.")
_CgsProxRcvdRate_Type = Unsigned32
_CgsProxRcvdRate_Object = MibTableColumn
cgsProxRcvdRate = _CgsProxRcvdRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 13),
    _CgsProxRcvdRate_Type()
)
cgsProxRcvdRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxRcvdRate.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxRcvdRate.setUnits("rate per second")
if mibBuilder.loadTexts:
    cgsProxRcvdRate.setDescription("This object indicates the current received DRP response rate per second.")
_CgsProxPeakSendRate_Type = Unsigned32
_CgsProxPeakSendRate_Object = MibTableColumn
cgsProxPeakSendRate = _CgsProxPeakSendRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 14),
    _CgsProxPeakSendRate_Type()
)
cgsProxPeakSendRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxPeakSendRate.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxPeakSendRate.setUnits("rate per second")
if mibBuilder.loadTexts:
    cgsProxPeakSendRate.setDescription("This object indicates the peak transmitted DRP request rate per second.")
_CgsProxPeakRcvdRate_Type = Unsigned32
_CgsProxPeakRcvdRate_Object = MibTableColumn
cgsProxPeakRcvdRate = _CgsProxPeakRcvdRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 15),
    _CgsProxPeakRcvdRate_Type()
)
cgsProxPeakRcvdRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsProxPeakRcvdRate.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxPeakRcvdRate.setUnits("rate per second")
if mibBuilder.loadTexts:
    cgsProxPeakRcvdRate.setDescription("This object indicates the peak received DRP response rate per second.")


class _CgsProxStorageType_Type(StorageType):
    """Custom type cgsProxStorageType based on StorageType"""
    defaultValue = 3


_CgsProxStorageType_Type.__name__ = "StorageType"
_CgsProxStorageType_Object = MibTableColumn
cgsProxStorageType = _CgsProxStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 16),
    _CgsProxStorageType_Type()
)
cgsProxStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsProxStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgsProxRowStatus_Type = RowStatus
_CgsProxRowStatus_Object = MibTableColumn
cgsProxRowStatus = _CgsProxRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 5, 1, 1, 17),
    _CgsProxRowStatus_Type()
)
cgsProxRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsProxRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsProxRowStatus.setDescription("This object is used to create/delete an entry in the cgsProxZoneTable.")
_CgsResources_ObjectIdentity = ObjectIdentity
cgsResources = _CgsResources_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6)
)
_CgsRegionTable_Object = MibTable
cgsRegionTable = _CgsRegionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cgsRegionTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsRegionTable.setDescription("This table is used to configure regions on the device. It consists a list of regions configured on the GSLB device.")
_CgsRegionEntry_Object = MibTableRow
cgsRegionEntry = _CgsRegionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 1, 1)
)
cgsRegionEntry.setIndexNames(
    (0, "CISCO-GSLB-SYSTEM-MIB", "cgsRegionName"),
)
if mibBuilder.loadTexts:
    cgsRegionEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsRegionEntry.setDescription("An entry in cgsRegionTable. Each entry contains the information about a region. Entries can be added/deleted/modified by administrator action.")


class _CgsRegionName_Type(SnmpAdminString):
    """Custom type cgsRegionName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgsRegionName_Type.__name__ = "SnmpAdminString"
_CgsRegionName_Object = MibTableColumn
cgsRegionName = _CgsRegionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 1, 1, 1),
    _CgsRegionName_Type()
)
cgsRegionName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsRegionName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsRegionName.setDescription("This object specifies the name given uniquely for a region.")


class _CgsRegionComments_Type(SnmpAdminString):
    """Custom type cgsRegionComments based on SnmpAdminString"""
    defaultValue = OctetString("")


_CgsRegionComments_Type.__name__ = "SnmpAdminString"
_CgsRegionComments_Object = MibTableColumn
cgsRegionComments = _CgsRegionComments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 1, 1, 2),
    _CgsRegionComments_Type()
)
cgsRegionComments.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsRegionComments.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsRegionComments.setDescription("This object specifies the comments associated with the region.")


class _CgsRegionStorageType_Type(StorageType):
    """Custom type cgsRegionStorageType based on StorageType"""
    defaultValue = 3


_CgsRegionStorageType_Type.__name__ = "StorageType"
_CgsRegionStorageType_Object = MibTableColumn
cgsRegionStorageType = _CgsRegionStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 1, 1, 3),
    _CgsRegionStorageType_Type()
)
cgsRegionStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsRegionStorageType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsRegionStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgsRegionRowStatus_Type = RowStatus
_CgsRegionRowStatus_Object = MibTableColumn
cgsRegionRowStatus = _CgsRegionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 1, 1, 4),
    _CgsRegionRowStatus_Type()
)
cgsRegionRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsRegionRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgsRegionRowStatus.setDescription("This object is used to create/delete an entry in the cgsRegionTable")
_CgsLocationTable_Object = MibTable
cgsLocationTable = _CgsLocationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cgsLocationTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationTable.setDescription("This table is used to configure locations on the device. It consists a list of locations configured on the GSLB device.")
_CgsLocationEntry_Object = MibTableRow
cgsLocationEntry = _CgsLocationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2, 1)
)
cgsLocationEntry.setIndexNames(
    (0, "CISCO-GSLB-SYSTEM-MIB", "cgsLocationName"),
)
if mibBuilder.loadTexts:
    cgsLocationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationEntry.setDescription("An entry in cgsLocationTable. Each entry contains the information about a location. Entries can be added/deleted/modified by administrator action.")


class _CgsLocationName_Type(SnmpAdminString):
    """Custom type cgsLocationName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgsLocationName_Type.__name__ = "SnmpAdminString"
_CgsLocationName_Object = MibTableColumn
cgsLocationName = _CgsLocationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2, 1, 1),
    _CgsLocationName_Type()
)
cgsLocationName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsLocationName.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationName.setDescription("This object specifies the name given uniquely for a location.")
_CgsLocationRegion_Type = SnmpAdminString
_CgsLocationRegion_Object = MibTableColumn
cgsLocationRegion = _CgsLocationRegion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2, 1, 2),
    _CgsLocationRegion_Type()
)
cgsLocationRegion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsLocationRegion.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationRegion.setDescription("This object specifies a region to which this location instance is associated. This object is mandatory for a row creation.")


class _CgsLocationZone_Type(SnmpAdminString):
    """Custom type cgsLocationZone based on SnmpAdminString"""
    defaultValue = OctetString("")


_CgsLocationZone_Type.__name__ = "SnmpAdminString"
_CgsLocationZone_Object = MibTableColumn
cgsLocationZone = _CgsLocationZone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2, 1, 3),
    _CgsLocationZone_Type()
)
cgsLocationZone.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsLocationZone.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationZone.setDescription("This object specifies a zone to which this location instance is associated.")


class _CgsLocationComments_Type(SnmpAdminString):
    """Custom type cgsLocationComments based on SnmpAdminString"""
    defaultValue = OctetString("")


_CgsLocationComments_Type.__name__ = "SnmpAdminString"
_CgsLocationComments_Object = MibTableColumn
cgsLocationComments = _CgsLocationComments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2, 1, 4),
    _CgsLocationComments_Type()
)
cgsLocationComments.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsLocationComments.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationComments.setDescription("This object specifies the comments associated with the location.")


class _CgsLocationStorageType_Type(StorageType):
    """Custom type cgsLocationStorageType based on StorageType"""
    defaultValue = 3


_CgsLocationStorageType_Type.__name__ = "StorageType"
_CgsLocationStorageType_Object = MibTableColumn
cgsLocationStorageType = _CgsLocationStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2, 1, 5),
    _CgsLocationStorageType_Type()
)
cgsLocationStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsLocationStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationStorageType.setDescription("This object specifies the storage type for this conceptual row")
_CgsLocationRowStatus_Type = RowStatus
_CgsLocationRowStatus_Object = MibTableColumn
cgsLocationRowStatus = _CgsLocationRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 2, 1, 6),
    _CgsLocationRowStatus_Type()
)
cgsLocationRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsLocationRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsLocationRowStatus.setDescription("This object is used to create/delete an entry in the cgsLocationTable")
_CgsRegionIdTable_Object = MibTable
cgsRegionIdTable = _CgsRegionIdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3)
)
if mibBuilder.loadTexts:
    cgsRegionIdTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsRegionIdTable.setDescription("This table is used to configure regions on the device. It consists a list of regions configured on the GSLB device.")
_CgsRegionIdEntry_Object = MibTableRow
cgsRegionIdEntry = _CgsRegionIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1)
)
cgsRegionIdEntry.setIndexNames(
    (0, "CISCO-GSLB-SYSTEM-MIB", "cgsRegionId"),
)
if mibBuilder.loadTexts:
    cgsRegionIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsRegionIdEntry.setDescription("An entry in cgsRegionIdTable.Each entry contains the information about a region. Entries can be added/deleted/modified by administrator action.")


class _CgsRegionId_Type(Unsigned32):
    """Custom type cgsRegionId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgsRegionId_Type.__name__ = "Unsigned32"
_CgsRegionId_Object = MibTableColumn
cgsRegionId = _CgsRegionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 1),
    _CgsRegionId_Type()
)
cgsRegionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsRegionId.setStatus("current")
if mibBuilder.loadTexts:
    cgsRegionId.setDescription("This object uniquely identifies a region.")


class _CgsRegionIdName_Type(SnmpAdminString):
    """Custom type cgsRegionIdName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CgsRegionIdName_Type.__name__ = "SnmpAdminString"
_CgsRegionIdName_Object = MibTableColumn
cgsRegionIdName = _CgsRegionIdName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 2),
    _CgsRegionIdName_Type()
)
cgsRegionIdName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsRegionIdName.setStatus("current")
if mibBuilder.loadTexts:
    cgsRegionIdName.setDescription("This object specifies the name given uniquely for a region.")


class _CgsRegionIdComments_Type(SnmpAdminString):
    """Custom type cgsRegionIdComments based on SnmpAdminString"""
    defaultValue = OctetString("")


_CgsRegionIdComments_Type.__name__ = "SnmpAdminString"
_CgsRegionIdComments_Object = MibTableColumn
cgsRegionIdComments = _CgsRegionIdComments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 3),
    _CgsRegionIdComments_Type()
)
cgsRegionIdComments.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsRegionIdComments.setStatus("current")
if mibBuilder.loadTexts:
    cgsRegionIdComments.setDescription("This object specifies the comments associated with the region.")
_CgsReqCountPerRegionId_Type = Counter32
_CgsReqCountPerRegionId_Object = MibTableColumn
cgsReqCountPerRegionId = _CgsReqCountPerRegionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 4),
    _CgsReqCountPerRegionId_Type()
)
cgsReqCountPerRegionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsReqCountPerRegionId.setStatus("current")
if mibBuilder.loadTexts:
    cgsReqCountPerRegionId.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgsReqCountPerRegionId.setDescription("This object indicates the total number of DNS requests received from this region since the GSLB device was last started.")
_CgsReqCountRatePerRegionId1Min_Type = Gauge32
_CgsReqCountRatePerRegionId1Min_Object = MibTableColumn
cgsReqCountRatePerRegionId1Min = _CgsReqCountRatePerRegionId1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 5),
    _CgsReqCountRatePerRegionId1Min_Type()
)
cgsReqCountRatePerRegionId1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId1Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId1Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId1Min.setDescription("This object indicates the average per second DNS requests received from this region, calculated during the last one minute interval.")
_CgsReqCountRatePerRegionId5Min_Type = Gauge32
_CgsReqCountRatePerRegionId5Min_Object = MibTableColumn
cgsReqCountRatePerRegionId5Min = _CgsReqCountRatePerRegionId5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 6),
    _CgsReqCountRatePerRegionId5Min_Type()
)
cgsReqCountRatePerRegionId5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId5Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId5Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId5Min.setDescription("This object indicates the average per second DNS requests received from this region , calculated during the last 5 minute interval.")
_CgsReqCountRatePerRegionId30Min_Type = Gauge32
_CgsReqCountRatePerRegionId30Min_Object = MibTableColumn
cgsReqCountRatePerRegionId30Min = _CgsReqCountRatePerRegionId30Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 7),
    _CgsReqCountRatePerRegionId30Min_Type()
)
cgsReqCountRatePerRegionId30Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId30Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId30Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId30Min.setDescription("This object indicates the average per second DNS requests received from this region , calculated during the last 30 minute interval.")
_CgsReqCountRatePerRegionId4Hr_Type = Gauge32
_CgsReqCountRatePerRegionId4Hr_Object = MibTableColumn
cgsReqCountRatePerRegionId4Hr = _CgsReqCountRatePerRegionId4Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 8),
    _CgsReqCountRatePerRegionId4Hr_Type()
)
cgsReqCountRatePerRegionId4Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId4Hr.setStatus("current")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId4Hr.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsReqCountRatePerRegionId4Hr.setDescription("This object indicates the average per second DNS requests received from this region , calculated during the last 4 hour interval.")
_CgsAnswerCountPerRegionId_Type = Counter32
_CgsAnswerCountPerRegionId_Object = MibTableColumn
cgsAnswerCountPerRegionId = _CgsAnswerCountPerRegionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 9),
    _CgsAnswerCountPerRegionId_Type()
)
cgsAnswerCountPerRegionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsAnswerCountPerRegionId.setStatus("current")
if mibBuilder.loadTexts:
    cgsAnswerCountPerRegionId.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgsAnswerCountPerRegionId.setDescription("This object indicates the total number of times answers in this region are used in replying for DNS queries, since the GSLB device was last started.")
_CgsAnswerCountRatePerRegionId1Min_Type = Gauge32
_CgsAnswerCountRatePerRegionId1Min_Object = MibTableColumn
cgsAnswerCountRatePerRegionId1Min = _CgsAnswerCountRatePerRegionId1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 10),
    _CgsAnswerCountRatePerRegionId1Min_Type()
)
cgsAnswerCountRatePerRegionId1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId1Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId1Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId1Min.setDescription("This object indicates the average per second hit count for answers in this region, calculated during the last 1 minute interval.")
_CgsAnswerCountRatePerRegionId5Min_Type = Gauge32
_CgsAnswerCountRatePerRegionId5Min_Object = MibTableColumn
cgsAnswerCountRatePerRegionId5Min = _CgsAnswerCountRatePerRegionId5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 11),
    _CgsAnswerCountRatePerRegionId5Min_Type()
)
cgsAnswerCountRatePerRegionId5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId5Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId5Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId5Min.setDescription("This object indicates the average per second hit count for answers in this region, calculated during the last 5 minute interval.")
_CgsAnswerCountRatePerRegionId30Min_Type = Gauge32
_CgsAnswerCountRatePerRegionId30Min_Object = MibTableColumn
cgsAnswerCountRatePerRegionId30Min = _CgsAnswerCountRatePerRegionId30Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 12),
    _CgsAnswerCountRatePerRegionId30Min_Type()
)
cgsAnswerCountRatePerRegionId30Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId30Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId30Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId30Min.setDescription("This object indicates the average per second hit count for answers in this region, calculated during the last 30 minute interval.")
_CgsAnswerCountRatePerRegionId4Hr_Type = Gauge32
_CgsAnswerCountRatePerRegionId4Hr_Object = MibTableColumn
cgsAnswerCountRatePerRegionId4Hr = _CgsAnswerCountRatePerRegionId4Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 13),
    _CgsAnswerCountRatePerRegionId4Hr_Type()
)
cgsAnswerCountRatePerRegionId4Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId4Hr.setStatus("current")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId4Hr.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsAnswerCountRatePerRegionId4Hr.setDescription("This object indicates the average per second hit count for answers in this region, calculated during the last 4 hour interval.")
_CgsUnAnswerCountPerRegionId_Type = Counter32
_CgsUnAnswerCountPerRegionId_Object = MibTableColumn
cgsUnAnswerCountPerRegionId = _CgsUnAnswerCountPerRegionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 14),
    _CgsUnAnswerCountPerRegionId_Type()
)
cgsUnAnswerCountPerRegionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsUnAnswerCountPerRegionId.setStatus("current")
if mibBuilder.loadTexts:
    cgsUnAnswerCountPerRegionId.setUnits("number of hits")
if mibBuilder.loadTexts:
    cgsUnAnswerCountPerRegionId.setDescription("This object indicates the total number of times DNS requests from this region have not been answered, since the GSLB device was last started.")
_CgsUnAnswerCountRatePerRegionId1Min_Type = Gauge32
_CgsUnAnswerCountRatePerRegionId1Min_Object = MibTableColumn
cgsUnAnswerCountRatePerRegionId1Min = _CgsUnAnswerCountRatePerRegionId1Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 15),
    _CgsUnAnswerCountRatePerRegionId1Min_Type()
)
cgsUnAnswerCountRatePerRegionId1Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId1Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId1Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId1Min.setDescription("This object indicates the average per second unanswered DNS requests from this region, calculated during the last one minute.")
_CgsUnAnswerCountRatePerRegionId5Min_Type = Gauge32
_CgsUnAnswerCountRatePerRegionId5Min_Object = MibTableColumn
cgsUnAnswerCountRatePerRegionId5Min = _CgsUnAnswerCountRatePerRegionId5Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 16),
    _CgsUnAnswerCountRatePerRegionId5Min_Type()
)
cgsUnAnswerCountRatePerRegionId5Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId5Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId5Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId5Min.setDescription("This object indicates the average per second unanswered DNS requests from this region, calculated during the last 5 minute interval.")
_CgsUnAnswerCountRatePerRegionId30Min_Type = Gauge32
_CgsUnAnswerCountRatePerRegionId30Min_Object = MibTableColumn
cgsUnAnswerCountRatePerRegionId30Min = _CgsUnAnswerCountRatePerRegionId30Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 17),
    _CgsUnAnswerCountRatePerRegionId30Min_Type()
)
cgsUnAnswerCountRatePerRegionId30Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId30Min.setStatus("current")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId30Min.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId30Min.setDescription("This object indicates the average per second unanswered DNS requests from this region, calculated during the last 30 minute interval.")
_CgsUnAnswerCountRatePerRegionId4Hr_Type = Gauge32
_CgsUnAnswerCountRatePerRegionId4Hr_Object = MibTableColumn
cgsUnAnswerCountRatePerRegionId4Hr = _CgsUnAnswerCountRatePerRegionId4Hr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 18),
    _CgsUnAnswerCountRatePerRegionId4Hr_Type()
)
cgsUnAnswerCountRatePerRegionId4Hr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId4Hr.setStatus("current")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId4Hr.setUnits("hits per second")
if mibBuilder.loadTexts:
    cgsUnAnswerCountRatePerRegionId4Hr.setDescription("This object indicates the average per second unanswered DNS requests from this region, calculated during the last 4 hour interval.")


class _CgsRegionIdStorageType_Type(StorageType):
    """Custom type cgsRegionIdStorageType based on StorageType"""
    defaultValue = 3


_CgsRegionIdStorageType_Type.__name__ = "StorageType"
_CgsRegionIdStorageType_Object = MibTableColumn
cgsRegionIdStorageType = _CgsRegionIdStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 19),
    _CgsRegionIdStorageType_Type()
)
cgsRegionIdStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsRegionIdStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cgsRegionIdStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CgsRegionIdRowStatus_Type = RowStatus
_CgsRegionIdRowStatus_Object = MibTableColumn
cgsRegionIdRowStatus = _CgsRegionIdRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 1, 6, 3, 1, 20),
    _CgsRegionIdRowStatus_Type()
)
cgsRegionIdRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsRegionIdRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsRegionIdRowStatus.setDescription("This object is used to create/delete an entry in the cgsRegionIdTable. Users can modify all writable objects in this row when this object value is 'active'. The cgsRegionIdName object need to be set to valid value by the users before user can activate the row.")
_CiscoGslbSystemMIBConform_ObjectIdentity = ObjectIdentity
ciscoGslbSystemMIBConform = _CiscoGslbSystemMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2)
)
_CiscoGslbSystemMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGslbSystemMIBCompliances = _CiscoGslbSystemMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 1)
)
_CiscoGslbSystemMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGslbSystemMIBGroups = _CiscoGslbSystemMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2)
)

# Managed Objects groups

ciscoGslbSystemGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 1)
)
ciscoGslbSystemGeneralGroup.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "cgsNodeService"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsNodeCommIfName"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsNodeCommIfIndex"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsNodeStatus"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsNodeLocation"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsNodeRegion"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbSystemGeneralGroup.setDescription("A collection of objects providing general GSLB status.")

ciscoGslbSystemPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 2)
)
ciscoGslbSystemPeerGroup.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "cgsPeerLocation"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerDnsName"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerService"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerStatus"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerVersion"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemPeerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbSystemPeerGroup.setDescription("A collection of objects providing GSLB peer status.")

ciscoGslbSystemProxZoneGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 3)
)
ciscoGslbSystemProxZoneGroup.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "cgsProxPrimaryAddressType"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxPrimaryAddress"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxSecondaryAddressType"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxSecondaryAddress"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxEchoSentReqs"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxEchoRcvdResps"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxSentMeasureReqs"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxRcvdMeasureResps"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxTotalSentReqs"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxTotalRcvdResps"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxSendRate"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxRcvdRate"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxPeakSendRate"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxPeakRcvdRate"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxStorageType"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsProxRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemProxZoneGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbSystemProxZoneGroup.setDescription("A collection of objects providing GSLB proximity zone statistics.")

ciscoGslbSystemResourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 4)
)
ciscoGslbSystemResourceGroup.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "cgsRegionComments"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsRegionStorageType"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsRegionRowStatus"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationRegion"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationZone"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationComments"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationStorageType"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemResourceGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGslbSystemResourceGroup.setDescription("A collection of objects providing GSLB resource configurations.")

ciscoGslbSystemNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 5)
)
ciscoGslbSystemNotifControlGroup.setObjects(
    ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerEventNotifEnable")
)
if mibBuilder.loadTexts:
    ciscoGslbSystemNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbSystemNotifControlGroup.setDescription("This group of objects controls the sending of notifications defined in this MIB module.")

ciscoGslbSystemNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 6)
)
ciscoGslbSystemNotifObjectsGroup.setObjects(
    ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerPrevStatus")
)
if mibBuilder.loadTexts:
    ciscoGslbSystemNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbSystemNotifObjectsGroup.setDescription("A collection of objects that convey information for notifications defined in this MIB module.")

ciscoGslbSystemResourceLocationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 8)
)
ciscoGslbSystemResourceLocationGroup.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "cgsLocationRegion"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationZone"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationComments"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationStorageType"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsLocationRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemResourceLocationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbSystemResourceLocationGroup.setDescription("A collection of objects providing GSLB location resource configurations.")

ciscoGslbSystemResourceRegionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 9)
)
ciscoGslbSystemResourceRegionGroup.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "cgsRegionIdName"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsRegionIdComments"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsReqCountPerRegionId"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsReqCountRatePerRegionId1Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsReqCountRatePerRegionId5Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsReqCountRatePerRegionId30Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsReqCountRatePerRegionId4Hr"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsAnswerCountPerRegionId"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsAnswerCountRatePerRegionId1Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsAnswerCountRatePerRegionId5Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsAnswerCountRatePerRegionId30Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsAnswerCountRatePerRegionId4Hr"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsUnAnswerCountPerRegionId"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsUnAnswerCountRatePerRegionId1Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsUnAnswerCountRatePerRegionId5Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsUnAnswerCountRatePerRegionId30Min"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsUnAnswerCountRatePerRegionId4Hr"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsRegionIdStorageType"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsRegionIdRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemResourceRegionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGslbSystemResourceRegionGroup.setDescription("A collection of objects providing GSLB region resource configurations.")


# Notification objects

ciscoGslbSystemPeerEventStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 0, 1)
)
ciscoGslbSystemPeerEventStatus.setObjects(
      *(("SNMPv2-MIB", "sysName"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerDnsName"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerService"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerPrevStatus"),
        ("CISCO-GSLB-SYSTEM-MIB", "cgsPeerStatus"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemPeerEventStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemPeerEventStatus.setDescription("This notification is sent when the value of cgsPeerStatus changes from one state to another. This notification is reported only by a GSLB device with cgsNodeService value of 'primary'.")


# Notifications groups

ciscoGslbSystemNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 2, 7)
)
ciscoGslbSystemNotifGroup.setObjects(
    ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemPeerEventStatus")
)
if mibBuilder.loadTexts:
    ciscoGslbSystemNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemNotifGroup.setDescription("A collection of objects providing GSLB System events.")


# Agent capabilities


# Module compliance

ciscoGslbSystemMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 1, 1)
)
ciscoGslbSystemMIBCompliance.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemGeneralGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemPeerGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemProxZoneGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemResourceGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemNotifControlGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemNotifObjectsGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemMIBCompliance.setDescription("Compliance statement for entities which implement the Cisco GSLB System MIB")

ciscoGslbSystemMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 589, 2, 1, 2)
)
ciscoGslbSystemMIBComplianceRev1.setObjects(
      *(("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemGeneralGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemPeerGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemProxZoneGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemNotifControlGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemNotifObjectsGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemNotifGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemResourceLocationGroup"),
        ("CISCO-GSLB-SYSTEM-MIB", "ciscoGslbSystemResourceRegionGroup"))
)
if mibBuilder.loadTexts:
    ciscoGslbSystemMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemMIBComplianceRev1.setDescription("Compliance statement for entities which implement the Cisco GSLB System MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GSLB-SYSTEM-MIB",
    **{"ciscoGslbSystemMIB": ciscoGslbSystemMIB,
       "ciscoGslbSystemMIBNotifs": ciscoGslbSystemMIBNotifs,
       "ciscoGslbSystemPeerEventStatus": ciscoGslbSystemPeerEventStatus,
       "ciscoGslbSystemMIBObjects": ciscoGslbSystemMIBObjects,
       "cgsNotifControl": cgsNotifControl,
       "cgsPeerEventNotifEnable": cgsPeerEventNotifEnable,
       "cgsNotifObjects": cgsNotifObjects,
       "cgsPeerPrevStatus": cgsPeerPrevStatus,
       "cgsGeneral": cgsGeneral,
       "cgsNodeService": cgsNodeService,
       "cgsNodeCommIfName": cgsNodeCommIfName,
       "cgsNodeCommIfIndex": cgsNodeCommIfIndex,
       "cgsNodeStatus": cgsNodeStatus,
       "cgsNodeLocation": cgsNodeLocation,
       "cgsNodeRegion": cgsNodeRegion,
       "cgsPeer": cgsPeer,
       "cgsPeerTable": cgsPeerTable,
       "cgsPeerEntry": cgsPeerEntry,
       "cgsPeerAddressType": cgsPeerAddressType,
       "cgsPeerAddress": cgsPeerAddress,
       "cgsPeerLocation": cgsPeerLocation,
       "cgsPeerDnsName": cgsPeerDnsName,
       "cgsPeerService": cgsPeerService,
       "cgsPeerStatus": cgsPeerStatus,
       "cgsPeerVersion": cgsPeerVersion,
       "cgsProxZoneStats": cgsProxZoneStats,
       "cgsProxZoneTable": cgsProxZoneTable,
       "cgsProxZoneEntry": cgsProxZoneEntry,
       "cgsProxZoneName": cgsProxZoneName,
       "cgsProxPrimaryAddressType": cgsProxPrimaryAddressType,
       "cgsProxPrimaryAddress": cgsProxPrimaryAddress,
       "cgsProxSecondaryAddressType": cgsProxSecondaryAddressType,
       "cgsProxSecondaryAddress": cgsProxSecondaryAddress,
       "cgsProxEchoSentReqs": cgsProxEchoSentReqs,
       "cgsProxEchoRcvdResps": cgsProxEchoRcvdResps,
       "cgsProxSentMeasureReqs": cgsProxSentMeasureReqs,
       "cgsProxRcvdMeasureResps": cgsProxRcvdMeasureResps,
       "cgsProxTotalSentReqs": cgsProxTotalSentReqs,
       "cgsProxTotalRcvdResps": cgsProxTotalRcvdResps,
       "cgsProxSendRate": cgsProxSendRate,
       "cgsProxRcvdRate": cgsProxRcvdRate,
       "cgsProxPeakSendRate": cgsProxPeakSendRate,
       "cgsProxPeakRcvdRate": cgsProxPeakRcvdRate,
       "cgsProxStorageType": cgsProxStorageType,
       "cgsProxRowStatus": cgsProxRowStatus,
       "cgsResources": cgsResources,
       "cgsRegionTable": cgsRegionTable,
       "cgsRegionEntry": cgsRegionEntry,
       "cgsRegionName": cgsRegionName,
       "cgsRegionComments": cgsRegionComments,
       "cgsRegionStorageType": cgsRegionStorageType,
       "cgsRegionRowStatus": cgsRegionRowStatus,
       "cgsLocationTable": cgsLocationTable,
       "cgsLocationEntry": cgsLocationEntry,
       "cgsLocationName": cgsLocationName,
       "cgsLocationRegion": cgsLocationRegion,
       "cgsLocationZone": cgsLocationZone,
       "cgsLocationComments": cgsLocationComments,
       "cgsLocationStorageType": cgsLocationStorageType,
       "cgsLocationRowStatus": cgsLocationRowStatus,
       "cgsRegionIdTable": cgsRegionIdTable,
       "cgsRegionIdEntry": cgsRegionIdEntry,
       "cgsRegionId": cgsRegionId,
       "cgsRegionIdName": cgsRegionIdName,
       "cgsRegionIdComments": cgsRegionIdComments,
       "cgsReqCountPerRegionId": cgsReqCountPerRegionId,
       "cgsReqCountRatePerRegionId1Min": cgsReqCountRatePerRegionId1Min,
       "cgsReqCountRatePerRegionId5Min": cgsReqCountRatePerRegionId5Min,
       "cgsReqCountRatePerRegionId30Min": cgsReqCountRatePerRegionId30Min,
       "cgsReqCountRatePerRegionId4Hr": cgsReqCountRatePerRegionId4Hr,
       "cgsAnswerCountPerRegionId": cgsAnswerCountPerRegionId,
       "cgsAnswerCountRatePerRegionId1Min": cgsAnswerCountRatePerRegionId1Min,
       "cgsAnswerCountRatePerRegionId5Min": cgsAnswerCountRatePerRegionId5Min,
       "cgsAnswerCountRatePerRegionId30Min": cgsAnswerCountRatePerRegionId30Min,
       "cgsAnswerCountRatePerRegionId4Hr": cgsAnswerCountRatePerRegionId4Hr,
       "cgsUnAnswerCountPerRegionId": cgsUnAnswerCountPerRegionId,
       "cgsUnAnswerCountRatePerRegionId1Min": cgsUnAnswerCountRatePerRegionId1Min,
       "cgsUnAnswerCountRatePerRegionId5Min": cgsUnAnswerCountRatePerRegionId5Min,
       "cgsUnAnswerCountRatePerRegionId30Min": cgsUnAnswerCountRatePerRegionId30Min,
       "cgsUnAnswerCountRatePerRegionId4Hr": cgsUnAnswerCountRatePerRegionId4Hr,
       "cgsRegionIdStorageType": cgsRegionIdStorageType,
       "cgsRegionIdRowStatus": cgsRegionIdRowStatus,
       "ciscoGslbSystemMIBConform": ciscoGslbSystemMIBConform,
       "ciscoGslbSystemMIBCompliances": ciscoGslbSystemMIBCompliances,
       "ciscoGslbSystemMIBCompliance": ciscoGslbSystemMIBCompliance,
       "ciscoGslbSystemMIBComplianceRev1": ciscoGslbSystemMIBComplianceRev1,
       "ciscoGslbSystemMIBGroups": ciscoGslbSystemMIBGroups,
       "ciscoGslbSystemGeneralGroup": ciscoGslbSystemGeneralGroup,
       "ciscoGslbSystemPeerGroup": ciscoGslbSystemPeerGroup,
       "ciscoGslbSystemProxZoneGroup": ciscoGslbSystemProxZoneGroup,
       "ciscoGslbSystemResourceGroup": ciscoGslbSystemResourceGroup,
       "ciscoGslbSystemNotifControlGroup": ciscoGslbSystemNotifControlGroup,
       "ciscoGslbSystemNotifObjectsGroup": ciscoGslbSystemNotifObjectsGroup,
       "ciscoGslbSystemNotifGroup": ciscoGslbSystemNotifGroup,
       "ciscoGslbSystemResourceLocationGroup": ciscoGslbSystemResourceLocationGroup,
       "ciscoGslbSystemResourceRegionGroup": ciscoGslbSystemResourceRegionGroup}
)
