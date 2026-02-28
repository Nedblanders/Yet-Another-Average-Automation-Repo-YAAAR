# SNMP MIB module (CISCO-LWAPP-DHCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-DHCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:54 2026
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

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoLwappDhcpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792)
)
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIB.setRevisions(
        ("2017-04-27 00:00",
         "2012-01-31 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIB.setLastUpdated("201704270000Z")
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIB.setDescription("This MIB is used to manage Dynamic Host Configuration Protocol (DHCP) related information on the devices operating as Central controllers, that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends them to the controller to which it is logically connected. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the Central Controller. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobile Node, Mobile Station(MS) and client are used interchangeably. REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappDhcpMIBNotif_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpMIBNotif = _CiscoLwappDhcpMIBNotif_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 0)
)
_CiscoLwappDhcpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpMIBObjects = _CiscoLwappDhcpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1)
)
_CiscoLwappDhcpGlobalConfig_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpGlobalConfig = _CiscoLwappDhcpGlobalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 1)
)


class _CLDhcpClearAllStats_Type(TruthValue):
    """Custom type cLDhcpClearAllStats based on TruthValue"""
    defaultValue = 2


_CLDhcpClearAllStats_Type.__name__ = "TruthValue"
_CLDhcpClearAllStats_Object = MibScalar
cLDhcpClearAllStats = _CLDhcpClearAllStats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 1, 1),
    _CLDhcpClearAllStats_Type()
)
cLDhcpClearAllStats.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLDhcpClearAllStats.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpClearAllStats.setDescription("This object specifies if the statistics of the DHCP servers is cleared or not. A 'true' value clears all the statistics of all the DHCP servers. A 'false' value specifies that statistics of all the DHCP servers has not been cleared.")


class _CLDhcpOpt82RemoteIdFormat_Type(Integer32):
    """Custom type cLDhcpOpt82RemoteIdFormat based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("apMac", 1),
          ("apMacSsid", 2),
          ("apEthMac", 3),
          ("apNameSsid", 4),
          ("apGroupName", 5),
          ("flexGroupName", 6),
          ("apLocation", 7),
          ("apMacVlanId", 8),
          ("apNameVlanId", 9),
          ("apEthMacSsid", 10))
    )


_CLDhcpOpt82RemoteIdFormat_Type.__name__ = "Integer32"
_CLDhcpOpt82RemoteIdFormat_Object = MibScalar
cLDhcpOpt82RemoteIdFormat = _CLDhcpOpt82RemoteIdFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 1, 2),
    _CLDhcpOpt82RemoteIdFormat_Type()
)
cLDhcpOpt82RemoteIdFormat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLDhcpOpt82RemoteIdFormat.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpOpt82RemoteIdFormat.setDescription("This object specifies the format for RemoteId field in DHCP option 82 of the controller. apMac (1) - The DHCP Option 82 RemoteID format is set to ap-mac. apMacSsid(2) - The DHCP Option 82 RemoteID format is set to apmac::SSID. apEthMac(3) - The DHCP Option 82 RemoteId format is set to AP ethernet Mac address. apNameSsid(4) - The DHCP Option 82 RemoteID format is set to AP name - SSID. apGroupName(5) - The DHCP Option 82 RemoteID format is set to AP group Name. flexGroupName(6) - The DHCP Option 82 RemoteID format is set to flex group Name. apLocation(7) - The DHCP Option 82 RemoteID format is set to AP location. apMacVlanId(8) - The DHCP Option 82 RemoteID format is set to AP Mac vlan id. apNameVlanId(9) - The DHCP Option 82 RemoteID format is set to AP Name vlan id. apEthMacSsid(10) - The DHCP Option 82 RemoteID format is set to AP ethernet MAC SSID. ")
_CLDhcpClearAllDiscontinuityTime_Type = TimeStamp
_CLDhcpClearAllDiscontinuityTime_Object = MibScalar
cLDhcpClearAllDiscontinuityTime = _CLDhcpClearAllDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 1, 3),
    _CLDhcpClearAllDiscontinuityTime_Type()
)
cLDhcpClearAllDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpClearAllDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpClearAllDiscontinuityTime.setDescription("This object represents the value of sysUpTime on the most recent occasion at which any one or more of this DHCP server counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CLDhcpTimeout_Type = Unsigned32
_CLDhcpTimeout_Object = MibScalar
cLDhcpTimeout = _CLDhcpTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 1, 4),
    _CLDhcpTimeout_Type()
)
cLDhcpTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLDhcpTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cLDhcpTimeout.setDescription("This object specifies the time to wait for DHCP address assignment once the user associates.")


class _CLDhcpOpt37RemoteIdFormat_Type(Integer32):
    """Custom type cLDhcpOpt37RemoteIdFormat based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("apMac", 1),
          ("apMacSsid", 2),
          ("apEthMac", 3),
          ("apNameSsid", 4),
          ("apGroupName", 5),
          ("flexGroupName", 6),
          ("apLocation", 7),
          ("apMacVlanId", 8),
          ("apNameVlanId", 9),
          ("apEthMacSsid", 10))
    )


_CLDhcpOpt37RemoteIdFormat_Type.__name__ = "Integer32"
_CLDhcpOpt37RemoteIdFormat_Object = MibScalar
cLDhcpOpt37RemoteIdFormat = _CLDhcpOpt37RemoteIdFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 1, 5),
    _CLDhcpOpt37RemoteIdFormat_Type()
)
cLDhcpOpt37RemoteIdFormat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLDhcpOpt37RemoteIdFormat.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpOpt37RemoteIdFormat.setDescription("This object is specific to DHCP IPV6 and it specifies the format for RemoteId field in DHCP option 37 of the controller. apMac (1) - The DHCP Option 37 RemoteID format is set to ap-mac. apMacSsid(2) - The DHCP Option 37 RemoteID format is set to apmac::SSID. apEthMac(3) - The DHCP Option 37 RemoteId format is set to AP ethernet MAC address. apNameSsid(4) - The DHCP Option 37 RemoteID format is set to AP name - SSID. apGroupName(5) - The DHCP Option 37 RemoteID format is set to AP group Name. flexGroupName(6) - The DHCP Option 37 RemoteID format is set to flex group name. apLocation(7) - The DHCP Option 37 RemoteID format is set to AP location. apMacVlanId(8) - The DHCP Option 37 RemoteID format is set to AP MAC vlan id. apNameVlanId(9) - The DHCP Option 37 RemoteID format is set to AP Name vlan id. apEthMacSsid(10) - The DHCP Option 37 RemoteID format is set to AP ethernet MAC SSID.")
_CiscoLwappDhcpStatsConfig_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpStatsConfig = _CiscoLwappDhcpStatsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 2)
)
_CLDhcpStatsConfigTable_Object = MibTable
cLDhcpStatsConfigTable = _CLDhcpStatsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cLDhcpStatsConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpStatsConfigTable.setDescription("This table contains the configurable attributes for statistics of the DHCP servers, uniquely identified by IP address.When DHCP server is configured for an interface or WLAN, the stats table will automatically get populated.")
_CLDhcpStatsConfigEntry_Object = MibTableRow
cLDhcpStatsConfigEntry = _CLDhcpStatsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 2, 1, 1)
)
cLDhcpStatsConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-DHCP-MIB", "cLDhcpServerInetAddressType"),
    (0, "CISCO-LWAPP-DHCP-MIB", "cLDhcpServerInetAddress"),
)
if mibBuilder.loadTexts:
    cLDhcpStatsConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpStatsConfigEntry.setDescription("Each entry represents a DHCP server uniquely identified by the IP address. An entry gets added to the table on configuring a DHCP server IP address and deleted from the table when the address is deleted.")
_CLDhcpServerInetAddressType_Type = InetAddressType
_CLDhcpServerInetAddressType_Object = MibTableColumn
cLDhcpServerInetAddressType = _CLDhcpServerInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 2, 1, 1, 1),
    _CLDhcpServerInetAddressType_Type()
)
cLDhcpServerInetAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLDhcpServerInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpServerInetAddressType.setDescription("This object represents the type of IP address of the DHCP server.")
_CLDhcpServerInetAddress_Type = InetAddress
_CLDhcpServerInetAddress_Object = MibTableColumn
cLDhcpServerInetAddress = _CLDhcpServerInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 2, 1, 1, 2),
    _CLDhcpServerInetAddress_Type()
)
cLDhcpServerInetAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLDhcpServerInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpServerInetAddress.setDescription("This object represents the IP address of the DHCP server.")


class _CLDhcpClearStats_Type(TruthValue):
    """Custom type cLDhcpClearStats based on TruthValue"""
    defaultValue = 2


_CLDhcpClearStats_Type.__name__ = "TruthValue"
_CLDhcpClearStats_Object = MibTableColumn
cLDhcpClearStats = _CLDhcpClearStats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 2, 1, 1, 3),
    _CLDhcpClearStats_Type()
)
cLDhcpClearStats.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLDhcpClearStats.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpClearStats.setDescription("This object specifies if the statistics of the DHCP server represented by the unique IP address is cleared or not. A 'true' value clears the statistics of the DHCP server represented by the unique IP address. A 'false' value specifies that statistics of the DHCP server represented by the unique IP address is not cleared.")
_CLDhcpClearDiscontinuityTime_Type = TimeStamp
_CLDhcpClearDiscontinuityTime_Object = MibTableColumn
cLDhcpClearDiscontinuityTime = _CLDhcpClearDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 2, 1, 1, 4),
    _CLDhcpClearDiscontinuityTime_Type()
)
cLDhcpClearDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpClearDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpClearDiscontinuityTime.setDescription("This object represents the value of sysUpTime on the most recent occasion at which this particular DHCP server counter suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CiscoLwappDhcpStats_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpStats = _CiscoLwappDhcpStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3)
)
_CLDhcpStatsShowTable_Object = MibTable
cLDhcpStatsShowTable = _CLDhcpStatsShowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cLDhcpStatsShowTable.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpStatsShowTable.setDescription("This table contains various statistics of the DHCP servers, uniquely identified by IP address.When DHCP server is configured for an interface or WLAN, the stats table will automatically get populated.")
_CLDhcpStatsShowEntry_Object = MibTableRow
cLDhcpStatsShowEntry = _CLDhcpStatsShowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1)
)
cLDhcpStatsShowEntry.setIndexNames(
    (0, "CISCO-LWAPP-DHCP-MIB", "cLDhcpServerInetAddressType"),
    (0, "CISCO-LWAPP-DHCP-MIB", "cLDhcpServerInetAddress"),
)
if mibBuilder.loadTexts:
    cLDhcpStatsShowEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpStatsShowEntry.setDescription("Each entry represents a DHCP server uniquely identified by the IP address.")
_CLDhcpProxy_Type = TruthValue
_CLDhcpProxy_Object = MibTableColumn
cLDhcpProxy = _CLDhcpProxy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 1),
    _CLDhcpProxy_Type()
)
cLDhcpProxy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cLDhcpProxy.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpProxy.setDescription("This object specifies whether the proxy cLDhcpProxy is enabled or disabled. A 'true' value indicates that the cLDhcpProxy is enabled. A 'false' value indicates that the cLDhcpProxy is disabled .")
_CLDhcpDiscoverPackets_Type = Counter32
_CLDhcpDiscoverPackets_Object = MibTableColumn
cLDhcpDiscoverPackets = _CLDhcpDiscoverPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 2),
    _CLDhcpDiscoverPackets_Type()
)
cLDhcpDiscoverPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpDiscoverPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpDiscoverPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpDiscoverPackets.setDescription("This object represents the number of DHCP discover packets sent by the controller.")
_CLDhcpRequestPackets_Type = Counter32
_CLDhcpRequestPackets_Object = MibTableColumn
cLDhcpRequestPackets = _CLDhcpRequestPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 3),
    _CLDhcpRequestPackets_Type()
)
cLDhcpRequestPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpRequestPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpRequestPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpRequestPackets.setDescription("This object represents the number of DHCP request packets sent by the controller.")
_CLDhcpDeclinePackets_Type = Counter32
_CLDhcpDeclinePackets_Object = MibTableColumn
cLDhcpDeclinePackets = _CLDhcpDeclinePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 4),
    _CLDhcpDeclinePackets_Type()
)
cLDhcpDeclinePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpDeclinePackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpDeclinePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpDeclinePackets.setDescription("This object represents the number of DHCP decline packets received by the controller.")
_CLDhcpInformPackets_Type = Counter32
_CLDhcpInformPackets_Object = MibTableColumn
cLDhcpInformPackets = _CLDhcpInformPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 5),
    _CLDhcpInformPackets_Type()
)
cLDhcpInformPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpInformPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpInformPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpInformPackets.setDescription("This object represents the number of DHCP inform packets sent by the controller.")
_CLDhcpReleasePackets_Type = Counter32
_CLDhcpReleasePackets_Object = MibTableColumn
cLDhcpReleasePackets = _CLDhcpReleasePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 6),
    _CLDhcpReleasePackets_Type()
)
cLDhcpReleasePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpReleasePackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpReleasePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpReleasePackets.setDescription("This object represents the number of DHCP release packets sent by the controller.")
_CLDhcpReplyPackets_Type = Counter32
_CLDhcpReplyPackets_Object = MibTableColumn
cLDhcpReplyPackets = _CLDhcpReplyPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 7),
    _CLDhcpReplyPackets_Type()
)
cLDhcpReplyPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpReplyPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpReplyPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpReplyPackets.setDescription("This object represents the number of DHCP reply packets received by the controller.")
_CLDhcpOfferPackets_Type = Counter32
_CLDhcpOfferPackets_Object = MibTableColumn
cLDhcpOfferPackets = _CLDhcpOfferPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 8),
    _CLDhcpOfferPackets_Type()
)
cLDhcpOfferPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpOfferPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpOfferPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpOfferPackets.setDescription("This object represents the number of DHCP offer packets received by the controller.")
_CLDhcpAckPackets_Type = Counter32
_CLDhcpAckPackets_Object = MibTableColumn
cLDhcpAckPackets = _CLDhcpAckPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 9),
    _CLDhcpAckPackets_Type()
)
cLDhcpAckPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpAckPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpAckPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpAckPackets.setDescription("This object represents the number of Ack packets sent by the controller.")
_CLDhcpNakPackets_Type = Counter32
_CLDhcpNakPackets_Object = MibTableColumn
cLDhcpNakPackets = _CLDhcpNakPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 10),
    _CLDhcpNakPackets_Type()
)
cLDhcpNakPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpNakPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpNakPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpNakPackets.setDescription("This object represents the number of Nak packets sent by the controller.")
_CLDhcpTxFailures_Type = Counter32
_CLDhcpTxFailures_Object = MibTableColumn
cLDhcpTxFailures = _CLDhcpTxFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 11),
    _CLDhcpTxFailures_Type()
)
cLDhcpTxFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpTxFailures.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpTxFailures.setDescription("This object represents the number of transmission failures received by the controller.")
_CLDhcpLastResponseTime_Type = TimeStamp
_CLDhcpLastResponseTime_Object = MibTableColumn
cLDhcpLastResponseTime = _CLDhcpLastResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 12),
    _CLDhcpLastResponseTime_Type()
)
cLDhcpLastResponseTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpLastResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpLastResponseTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cLDhcpLastResponseTime.setDescription("This object represents the time at which the last DHCP response was received by the controller.")
_CLDhcpLastRequestTime_Type = TimeStamp
_CLDhcpLastRequestTime_Object = MibTableColumn
cLDhcpLastRequestTime = _CLDhcpLastRequestTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 13),
    _CLDhcpLastRequestTime_Type()
)
cLDhcpLastRequestTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpLastRequestTime.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpLastRequestTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cLDhcpLastRequestTime.setDescription("This object represents the time at which the last DHCP request was sent by the controller.")
_CLDhcpRxDiscoverPackets_Type = Counter32
_CLDhcpRxDiscoverPackets_Object = MibTableColumn
cLDhcpRxDiscoverPackets = _CLDhcpRxDiscoverPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 3, 1, 1, 14),
    _CLDhcpRxDiscoverPackets_Type()
)
cLDhcpRxDiscoverPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpRxDiscoverPackets.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpRxDiscoverPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpRxDiscoverPackets.setDescription("This object represents the number of DHCP discover packets received by the controller.")
_CiscoLwappDhcpScopeStats_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpScopeStats = _CiscoLwappDhcpScopeStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4)
)
_CLDhcpScopeStatsTable_Object = MibTable
cLDhcpScopeStatsTable = _CLDhcpScopeStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cLDhcpScopeStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeStatsTable.setDescription("This table contains various statistics of each scope for the DHCP Server.")
_CLDhcpScopeStatsEntry_Object = MibTableRow
cLDhcpScopeStatsEntry = _CLDhcpScopeStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1)
)
cLDhcpScopeStatsEntry.setIndexNames(
    (0, "CISCO-LWAPP-DHCP-MIB", "cLDhcpScopeIndex"),
)
if mibBuilder.loadTexts:
    cLDhcpScopeStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeStatsEntry.setDescription("Each entry represents the statistics of DHCP scope.")
_CLDhcpScopeIndex_Type = Unsigned32
_CLDhcpScopeIndex_Object = MibTableColumn
cLDhcpScopeIndex = _CLDhcpScopeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 1),
    _CLDhcpScopeIndex_Type()
)
cLDhcpScopeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLDhcpScopeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeIndex.setDescription("This object represents the DHCP scope identifier.")
_CLDhcpScopeAddressPoolUsage_Type = Unsigned32
_CLDhcpScopeAddressPoolUsage_Object = MibTableColumn
cLDhcpScopeAddressPoolUsage = _CLDhcpScopeAddressPoolUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 2),
    _CLDhcpScopeAddressPoolUsage_Type()
)
cLDhcpScopeAddressPoolUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeAddressPoolUsage.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeAddressPoolUsage.setUnits("Percent")
if mibBuilder.loadTexts:
    cLDhcpScopeAddressPoolUsage.setDescription("This object represents the address pool usage percentage of DHCP scope.")
_CLDhcpScopeName_Type = SnmpAdminString
_CLDhcpScopeName_Object = MibTableColumn
cLDhcpScopeName = _CLDhcpScopeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 3),
    _CLDhcpScopeName_Type()
)
cLDhcpScopeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeName.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeName.setDescription("This object represents the name of DHCP scope.")
_CLDhcpScopeAllocatedIP_Type = Counter32
_CLDhcpScopeAllocatedIP_Object = MibTableColumn
cLDhcpScopeAllocatedIP = _CLDhcpScopeAllocatedIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 4),
    _CLDhcpScopeAllocatedIP_Type()
)
cLDhcpScopeAllocatedIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeAllocatedIP.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeAllocatedIP.setDescription("This object represents the number of IP address allocated per DHCP pool.")
_CLDhcpScopeAvailableIP_Type = Counter32
_CLDhcpScopeAvailableIP_Object = MibTableColumn
cLDhcpScopeAvailableIP = _CLDhcpScopeAvailableIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 5),
    _CLDhcpScopeAvailableIP_Type()
)
cLDhcpScopeAvailableIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeAvailableIP.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeAvailableIP.setDescription("This object represents the number of IP address available per DHCP pool.")
_CLDhcpScopeDiscoverPkts_Type = Counter32
_CLDhcpScopeDiscoverPkts_Object = MibTableColumn
cLDhcpScopeDiscoverPkts = _CLDhcpScopeDiscoverPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 6),
    _CLDhcpScopeDiscoverPkts_Type()
)
cLDhcpScopeDiscoverPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeDiscoverPkts.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeDiscoverPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpScopeDiscoverPkts.setDescription("This object represents the number of DHCP discover packets received per DHCP pool.")
_CLDhcpScopeAckPkts_Type = Counter32
_CLDhcpScopeAckPkts_Object = MibTableColumn
cLDhcpScopeAckPkts = _CLDhcpScopeAckPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 7),
    _CLDhcpScopeAckPkts_Type()
)
cLDhcpScopeAckPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeAckPkts.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeAckPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpScopeAckPkts.setDescription("This object represents the number of Ack packets received. This excludes renewing and rebinding packets per DHCP pool.")
_CLDhcpScopeOfferPkts_Type = Counter32
_CLDhcpScopeOfferPkts_Object = MibTableColumn
cLDhcpScopeOfferPkts = _CLDhcpScopeOfferPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 8),
    _CLDhcpScopeOfferPkts_Type()
)
cLDhcpScopeOfferPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeOfferPkts.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeOfferPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpScopeOfferPkts.setDescription("This object represents the number of DHCP offer packets received per DHCP pool.")
_CLDhcpScopeTotalAckPkts_Type = Counter32
_CLDhcpScopeTotalAckPkts_Object = MibTableColumn
cLDhcpScopeTotalAckPkts = _CLDhcpScopeTotalAckPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 9),
    _CLDhcpScopeTotalAckPkts_Type()
)
cLDhcpScopeTotalAckPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeTotalAckPkts.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeTotalAckPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpScopeTotalAckPkts.setDescription("This object represents the total number of Ack packets received per DHCP pool.")
_CLDhcpScopeRequestPkts_Type = Counter32
_CLDhcpScopeRequestPkts_Object = MibTableColumn
cLDhcpScopeRequestPkts = _CLDhcpScopeRequestPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 10),
    _CLDhcpScopeRequestPkts_Type()
)
cLDhcpScopeRequestPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeRequestPkts.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeRequestPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpScopeRequestPkts.setDescription("This object represents the number of DHCP request packets received per DHCP pool.")
_CLDhcpScopeRequestGoodPkts_Type = Counter32
_CLDhcpScopeRequestGoodPkts_Object = MibTableColumn
cLDhcpScopeRequestGoodPkts = _CLDhcpScopeRequestGoodPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 4, 1, 1, 11),
    _CLDhcpScopeRequestGoodPkts_Type()
)
cLDhcpScopeRequestGoodPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpScopeRequestGoodPkts.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpScopeRequestGoodPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cLDhcpScopeRequestGoodPkts.setDescription("This object represents the number of DHCP request packets which have been handled successfully per DHCP pool.")
_CiscoLwappDhcpMIBNotifObjects_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpMIBNotifObjects = _CiscoLwappDhcpMIBNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 5)
)
_CLDhcpTrapSet_Type = TruthValue
_CLDhcpTrapSet_Object = MibScalar
cLDhcpTrapSet = _CLDhcpTrapSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 1, 5, 1),
    _CLDhcpTrapSet_Type()
)
cLDhcpTrapSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLDhcpTrapSet.setStatus("current")
if mibBuilder.loadTexts:
    cLDhcpTrapSet.setDescription("This object represents whether this trap is enabled or disabled. A value of 'true' indicates that DHCP trap is enabled A value of 'false' indicates that DHCP trap is disabled.")
_CiscoLwappDhcpMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpMIBConform = _CiscoLwappDhcpMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 2)
)
_CiscoLwappDhcpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpMIBCompliances = _CiscoLwappDhcpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 2, 1)
)
_CiscoLwappDhcpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappDhcpMIBGroups = _CiscoLwappDhcpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 2, 2)
)

# Managed Objects groups

ciscoLwappDhcpMIBConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 2, 2, 1)
)
ciscoLwappDhcpMIBConfigGroup.setObjects(
      *(("CISCO-LWAPP-DHCP-MIB", "cLDhcpClearAllStats"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpOpt82RemoteIdFormat"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpClearAllDiscontinuityTime"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpTimeout"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpOpt37RemoteIdFormat"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpClearStats"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpClearDiscontinuityTime"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpProxy"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpDiscoverPackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpRequestPackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpDeclinePackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpInformPackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpReleasePackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpReplyPackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpOfferPackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpAckPackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpNakPackets"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpTxFailures"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpLastResponseTime"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpLastRequestTime"))
)
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIBConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIBConfigGroup.setDescription("This collection of objects specifies the parameters for DHCP.")


# Notification objects

ciscoLwappDhcpScopeAddressExhaust = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 0, 1)
)
ciscoLwappDhcpScopeAddressExhaust.setObjects(
      *(("CISCO-LWAPP-DHCP-MIB", "cLDhcpScopeName"),
        ("CISCO-LWAPP-DHCP-MIB", "cLDhcpTrapSet"))
)
if mibBuilder.loadTexts:
    ciscoLwappDhcpScopeAddressExhaust.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappDhcpScopeAddressExhaust.setDescription("This notification will be sent whenever the DHCP Scope has no IP address available, with cLDhcpTrapSet set to true. When the clients released an IP address lately, this notification is sent with cLDhcpTrapSet set to false.")


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappDhcpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 792, 2, 1, 1)
)
ciscoLwappDhcpMIBCompliance.setObjects(
    ("CISCO-LWAPP-DHCP-MIB", "ciscoLwappDhcpMIBConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappDhcpMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappDhcpMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-DHCP-MIB",
    **{"ciscoLwappDhcpMIB": ciscoLwappDhcpMIB,
       "ciscoLwappDhcpMIBNotif": ciscoLwappDhcpMIBNotif,
       "ciscoLwappDhcpScopeAddressExhaust": ciscoLwappDhcpScopeAddressExhaust,
       "ciscoLwappDhcpMIBObjects": ciscoLwappDhcpMIBObjects,
       "ciscoLwappDhcpGlobalConfig": ciscoLwappDhcpGlobalConfig,
       "cLDhcpClearAllStats": cLDhcpClearAllStats,
       "cLDhcpOpt82RemoteIdFormat": cLDhcpOpt82RemoteIdFormat,
       "cLDhcpClearAllDiscontinuityTime": cLDhcpClearAllDiscontinuityTime,
       "cLDhcpTimeout": cLDhcpTimeout,
       "cLDhcpOpt37RemoteIdFormat": cLDhcpOpt37RemoteIdFormat,
       "ciscoLwappDhcpStatsConfig": ciscoLwappDhcpStatsConfig,
       "cLDhcpStatsConfigTable": cLDhcpStatsConfigTable,
       "cLDhcpStatsConfigEntry": cLDhcpStatsConfigEntry,
       "cLDhcpServerInetAddressType": cLDhcpServerInetAddressType,
       "cLDhcpServerInetAddress": cLDhcpServerInetAddress,
       "cLDhcpClearStats": cLDhcpClearStats,
       "cLDhcpClearDiscontinuityTime": cLDhcpClearDiscontinuityTime,
       "ciscoLwappDhcpStats": ciscoLwappDhcpStats,
       "cLDhcpStatsShowTable": cLDhcpStatsShowTable,
       "cLDhcpStatsShowEntry": cLDhcpStatsShowEntry,
       "cLDhcpProxy": cLDhcpProxy,
       "cLDhcpDiscoverPackets": cLDhcpDiscoverPackets,
       "cLDhcpRequestPackets": cLDhcpRequestPackets,
       "cLDhcpDeclinePackets": cLDhcpDeclinePackets,
       "cLDhcpInformPackets": cLDhcpInformPackets,
       "cLDhcpReleasePackets": cLDhcpReleasePackets,
       "cLDhcpReplyPackets": cLDhcpReplyPackets,
       "cLDhcpOfferPackets": cLDhcpOfferPackets,
       "cLDhcpAckPackets": cLDhcpAckPackets,
       "cLDhcpNakPackets": cLDhcpNakPackets,
       "cLDhcpTxFailures": cLDhcpTxFailures,
       "cLDhcpLastResponseTime": cLDhcpLastResponseTime,
       "cLDhcpLastRequestTime": cLDhcpLastRequestTime,
       "cLDhcpRxDiscoverPackets": cLDhcpRxDiscoverPackets,
       "ciscoLwappDhcpScopeStats": ciscoLwappDhcpScopeStats,
       "cLDhcpScopeStatsTable": cLDhcpScopeStatsTable,
       "cLDhcpScopeStatsEntry": cLDhcpScopeStatsEntry,
       "cLDhcpScopeIndex": cLDhcpScopeIndex,
       "cLDhcpScopeAddressPoolUsage": cLDhcpScopeAddressPoolUsage,
       "cLDhcpScopeName": cLDhcpScopeName,
       "cLDhcpScopeAllocatedIP": cLDhcpScopeAllocatedIP,
       "cLDhcpScopeAvailableIP": cLDhcpScopeAvailableIP,
       "cLDhcpScopeDiscoverPkts": cLDhcpScopeDiscoverPkts,
       "cLDhcpScopeAckPkts": cLDhcpScopeAckPkts,
       "cLDhcpScopeOfferPkts": cLDhcpScopeOfferPkts,
       "cLDhcpScopeTotalAckPkts": cLDhcpScopeTotalAckPkts,
       "cLDhcpScopeRequestPkts": cLDhcpScopeRequestPkts,
       "cLDhcpScopeRequestGoodPkts": cLDhcpScopeRequestGoodPkts,
       "ciscoLwappDhcpMIBNotifObjects": ciscoLwappDhcpMIBNotifObjects,
       "cLDhcpTrapSet": cLDhcpTrapSet,
       "ciscoLwappDhcpMIBConform": ciscoLwappDhcpMIBConform,
       "ciscoLwappDhcpMIBCompliances": ciscoLwappDhcpMIBCompliances,
       "ciscoLwappDhcpMIBCompliance": ciscoLwappDhcpMIBCompliance,
       "ciscoLwappDhcpMIBGroups": ciscoLwappDhcpMIBGroups,
       "ciscoLwappDhcpMIBConfigGroup": ciscoLwappDhcpMIBConfigGroup}
)
