# SNMP MIB module (CISCO-SWITCH-HARDWARE-CAPACITY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-HARDWARE-CAPACITY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:05 2026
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

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoInterfaceIndexList,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoInterfaceIndexList")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddressType,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSwitchHardwareCapacityMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663)
)
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIB.setRevisions(
        ("2016-08-17 00:00",
         "2014-09-16 00:00",
         "2014-01-24 00:00",
         "2013-05-08 00:00",
         "2010-11-22 00:00",
         "2008-07-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIB.setLastUpdated("201608170000Z")
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIB.setDescription("This MIB module defines the managed objects for hardware capacity of Cisco switching devices. The hardware capacity information covers the following but not limited to features: forwarding, rate-limiter ... The following terms are used throughout the MIB: CAM: Content Addressable Memory. TCAM: Ternary Content Addressable Memory. FIB: Forwarding Information Base. VPN: Virtual Private Network. QoS: Quality of Service. CPU rate-limiter: Mechanism to rate-limit or restrict undesired traffic to the CPU. MPLS: Multiprotocol Label Switching.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CshcInternalChannelType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("eobc", 1),
          ("ibc", 2))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value indicating the type of an internal channel. eobc - ethernet out-of-band channel. ibc - in-band channel."


# MIB Managed Objects in the order of their OIDs

_CiscoSwitchHardwareCapacityMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSwitchHardwareCapacityMIBNotifs = _CiscoSwitchHardwareCapacityMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 0)
)
_CiscoSwitchHardwareCapacityMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSwitchHardwareCapacityMIBObjects = _CiscoSwitchHardwareCapacityMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1)
)
_CshcForwarding_ObjectIdentity = ObjectIdentity
cshcForwarding = _CshcForwarding_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1)
)
_CshcL2Forwarding_ObjectIdentity = ObjectIdentity
cshcL2Forwarding = _CshcL2Forwarding_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1)
)
_CshcMacUsageTable_Object = MibTable
cshcMacUsageTable = _CshcMacUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cshcMacUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacUsageTable.setDescription("This table contains MAC table capacity for each switching engine, as specified by entPhysicalIndex in ENTITY-MIB, capable of providing this information.")
_CshcMacUsageEntry_Object = MibTableRow
cshcMacUsageEntry = _CshcMacUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1)
)
cshcMacUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cshcMacUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacUsageEntry.setDescription("Each row contains management information for MAC table hardware capacity on a switching engine.")
_CshcMacCollisions_Type = Counter32
_CshcMacCollisions_Object = MibTableColumn
cshcMacCollisions = _CshcMacCollisions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1, 1),
    _CshcMacCollisions_Type()
)
cshcMacCollisions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMacCollisions.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacCollisions.setDescription("This object indicates the number of Ethernet frames whose source MAC address the switching engine failed to learn while constructing its MAC table.")
_CshcMacUsed_Type = Unsigned32
_CshcMacUsed_Object = MibTableColumn
cshcMacUsed = _CshcMacUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1, 2),
    _CshcMacUsed_Type()
)
cshcMacUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMacUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacUsed.setDescription("This object indicates the number of MAC table entries that are currently in use for this switching engine.")
_CshcMacTotal_Type = Unsigned32
_CshcMacTotal_Object = MibTableColumn
cshcMacTotal = _CshcMacTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1, 3),
    _CshcMacTotal_Type()
)
cshcMacTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMacTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacTotal.setDescription("This object indicates the total number of MAC table entries available for this switching engine.")
_CshcMacMcast_Type = Unsigned32
_CshcMacMcast_Object = MibTableColumn
cshcMacMcast = _CshcMacMcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1, 4),
    _CshcMacMcast_Type()
)
cshcMacMcast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMacMcast.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacMcast.setDescription("This object indicates the total number of multicast MAC table entries on this switching engine.")
_CshcMacUcast_Type = Unsigned32
_CshcMacUcast_Object = MibTableColumn
cshcMacUcast = _CshcMacUcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1, 5),
    _CshcMacUcast_Type()
)
cshcMacUcast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMacUcast.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacUcast.setDescription("This object indicates the total number of unicast MAC table entries on this switching engine.")
_CshcMacLines_Type = Unsigned32
_CshcMacLines_Object = MibTableColumn
cshcMacLines = _CshcMacLines_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1, 6),
    _CshcMacLines_Type()
)
cshcMacLines.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMacLines.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacLines.setDescription("This object indicates the total number of MAC table lines on this switching engine. The MAC table is organized as multiple MAC entries per line.")
_CshcMacLinesFull_Type = Unsigned32
_CshcMacLinesFull_Object = MibTableColumn
cshcMacLinesFull = _CshcMacLinesFull_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 1, 1, 7),
    _CshcMacLinesFull_Type()
)
cshcMacLinesFull.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMacLinesFull.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacLinesFull.setDescription("This object indicates the total number of MAC table lines full on this switching engine. A line full means all the MAC entries on the line are occupied.")
_CshcVpnCamUsageTable_Object = MibTable
cshcVpnCamUsageTable = _CshcVpnCamUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cshcVpnCamUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcVpnCamUsageTable.setDescription("This table contains VPN CAM capacity for each entity, as specified by entPhysicalIndex in ENTITY-MIB, capable of providing this information.")
_CshcVpnCamUsageEntry_Object = MibTableRow
cshcVpnCamUsageEntry = _CshcVpnCamUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 2, 1)
)
cshcVpnCamUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cshcVpnCamUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcVpnCamUsageEntry.setDescription("Each row contains management information for VPN CAM hardware capacity on an entity.")
_CshcVpnCamUsed_Type = Unsigned32
_CshcVpnCamUsed_Object = MibTableColumn
cshcVpnCamUsed = _CshcVpnCamUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 2, 1, 1),
    _CshcVpnCamUsed_Type()
)
cshcVpnCamUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcVpnCamUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcVpnCamUsed.setDescription("This object indicates the number of VPN CAM entries that are currently in use.")
_CshcVpnCamTotal_Type = Unsigned32
_CshcVpnCamTotal_Object = MibTableColumn
cshcVpnCamTotal = _CshcVpnCamTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 1, 2, 1, 2),
    _CshcVpnCamTotal_Type()
)
cshcVpnCamTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcVpnCamTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcVpnCamTotal.setDescription("This object indicates the total number of VPN CAM entries.")
_CshcL3Forwarding_ObjectIdentity = ObjectIdentity
cshcL3Forwarding = _CshcL3Forwarding_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2)
)
_CshcFibTcamUsageTable_Object = MibTable
cshcFibTcamUsageTable = _CshcFibTcamUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cshcFibTcamUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcFibTcamUsageTable.setDescription("This table contains FIB TCAM capacity for each entity, as specified by entPhysicalIndex in ENTITY-MIB, capable of providing this information.")
_CshcFibTcamUsageEntry_Object = MibTableRow
cshcFibTcamUsageEntry = _CshcFibTcamUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1, 1)
)
cshcFibTcamUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cshcFibTcamUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcFibTcamUsageEntry.setDescription("Each row contains management information for FIB TCAM hardware capacity on an entity.")
_Cshc72bitsFibTcamUsed_Type = Unsigned32
_Cshc72bitsFibTcamUsed_Object = MibTableColumn
cshc72bitsFibTcamUsed = _Cshc72bitsFibTcamUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1, 1, 1),
    _Cshc72bitsFibTcamUsed_Type()
)
cshc72bitsFibTcamUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshc72bitsFibTcamUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshc72bitsFibTcamUsed.setDescription("This object indicates the number of 72 bits FIB TCAM entries that are currently in use.")
_Cshc72bitsFibTcamTotal_Type = Unsigned32
_Cshc72bitsFibTcamTotal_Object = MibTableColumn
cshc72bitsFibTcamTotal = _Cshc72bitsFibTcamTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1, 1, 2),
    _Cshc72bitsFibTcamTotal_Type()
)
cshc72bitsFibTcamTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshc72bitsFibTcamTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshc72bitsFibTcamTotal.setDescription("This object indicates the total number of 72 bits FIB TCAM entries available.")
_Cshc144bitsFibTcamUsed_Type = Unsigned32
_Cshc144bitsFibTcamUsed_Object = MibTableColumn
cshc144bitsFibTcamUsed = _Cshc144bitsFibTcamUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1, 1, 3),
    _Cshc144bitsFibTcamUsed_Type()
)
cshc144bitsFibTcamUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshc144bitsFibTcamUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshc144bitsFibTcamUsed.setDescription("This object indicates the number of 144 bits FIB TCAM entries that are currently in use.")
_Cshc144bitsFibTcamTotal_Type = Unsigned32
_Cshc144bitsFibTcamTotal_Object = MibTableColumn
cshc144bitsFibTcamTotal = _Cshc144bitsFibTcamTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1, 1, 4),
    _Cshc144bitsFibTcamTotal_Type()
)
cshc144bitsFibTcamTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshc144bitsFibTcamTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshc144bitsFibTcamTotal.setDescription("This object indicates the total number of 144 bits FIB TCAM entries available.")
_Cshc288bitsFibTcamUsed_Type = Unsigned32
_Cshc288bitsFibTcamUsed_Object = MibTableColumn
cshc288bitsFibTcamUsed = _Cshc288bitsFibTcamUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1, 1, 5),
    _Cshc288bitsFibTcamUsed_Type()
)
cshc288bitsFibTcamUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshc288bitsFibTcamUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshc288bitsFibTcamUsed.setDescription("This object indicates the number of 288 bits FIB TCAM entries that are currently in use.")
_Cshc288bitsFibTcamTotal_Type = Unsigned32
_Cshc288bitsFibTcamTotal_Object = MibTableColumn
cshc288bitsFibTcamTotal = _Cshc288bitsFibTcamTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 1, 1, 6),
    _Cshc288bitsFibTcamTotal_Type()
)
cshc288bitsFibTcamTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshc288bitsFibTcamTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshc288bitsFibTcamTotal.setDescription("This object indicates the total number of 288 bits FIB TCAM entries available.")
_CshcProtocolFibTcamUsageTable_Object = MibTable
cshcProtocolFibTcamUsageTable = _CshcProtocolFibTcamUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageTable.setDescription("This table contains FIB TCAM usage per specified Layer 3 protocol on an entity capable of providing this information.")
_CshcProtocolFibTcamUsageEntry_Object = MibTableRow
cshcProtocolFibTcamUsageEntry = _CshcProtocolFibTcamUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2, 1)
)
cshcProtocolFibTcamUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamProtocol"),
)
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageEntry.setDescription("Each row contains management information for FIB TCAM usage for the specific Layer 3 protocol on an entity as specified by the entPhysicalIndex in ENTITY-MIB.")


class _CshcProtocolFibTcamProtocol_Type(Integer32):
    """Custom type cshcProtocolFibTcamProtocol based on Integer32"""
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
              10,
              11,
              12,
              13,
              14)
        )
    )
    namedValues = NamedValues(
        *(("ipv4", 1),
          ("mpls", 2),
          ("eom", 3),
          ("ipv6", 4),
          ("ipv4Multicast", 5),
          ("ipv6Multicast", 6),
          ("l2VpnPeer", 7),
          ("l2VpnIpv4Multicast", 8),
          ("l2VpnIpv6Multicast", 9),
          ("fcoe", 10),
          ("mplsVpn", 11),
          ("fcMpls", 12),
          ("ipv6LocalLink", 13),
          ("allProtocols", 14))
    )


_CshcProtocolFibTcamProtocol_Type.__name__ = "Integer32"
_CshcProtocolFibTcamProtocol_Object = MibTableColumn
cshcProtocolFibTcamProtocol = _CshcProtocolFibTcamProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2, 1, 1),
    _CshcProtocolFibTcamProtocol_Type()
)
cshcProtocolFibTcamProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamProtocol.setDescription("This object indicates the Layer 3 protocol utilizing FIB TCAM resource. 'ipv4' - indicates Internet Protocol version 4. 'mpls' - indicates Multiprotocol Label Switching. 'eom' - indicates Ethernet over MPLS. 'ipv6' - indicates Internet Protocol version 6. 'ipv4Multicast' - indicates Internet Protocol version 4 for multicast traffic. 'ipv6Multicast' - indicates Internet Protocol version 6 for multicast traffic. 'l2VpnPeer' - indicates Layer 2 VPN Peer traffic. 'l2VpnIpv4Multicast' - indicates Internet Protocol version 4 for multicast traffic on Layer 2 VPN. 'l2VpnIpv6Multicast' - indicates Internet Protocol version 6 for multicast traffic on Layer 2 VPN. 'fcoe' - indicates Fibre Channel over Ethernet. 'mplsVpn' - indicates MPLS Layer 3 VPN aggregate labels. 'fcMpls' - indicates Fibre Channel over MPLS tunnels. 'ipv6LocalLink' - indicates Internet Protocol version 6 Local Link. 'allProtocols' - indicates all protocols within the entPhysicalIndex.")
_CshcProtocolFibTcamUsed_Type = Unsigned32
_CshcProtocolFibTcamUsed_Object = MibTableColumn
cshcProtocolFibTcamUsed = _CshcProtocolFibTcamUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2, 1, 2),
    _CshcProtocolFibTcamUsed_Type()
)
cshcProtocolFibTcamUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsed.setDescription("This object indicates the number of FIB TCAM entries that are currently in use for the protocol denoted by cshcProtocolFibTcamProtocol.")
_CshcProtocolFibTcamTotal_Type = Unsigned32
_CshcProtocolFibTcamTotal_Object = MibTableColumn
cshcProtocolFibTcamTotal = _CshcProtocolFibTcamTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2, 1, 3),
    _CshcProtocolFibTcamTotal_Type()
)
cshcProtocolFibTcamTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamTotal.setDescription("This object indicates the total number of FIB TCAM entries are currently allocated for the protocol denoted by cshcProtocolFibTcamProtocol. A value of zero indicates that the total number of FIB TCAM for the protocol denoted by cshcProtocolFibTcamProtocol is not available.")
_CshcProtocolFibTcamLogicalUsed_Type = Unsigned32
_CshcProtocolFibTcamLogicalUsed_Object = MibTableColumn
cshcProtocolFibTcamLogicalUsed = _CshcProtocolFibTcamLogicalUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2, 1, 4),
    _CshcProtocolFibTcamLogicalUsed_Type()
)
cshcProtocolFibTcamLogicalUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamLogicalUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamLogicalUsed.setDescription("This object indicates the number of logical FIB TCAM entries that are currently in use for the protocol denoted by cshcProtocolFibTcamProtocol.")
_CshcProtocolFibTcamLogicalTotal_Type = Unsigned32
_CshcProtocolFibTcamLogicalTotal_Object = MibTableColumn
cshcProtocolFibTcamLogicalTotal = _CshcProtocolFibTcamLogicalTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2, 1, 5),
    _CshcProtocolFibTcamLogicalTotal_Type()
)
cshcProtocolFibTcamLogicalTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamLogicalTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamLogicalTotal.setDescription("This object indicates the total number of logical FIB TCAM entries that are currently allocated for the protocol denoted by cshcProtocolFibTcamProtocol. A value of zero indicates that the total number of logical FIB TCAM for the protocol denoted by cshcProtocolFibTcamProtocol is not available.")


class _CshcProtocolFibTcamWidthType_Type(Integer32):
    """Custom type cshcProtocolFibTcamWidthType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("singleWidth", 1),
          ("doubleWidth", 2),
          ("quadWidth", 3))
    )


_CshcProtocolFibTcamWidthType_Type.__name__ = "Integer32"
_CshcProtocolFibTcamWidthType_Object = MibTableColumn
cshcProtocolFibTcamWidthType = _CshcProtocolFibTcamWidthType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 2, 1, 6),
    _CshcProtocolFibTcamWidthType_Type()
)
cshcProtocolFibTcamWidthType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamWidthType.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamWidthType.setDescription("This object indicates the entry width type for the protocol denoted by cshcProtocolFibTcamProtocol. 'singleWidth' - indicates each logical entry is using one physical entry. 'doubleWidth' - indicates each logical entry is using two physical entries. 'quadWidth' - indicates each logical entry is using four physical entries.")
_CshcAdjacencyUsageTable_Object = MibTable
cshcAdjacencyUsageTable = _CshcAdjacencyUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cshcAdjacencyUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyUsageTable.setDescription("This table contains adjacency capacity for each entity capable of providing this information.")
_CshcAdjacencyUsageEntry_Object = MibTableRow
cshcAdjacencyUsageEntry = _CshcAdjacencyUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 3, 1)
)
cshcAdjacencyUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cshcAdjacencyUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyUsageEntry.setDescription("Each row contains management information for adjacency hardware capacity on an entity, as specified by entPhysicalIndex in ENTITY-MIB.")
_CshcAdjacencyUsed_Type = Unsigned32
_CshcAdjacencyUsed_Object = MibTableColumn
cshcAdjacencyUsed = _CshcAdjacencyUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 3, 1, 1),
    _CshcAdjacencyUsed_Type()
)
cshcAdjacencyUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcAdjacencyUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyUsed.setDescription("This object indicates the number of adjacency entries that are currently in use.")
_CshcAdjacencyTotal_Type = Unsigned32
_CshcAdjacencyTotal_Object = MibTableColumn
cshcAdjacencyTotal = _CshcAdjacencyTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 3, 1, 2),
    _CshcAdjacencyTotal_Type()
)
cshcAdjacencyTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcAdjacencyTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyTotal.setDescription("This object indicates the total number of adjacency entries available.")
_CshcForwardingLoadTable_Object = MibTable
cshcForwardingLoadTable = _CshcForwardingLoadTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cshcForwardingLoadTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingLoadTable.setDescription("This table contains Layer 3 forwarding load information for each switching engine capable of providing this information.")
_CshcForwardingLoadEntry_Object = MibTableRow
cshcForwardingLoadEntry = _CshcForwardingLoadEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 4, 1)
)
cshcForwardingLoadEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cshcForwardingLoadEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingLoadEntry.setDescription("Each row contains management information of Layer 3 forwarding load on a switching engine, as specified by entPhysicalIndex in ENTITY-MIB.")
_CshcForwardingLoadPktRate_Type = CounterBasedGauge64
_CshcForwardingLoadPktRate_Object = MibTableColumn
cshcForwardingLoadPktRate = _CshcForwardingLoadPktRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 4, 1, 1),
    _CshcForwardingLoadPktRate_Type()
)
cshcForwardingLoadPktRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktRate.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktRate.setUnits("pps")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktRate.setDescription("This object indicates the forwarding rate of Layer 3 packets.")
_CshcForwardingLoadPktPeakRate_Type = CounterBasedGauge64
_CshcForwardingLoadPktPeakRate_Object = MibTableColumn
cshcForwardingLoadPktPeakRate = _CshcForwardingLoadPktPeakRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 4, 1, 2),
    _CshcForwardingLoadPktPeakRate_Type()
)
cshcForwardingLoadPktPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktPeakRate.setUnits("pps")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktPeakRate.setDescription("This object indicates the peak forwarding rate of Layer 3 packets.")
_CshcForwardingLoadPktPeakTime_Type = DateAndTime
_CshcForwardingLoadPktPeakTime_Object = MibTableColumn
cshcForwardingLoadPktPeakTime = _CshcForwardingLoadPktPeakTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 4, 1, 3),
    _CshcForwardingLoadPktPeakTime_Type()
)
cshcForwardingLoadPktPeakTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktPeakTime.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingLoadPktPeakTime.setDescription("This object describes the time when the peak forwarding rate of Layer 3 packets denoted by cshcForwardingLoadPktPeakRate occurs. This object will contain 0-1-1,00:00:00.0 if the peak time information is not available.")
_CshcAdjacencyResourceUsageTable_Object = MibTable
cshcAdjacencyResourceUsageTable = _CshcAdjacencyResourceUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsageTable.setDescription("This table contains adjacency capacity per resource type and its usage for each entity capable of providing this information.")
_CshcAdjacencyResourceUsageEntry_Object = MibTableRow
cshcAdjacencyResourceUsageEntry = _CshcAdjacencyResourceUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 5, 1)
)
cshcAdjacencyResourceUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyResourceIndex"),
)
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsageEntry.setDescription("Each row contains the management information for a particular adjacency resource and switch engine, as specified by entPhysicalIndex in ENTITY-MIB.")
_CshcAdjacencyResourceIndex_Type = Unsigned32
_CshcAdjacencyResourceIndex_Object = MibTableColumn
cshcAdjacencyResourceIndex = _CshcAdjacencyResourceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 5, 1, 1),
    _CshcAdjacencyResourceIndex_Type()
)
cshcAdjacencyResourceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceIndex.setDescription("This object indicates a unique value that identifies an adjacency resource.")
_CshcAdjacencyResourceDescr_Type = SnmpAdminString
_CshcAdjacencyResourceDescr_Object = MibTableColumn
cshcAdjacencyResourceDescr = _CshcAdjacencyResourceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 5, 1, 2),
    _CshcAdjacencyResourceDescr_Type()
)
cshcAdjacencyResourceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceDescr.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceDescr.setDescription("This object indicates a description of the adjacency resource.")
_CshcAdjacencyResourceUsed_Type = Unsigned32
_CshcAdjacencyResourceUsed_Object = MibTableColumn
cshcAdjacencyResourceUsed = _CshcAdjacencyResourceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 5, 1, 3),
    _CshcAdjacencyResourceUsed_Type()
)
cshcAdjacencyResourceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsed.setDescription("This object indicates the number of adjacency entries that are currently in use.")
_CshcAdjacencyResourceTotal_Type = Unsigned32
_CshcAdjacencyResourceTotal_Object = MibTableColumn
cshcAdjacencyResourceTotal = _CshcAdjacencyResourceTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 5, 1, 4),
    _CshcAdjacencyResourceTotal_Type()
)
cshcAdjacencyResourceTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceTotal.setDescription("This object indicates the total number of adjacency entries available.")
_CshcMetResourceUsageTable_Object = MibTable
cshcMetResourceUsageTable = _CshcMetResourceUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cshcMetResourceUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceUsageTable.setDescription("This table contains information regarding Multicast Expansion Table (MET) resource usage and utilization for a switching engine capable of providing this information.")
_CshcMetResourceUsageEntry_Object = MibTableRow
cshcMetResourceUsageEntry = _CshcMetResourceUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 6, 1)
)
cshcMetResourceUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMetResourceIndex"),
)
if mibBuilder.loadTexts:
    cshcMetResourceUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceUsageEntry.setDescription("Each row contains information of the usage and utilization for a particular MET resource and switching engine, as specified by entPhysicalIndex in ENTITY-MIB.")
_CshcMetResourceIndex_Type = Unsigned32
_CshcMetResourceIndex_Object = MibTableColumn
cshcMetResourceIndex = _CshcMetResourceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 6, 1, 1),
    _CshcMetResourceIndex_Type()
)
cshcMetResourceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcMetResourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceIndex.setDescription("An arbitrary positive integer value that uniquely identifies a Met resource.")
_CshcMetResourceDescr_Type = SnmpAdminString
_CshcMetResourceDescr_Object = MibTableColumn
cshcMetResourceDescr = _CshcMetResourceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 6, 1, 2),
    _CshcMetResourceDescr_Type()
)
cshcMetResourceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMetResourceDescr.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceDescr.setDescription("This object indicates a description of the MET resource.")
_CshcMetResourceUsed_Type = Gauge32
_CshcMetResourceUsed_Object = MibTableColumn
cshcMetResourceUsed = _CshcMetResourceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 6, 1, 3),
    _CshcMetResourceUsed_Type()
)
cshcMetResourceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMetResourceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceUsed.setDescription("This object indicates the number of MET entries used by this MET resource.")
_CshcMetResourceTotal_Type = Gauge32
_CshcMetResourceTotal_Object = MibTableColumn
cshcMetResourceTotal = _CshcMetResourceTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 6, 1, 4),
    _CshcMetResourceTotal_Type()
)
cshcMetResourceTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMetResourceTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceTotal.setDescription("This object indicates the total number of MET entries available for this MET resource.")


class _CshcMetResourceMcastGrp_Type(Integer32):
    """Custom type cshcMetResourceMcastGrp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CshcMetResourceMcastGrp_Type.__name__ = "Integer32"
_CshcMetResourceMcastGrp_Object = MibTableColumn
cshcMetResourceMcastGrp = _CshcMetResourceMcastGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 6, 1, 5),
    _CshcMetResourceMcastGrp_Type()
)
cshcMetResourceMcastGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcMetResourceMcastGrp.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceMcastGrp.setDescription("This object indicates the number of the multicast group for this MET resource. A value of -1 indicates that this object is not applicable on this MET feature.")
_CshcForwardingResourceTable_Object = MibTable
cshcForwardingResourceTable = _CshcForwardingResourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cshcForwardingResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingResourceTable.setDescription("This table contains information regarding forwarding resource for each entity capable of providing this information.")
_CshcForwardingResourceEntry_Object = MibTableRow
cshcForwardingResourceEntry = _CshcForwardingResourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 7, 1)
)
cshcForwardingResourceEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingResourceIndex"),
)
if mibBuilder.loadTexts:
    cshcForwardingResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingResourceEntry.setDescription("Each row contains information for a particular forwarding table resource on an entity, as specified by entPhysicalIndex in ENTITY-MIB.")


class _CshcForwardingResourceIndex_Type(Unsigned32):
    """Custom type cshcForwardingResourceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CshcForwardingResourceIndex_Type.__name__ = "Unsigned32"
_CshcForwardingResourceIndex_Object = MibTableColumn
cshcForwardingResourceIndex = _CshcForwardingResourceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 7, 1, 1),
    _CshcForwardingResourceIndex_Type()
)
cshcForwardingResourceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcForwardingResourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingResourceIndex.setDescription("An arbitrary positive integer value that uniquely identifies a forwarding table resource.")
_CshcForwardingResourceDescr_Type = SnmpAdminString
_CshcForwardingResourceDescr_Object = MibTableColumn
cshcForwardingResourceDescr = _CshcForwardingResourceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 7, 1, 2),
    _CshcForwardingResourceDescr_Type()
)
cshcForwardingResourceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcForwardingResourceDescr.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingResourceDescr.setDescription("This object indicates the description of a forwarding table resource.")
_CshcForwardingResourceValue_Type = Unsigned32
_CshcForwardingResourceValue_Object = MibTableColumn
cshcForwardingResourceValue = _CshcForwardingResourceValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 1, 2, 7, 1, 3),
    _CshcForwardingResourceValue_Type()
)
cshcForwardingResourceValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcForwardingResourceValue.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingResourceValue.setDescription("This object indicates the value of a forwarding table resource.")
_CshcInterface_ObjectIdentity = ObjectIdentity
cshcInterface = _CshcInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2)
)
_CshcModuleInterfaceDropsTable_Object = MibTable
cshcModuleInterfaceDropsTable = _CshcModuleInterfaceDropsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cshcModuleInterfaceDropsTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcModuleInterfaceDropsTable.setDescription("This table contains interface drops information on each module capable of providing this information.")
_CshcModuleInterfaceDropsEntry_Object = MibTableRow
cshcModuleInterfaceDropsEntry = _CshcModuleInterfaceDropsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1, 1)
)
cshcModuleInterfaceDropsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cshcModuleInterfaceDropsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcModuleInterfaceDropsEntry.setDescription("Each row contains management information for dropped traffic on a specific module, identified by the entPhysicalIndex in ENTITY-MIB, and capable of providing this information.")
_CshcModTxTotalDroppedPackets_Type = Counter64
_CshcModTxTotalDroppedPackets_Object = MibTableColumn
cshcModTxTotalDroppedPackets = _CshcModTxTotalDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1, 1, 1),
    _CshcModTxTotalDroppedPackets_Type()
)
cshcModTxTotalDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcModTxTotalDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cshcModTxTotalDroppedPackets.setDescription("This object indicates the total dropped outbound packets on all physical interfaces of this module.")
_CshcModRxTotalDroppedPackets_Type = Counter64
_CshcModRxTotalDroppedPackets_Object = MibTableColumn
cshcModRxTotalDroppedPackets = _CshcModRxTotalDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1, 1, 2),
    _CshcModRxTotalDroppedPackets_Type()
)
cshcModRxTotalDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcModRxTotalDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cshcModRxTotalDroppedPackets.setDescription("This object indicates the total dropped inbound packets on all physical interfaces of this module.")
_CshcModTxTopDropPort_Type = InterfaceIndexOrZero
_CshcModTxTopDropPort_Object = MibTableColumn
cshcModTxTopDropPort = _CshcModTxTopDropPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1, 1, 3),
    _CshcModTxTopDropPort_Type()
)
cshcModTxTopDropPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcModTxTopDropPort.setStatus("current")
if mibBuilder.loadTexts:
    cshcModTxTopDropPort.setDescription("This object indicates the ifIndex value of the interface that has the largest number of total dropped outbound packets among all the physical interfaces on this module. If there were no dropped outbound packets on any physical interfaces of this module, this object has the value 0. If there are multiple physical interfaces of this module having the same largest number of total dropped outbound packets, the ifIndex of the first such interfaces will be assigned to this object.")
_CshcModRxTopDropPort_Type = InterfaceIndexOrZero
_CshcModRxTopDropPort_Object = MibTableColumn
cshcModRxTopDropPort = _CshcModRxTopDropPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1, 1, 4),
    _CshcModRxTopDropPort_Type()
)
cshcModRxTopDropPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcModRxTopDropPort.setStatus("current")
if mibBuilder.loadTexts:
    cshcModRxTopDropPort.setDescription("This object indicates the ifIndex value of the interface that has the largest number of total dropped inbound packets among all the physical interfaces of this module. If there were no dropped inbound packets on any physical interfaces of this module, this object has the value 0. If there are multiple physical interfaces of this module having the same largest number of total dropped inbound packets, the ifIndex of the first such interfaces will be assigned to this object.")
_CshcModTxTopDropIfIndexList_Type = CiscoInterfaceIndexList
_CshcModTxTopDropIfIndexList_Object = MibTableColumn
cshcModTxTopDropIfIndexList = _CshcModTxTopDropIfIndexList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1, 1, 5),
    _CshcModTxTopDropIfIndexList_Type()
)
cshcModTxTopDropIfIndexList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcModTxTopDropIfIndexList.setStatus("current")
if mibBuilder.loadTexts:
    cshcModTxTopDropIfIndexList.setDescription("This object indicates the ifIndex values of the list of interfaces that have the largest number of total dropped outbound packets among all the physical interfaces of this module.")
_CshcModRxTopDropIfIndexList_Type = CiscoInterfaceIndexList
_CshcModRxTopDropIfIndexList_Object = MibTableColumn
cshcModRxTopDropIfIndexList = _CshcModRxTopDropIfIndexList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 1, 1, 6),
    _CshcModRxTopDropIfIndexList_Type()
)
cshcModRxTopDropIfIndexList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcModRxTopDropIfIndexList.setStatus("current")
if mibBuilder.loadTexts:
    cshcModRxTopDropIfIndexList.setDescription("This object indicates the ifIndex values of the list of interfaces that have the largest number of total dropped inbound packets among all the physical interfaces of this module.")
_CshcInterfaceBufferTable_Object = MibTable
cshcInterfaceBufferTable = _CshcInterfaceBufferTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cshcInterfaceBufferTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcInterfaceBufferTable.setDescription("This table contains buffer capacity information for each physical interface capable of providing this information.")
_CshcInterfaceBufferEntry_Object = MibTableRow
cshcInterfaceBufferEntry = _CshcInterfaceBufferEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 2, 1)
)
cshcInterfaceBufferEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cshcInterfaceBufferEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcInterfaceBufferEntry.setDescription("Each row contains buffer capacity information for a specific physical interface capable of providing this information.")
_CshcInterfaceTransmitBufferSize_Type = Unsigned32
_CshcInterfaceTransmitBufferSize_Object = MibTableColumn
cshcInterfaceTransmitBufferSize = _CshcInterfaceTransmitBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 2, 1, 1),
    _CshcInterfaceTransmitBufferSize_Type()
)
cshcInterfaceTransmitBufferSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcInterfaceTransmitBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    cshcInterfaceTransmitBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cshcInterfaceTransmitBufferSize.setDescription("The aggregate buffer size of all the transmit queues on this interface.")
_CshcInterfaceReceiveBufferSize_Type = Unsigned32
_CshcInterfaceReceiveBufferSize_Object = MibTableColumn
cshcInterfaceReceiveBufferSize = _CshcInterfaceReceiveBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 2, 1, 2),
    _CshcInterfaceReceiveBufferSize_Type()
)
cshcInterfaceReceiveBufferSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcInterfaceReceiveBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    cshcInterfaceReceiveBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cshcInterfaceReceiveBufferSize.setDescription("The aggregate buffer size of all the receive queues on this interface.")
_CshcInternalChannelTable_Object = MibTable
cshcInternalChannelTable = _CshcInternalChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cshcInternalChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcInternalChannelTable.setDescription("This table contains information for each internal channel interface on each physical entity, such as a module, capable of providing this information.")
_CshcInternalChannelEntry_Object = MibTableRow
cshcInternalChannelEntry = _CshcInternalChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1)
)
cshcInternalChannelEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIntlChnlType"),
)
if mibBuilder.loadTexts:
    cshcInternalChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcInternalChannelEntry.setDescription("Each row contains management information for an internal channel interface of a specific type on a specific physical entity, such as a module, identified by the entPhysicalIndex in ENTITY-MIB, and capable of providing this information.")
_CshcIntlChnlType_Type = CshcInternalChannelType
_CshcIntlChnlType_Object = MibTableColumn
cshcIntlChnlType = _CshcIntlChnlType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1, 1),
    _CshcIntlChnlType_Type()
)
cshcIntlChnlType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcIntlChnlType.setStatus("current")
if mibBuilder.loadTexts:
    cshcIntlChnlType.setDescription("The type of this internal channel.")
_CshcIntlChnlRxPacketRate_Type = CounterBasedGauge64
_CshcIntlChnlRxPacketRate_Object = MibTableColumn
cshcIntlChnlRxPacketRate = _CshcIntlChnlRxPacketRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1, 2),
    _CshcIntlChnlRxPacketRate_Type()
)
cshcIntlChnlRxPacketRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIntlChnlRxPacketRate.setStatus("current")
if mibBuilder.loadTexts:
    cshcIntlChnlRxPacketRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    cshcIntlChnlRxPacketRate.setDescription("Five minute exponentially-decayed moving average of inbound packet rate for this channel.")
_CshcIntlChnlRxTotalPackets_Type = Counter64
_CshcIntlChnlRxTotalPackets_Object = MibTableColumn
cshcIntlChnlRxTotalPackets = _CshcIntlChnlRxTotalPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1, 3),
    _CshcIntlChnlRxTotalPackets_Type()
)
cshcIntlChnlRxTotalPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIntlChnlRxTotalPackets.setStatus("current")
if mibBuilder.loadTexts:
    cshcIntlChnlRxTotalPackets.setDescription("The total number of the inbound packets accounted for this channel.")
_CshcIntlChnlRxDroppedPackets_Type = Counter64
_CshcIntlChnlRxDroppedPackets_Object = MibTableColumn
cshcIntlChnlRxDroppedPackets = _CshcIntlChnlRxDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1, 4),
    _CshcIntlChnlRxDroppedPackets_Type()
)
cshcIntlChnlRxDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIntlChnlRxDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cshcIntlChnlRxDroppedPackets.setDescription("The number of dropped inbound packets for this channel.")
_CshcIntlChnlTxPacketRate_Type = CounterBasedGauge64
_CshcIntlChnlTxPacketRate_Object = MibTableColumn
cshcIntlChnlTxPacketRate = _CshcIntlChnlTxPacketRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1, 5),
    _CshcIntlChnlTxPacketRate_Type()
)
cshcIntlChnlTxPacketRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIntlChnlTxPacketRate.setStatus("current")
if mibBuilder.loadTexts:
    cshcIntlChnlTxPacketRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    cshcIntlChnlTxPacketRate.setDescription("Five minute exponentially-decayed moving average of outbound packet rate for this channel.")
_CshcIntlChnlTxTotalPackets_Type = Counter64
_CshcIntlChnlTxTotalPackets_Object = MibTableColumn
cshcIntlChnlTxTotalPackets = _CshcIntlChnlTxTotalPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1, 6),
    _CshcIntlChnlTxTotalPackets_Type()
)
cshcIntlChnlTxTotalPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIntlChnlTxTotalPackets.setStatus("current")
if mibBuilder.loadTexts:
    cshcIntlChnlTxTotalPackets.setDescription("The total number of the outbound packets accounted for this channel.")
_CshcIntlChnlTxDroppedPackets_Type = Counter64
_CshcIntlChnlTxDroppedPackets_Object = MibTableColumn
cshcIntlChnlTxDroppedPackets = _CshcIntlChnlTxDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 2, 3, 1, 7),
    _CshcIntlChnlTxDroppedPackets_Type()
)
cshcIntlChnlTxDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIntlChnlTxDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cshcIntlChnlTxDroppedPackets.setDescription("The number of dropped outbound packets for this channel.")
_CshcCPURateLimiterResources_ObjectIdentity = ObjectIdentity
cshcCPURateLimiterResources = _CshcCPURateLimiterResources_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 3)
)
_CshcCPURateLimiterResourcesTable_Object = MibTable
cshcCPURateLimiterResourcesTable = _CshcCPURateLimiterResourcesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cshcCPURateLimiterResourcesTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcCPURateLimiterResourcesTable.setDescription("This table contains information regarding CPU rate limiters resources.")
_CshcCPURateLimiterResourcesEntry_Object = MibTableRow
cshcCPURateLimiterResourcesEntry = _CshcCPURateLimiterResourcesEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 3, 1, 1)
)
cshcCPURateLimiterResourcesEntry.setIndexNames(
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterNetworkLayer"),
)
if mibBuilder.loadTexts:
    cshcCPURateLimiterResourcesEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcCPURateLimiterResourcesEntry.setDescription("Each row contains management information of CPU rate limiter resources for a managed network layer.")


class _CshcCPURateLimiterNetworkLayer_Type(Integer32):
    """Custom type cshcCPURateLimiterNetworkLayer based on Integer32"""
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
        *(("layer2", 1),
          ("layer3", 2),
          ("layer2Input", 3),
          ("layer2Output", 4))
    )


_CshcCPURateLimiterNetworkLayer_Type.__name__ = "Integer32"
_CshcCPURateLimiterNetworkLayer_Object = MibTableColumn
cshcCPURateLimiterNetworkLayer = _CshcCPURateLimiterNetworkLayer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 3, 1, 1, 1),
    _CshcCPURateLimiterNetworkLayer_Type()
)
cshcCPURateLimiterNetworkLayer.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcCPURateLimiterNetworkLayer.setStatus("current")
if mibBuilder.loadTexts:
    cshcCPURateLimiterNetworkLayer.setDescription("This object indicates the network layer for which the CPU rate limiters are applied. 'layer2' - Layer 2. 'layer3' - Layer 3. 'layer2Input' - Ingress Layer 2. Applicable for devices which support CPU rate limiters on the Ingress Layer 2 traffic. 'layer2Output' - Egress Layer 2. Applicable for devices which support CPU rate limiters on the Egress Layer 2 traffic.")
_CshcCPURateLimiterTotal_Type = Unsigned32
_CshcCPURateLimiterTotal_Object = MibTableColumn
cshcCPURateLimiterTotal = _CshcCPURateLimiterTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 3, 1, 1, 2),
    _CshcCPURateLimiterTotal_Type()
)
cshcCPURateLimiterTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcCPURateLimiterTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcCPURateLimiterTotal.setDescription("This object indicates the total number of CPU rate limiters avaiable.")
_CshcCPURateLimiterUsed_Type = Unsigned32
_CshcCPURateLimiterUsed_Object = MibTableColumn
cshcCPURateLimiterUsed = _CshcCPURateLimiterUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 3, 1, 1, 3),
    _CshcCPURateLimiterUsed_Type()
)
cshcCPURateLimiterUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcCPURateLimiterUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcCPURateLimiterUsed.setDescription("This object indicates the number of CPU rate limiters that is currently in use.")
_CshcCPURateLimiterReserved_Type = Unsigned32
_CshcCPURateLimiterReserved_Object = MibTableColumn
cshcCPURateLimiterReserved = _CshcCPURateLimiterReserved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 3, 1, 1, 4),
    _CshcCPURateLimiterReserved_Type()
)
cshcCPURateLimiterReserved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcCPURateLimiterReserved.setStatus("current")
if mibBuilder.loadTexts:
    cshcCPURateLimiterReserved.setDescription("This object indicates the number of CPU rate limiters which is reserved by the switching device.")
_CshcIcamResources_ObjectIdentity = ObjectIdentity
cshcIcamResources = _CshcIcamResources_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 4)
)
_CshcIcamUtilizationTable_Object = MibTable
cshcIcamUtilizationTable = _CshcIcamUtilizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cshcIcamUtilizationTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcIcamUtilizationTable.setDescription("This table contains information regarding ICAM (Internal Content Addressable Memory) Resource usage and utilization for a switching engine capable of providing this information.")
_CshcIcamUtilizationEntry_Object = MibTableRow
cshcIcamUtilizationEntry = _CshcIcamUtilizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 4, 1, 1)
)
cshcIcamUtilizationEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cshcIcamUtilizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcIcamUtilizationEntry.setDescription("Each row contains management information of ICAM usage and utilization for a switching engine, as specified as specified by entPhysicalIndex in ENTITY-MIB.")
_CshcIcamCreated_Type = Unsigned32
_CshcIcamCreated_Object = MibTableColumn
cshcIcamCreated = _CshcIcamCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 4, 1, 1, 1),
    _CshcIcamCreated_Type()
)
cshcIcamCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIcamCreated.setStatus("current")
if mibBuilder.loadTexts:
    cshcIcamCreated.setDescription("This object indicates the total number of ICAM entries created.")
_CshcIcamFailed_Type = Unsigned32
_CshcIcamFailed_Object = MibTableColumn
cshcIcamFailed = _CshcIcamFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 4, 1, 1, 2),
    _CshcIcamFailed_Type()
)
cshcIcamFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIcamFailed.setStatus("current")
if mibBuilder.loadTexts:
    cshcIcamFailed.setDescription("This object indicates the number of ICAM entries which failed to be created.")
_CshcIcamUtilization_Type = Percent
_CshcIcamUtilization_Object = MibTableColumn
cshcIcamUtilization = _CshcIcamUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 4, 1, 1, 3),
    _CshcIcamUtilization_Type()
)
cshcIcamUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcIcamUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cshcIcamUtilization.setDescription("This object indicates the ICAM utlization in percentage in this switching engine.")
_CshcNetflowFlowMaskResources_ObjectIdentity = ObjectIdentity
cshcNetflowFlowMaskResources = _CshcNetflowFlowMaskResources_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 5)
)
_CshcNetflowFlowMaskTable_Object = MibTable
cshcNetflowFlowMaskTable = _CshcNetflowFlowMaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskTable.setDescription("This table contains information regarding Netflow flow mask features supported.")
_CshcNetflowFlowMaskEntry_Object = MibTableRow
cshcNetflowFlowMaskEntry = _CshcNetflowFlowMaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 5, 1, 1)
)
cshcNetflowFlowMaskEntry.setIndexNames(
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskAddrType"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskIndex"),
)
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskEntry.setDescription("Each row contains supported feature information of a Netflow flow mask supported by the device.")
_CshcNetflowFlowMaskAddrType_Type = InetAddressType
_CshcNetflowFlowMaskAddrType_Object = MibTableColumn
cshcNetflowFlowMaskAddrType = _CshcNetflowFlowMaskAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 5, 1, 1, 1),
    _CshcNetflowFlowMaskAddrType_Type()
)
cshcNetflowFlowMaskAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskAddrType.setDescription("This object indicates Internet address type for this flow mask.")
_CshcNetflowFlowMaskIndex_Type = Unsigned32
_CshcNetflowFlowMaskIndex_Object = MibTableColumn
cshcNetflowFlowMaskIndex = _CshcNetflowFlowMaskIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 5, 1, 1, 2),
    _CshcNetflowFlowMaskIndex_Type()
)
cshcNetflowFlowMaskIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskIndex.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskIndex.setDescription("This object indicates the unique flow mask number for a specific Internet address type.")


class _CshcNetflowFlowMaskType_Type(Integer32):
    """Custom type cshcNetflowFlowMaskType based on Integer32"""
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
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37)
        )
    )
    namedValues = NamedValues(
        *(("null", 1),
          ("srcOnly", 2),
          ("destOnly", 3),
          ("srcDest", 4),
          ("interfaceSrcDest", 5),
          ("fullFlow", 6),
          ("interfaceFullFlow", 7),
          ("interfaceFullFlowOrFullFlow", 8),
          ("atleastInterfaceSrcDest", 9),
          ("atleastFullFlow", 10),
          ("atleastInterfaceFullFlow", 11),
          ("atleastSrc", 12),
          ("atleastDst", 13),
          ("atleastSrcDst", 14),
          ("shortest", 15),
          ("lessThanFullFlow", 16),
          ("exceptFullFlow", 17),
          ("exceptInterfaceFullFlow", 18),
          ("interfaceDest", 19),
          ("atleastInterfaceDest", 20),
          ("interfaceSrc", 21),
          ("atleastInterfaceSrc", 22),
          ("srcOnlyCR", 23),
          ("dstOnlyCR", 24),
          ("fullFlowCR", 25),
          ("interfaceFullFlowCR", 26),
          ("max", 27),
          ("conflict", 28),
          ("err", 29),
          ("unused", 30),
          ("fullFlow1", 31),
          ("fullFlow2", 32),
          ("fullFlow3", 33),
          ("vlanFullFlow1", 34),
          ("vlanFullFlow2", 35),
          ("vlanFullFlow3", 36),
          ("reserved", 37))
    )


_CshcNetflowFlowMaskType_Type.__name__ = "Integer32"
_CshcNetflowFlowMaskType_Object = MibTableColumn
cshcNetflowFlowMaskType = _CshcNetflowFlowMaskType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 5, 1, 1, 3),
    _CshcNetflowFlowMaskType_Type()
)
cshcNetflowFlowMaskType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskType.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskType.setDescription("This object indicates the type of flow mask.")


class _CshcNetflowFlowMaskFeature_Type(Bits):
    """Custom type cshcNetflowFlowMaskFeature based on Bits"""
    namedValues = NamedValues(
        *(("null", 0),
          ("ipAcgIngress", 1),
          ("ipAcgEgress", 2),
          ("natIngress", 3),
          ("natEngress", 4),
          ("natInside", 5),
          ("pbr", 6),
          ("cryptoIngress", 7),
          ("cryptoEgress", 8),
          ("qos", 9),
          ("idsIngress", 10),
          ("tcpIntrcptEgress", 11),
          ("guardian", 12),
          ("ipv6AcgIngress", 13),
          ("ipv6AcgEgress", 14),
          ("mcastAcgIngress", 15),
          ("mcastAcgEgress", 16),
          ("mcastStub", 17),
          ("mcastUrd", 18),
          ("ipDsIngress", 19),
          ("ipDsEgress", 20),
          ("ipVaclIngress", 21),
          ("ipVaclEgress", 22),
          ("macVaclIngress", 23),
          ("macVaclEgress", 24),
          ("inspIngress", 25),
          ("inspEgress", 26),
          ("authProxy", 27),
          ("rpf", 28),
          ("wccpIngress", 29),
          ("wccpEgress", 30),
          ("inspDummyIngress", 31),
          ("inspDummyEgress", 32),
          ("nbarIngress", 33),
          ("nbarEgress", 34),
          ("ipv6Rpf", 35),
          ("ipv6GlobalDefault", 36),
          ("dai", 37),
          ("ipPaclIngress", 38),
          ("macPaclIngress", 39),
          ("mplsIcmpBridge", 40),
          ("ipSlb", 41),
          ("ipv4Default", 42),
          ("ipv6Default", 43),
          ("mplsDefault", 44),
          ("erSpanTermination", 45),
          ("ipv6Mcast", 46),
          ("ipDsL3Ingress", 47),
          ("ipDsL3Egress", 48),
          ("cryptoRedirectIngress", 49),
          ("otherDefault", 50),
          ("ipRecir", 51),
          ("iPAdmissionL3Eou", 52),
          ("iPAdmissionL2Eou", 53),
          ("iPAdmissionL2EouArp", 54),
          ("ipAdmissionL2Http", 55),
          ("ipAdmissionL2HttpArp", 56),
          ("ipv4L3IntfNde", 57),
          ("ipv4L2IntfNde", 58),
          ("ipSguardIngress", 59),
          ("pvtHostsIngress", 60),
          ("vrfNatIngress", 61),
          ("tcpAdjustMssIngress", 62),
          ("tcpAdjustMssEgress", 63),
          ("eomIw", 64),
          ("eomIw2", 65),
          ("ipv4VrfNdeEgress", 66),
          ("l1Egress", 67),
          ("l1Ingress", 68),
          ("l1GlobalEgress", 69),
          ("l1GlobalIngress", 70),
          ("ipDot1xAcl", 71),
          ("ipDot1xAclArp", 72),
          ("dot1ad", 73),
          ("ipSpanPcap", 74),
          ("ipv6CryptoRedirectIngress", 75),
          ("svcAcclrtIngress", 76),
          ("ipv6SvcAcclrtIngress", 77),
          ("nfAggregation", 78),
          ("nfSampling", 79),
          ("ipv6Guardian", 80),
          ("ipv6Qos", 81),
          ("none", 82))
    )

_CshcNetflowFlowMaskFeature_Type.__name__ = "Bits"
_CshcNetflowFlowMaskFeature_Object = MibTableColumn
cshcNetflowFlowMaskFeature = _CshcNetflowFlowMaskFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 5, 1, 1, 4),
    _CshcNetflowFlowMaskFeature_Type()
)
cshcNetflowFlowMaskFeature.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskFeature.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskFeature.setDescription("This object indicates the features supported by this flow mask.")
_CshcNetflowResourceUsage_ObjectIdentity = ObjectIdentity
cshcNetflowResourceUsage = _CshcNetflowResourceUsage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6)
)
_CshcNetflowResourceUsageTable_Object = MibTable
cshcNetflowResourceUsageTable = _CshcNetflowResourceUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageTable.setDescription("This table contains information regarding Netflow resource usage and utilization for a switching engine capable of providing this information.")
_CshcNetflowResourceUsageEntry_Object = MibTableRow
cshcNetflowResourceUsageEntry = _CshcNetflowResourceUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1, 1)
)
cshcNetflowResourceUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowResourceUsageIndex"),
)
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageEntry.setDescription("Each row contains information of the usage and utilization for a particular Netflow resource and switching engine, as specified by entPhysicalIndex in ENTITY-MIB.")


class _CshcNetflowResourceUsageIndex_Type(Unsigned32):
    """Custom type cshcNetflowResourceUsageIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CshcNetflowResourceUsageIndex_Type.__name__ = "Unsigned32"
_CshcNetflowResourceUsageIndex_Object = MibTableColumn
cshcNetflowResourceUsageIndex = _CshcNetflowResourceUsageIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1, 1, 1),
    _CshcNetflowResourceUsageIndex_Type()
)
cshcNetflowResourceUsageIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageIndex.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageIndex.setDescription("An arbitrary positive integer value that uniquely identifies a Netflow resource.")
_CshcNetflowResourceUsageDescr_Type = SnmpAdminString
_CshcNetflowResourceUsageDescr_Object = MibTableColumn
cshcNetflowResourceUsageDescr = _CshcNetflowResourceUsageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1, 1, 2),
    _CshcNetflowResourceUsageDescr_Type()
)
cshcNetflowResourceUsageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageDescr.setDescription("This object indicates a description of the Netflow resource.")
_CshcNetflowResourceUsageUtil_Type = Percent
_CshcNetflowResourceUsageUtil_Object = MibTableColumn
cshcNetflowResourceUsageUtil = _CshcNetflowResourceUsageUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1, 1, 3),
    _CshcNetflowResourceUsageUtil_Type()
)
cshcNetflowResourceUsageUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageUtil.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageUtil.setDescription("This object indicates the Netflow resource usage in percentage value.")
_CshcNetflowResourceUsageUsed_Type = Gauge32
_CshcNetflowResourceUsageUsed_Object = MibTableColumn
cshcNetflowResourceUsageUsed = _CshcNetflowResourceUsageUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1, 1, 4),
    _CshcNetflowResourceUsageUsed_Type()
)
cshcNetflowResourceUsageUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageUsed.setDescription("This object indicates the number of Netflow entries used by this Netflow resource.")
_CshcNetflowResourceUsageFree_Type = Gauge32
_CshcNetflowResourceUsageFree_Object = MibTableColumn
cshcNetflowResourceUsageFree = _CshcNetflowResourceUsageFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1, 1, 5),
    _CshcNetflowResourceUsageFree_Type()
)
cshcNetflowResourceUsageFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageFree.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageFree.setDescription("This object indicates the number of Netflow entries available for this Netflow resource.")


class _CshcNetflowResourceUsageFail_Type(Integer32):
    """Custom type cshcNetflowResourceUsageFail based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 2147483647),
    )


_CshcNetflowResourceUsageFail_Type.__name__ = "Integer32"
_CshcNetflowResourceUsageFail_Object = MibTableColumn
cshcNetflowResourceUsageFail = _CshcNetflowResourceUsageFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 6, 1, 1, 6),
    _CshcNetflowResourceUsageFail_Type()
)
cshcNetflowResourceUsageFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageFail.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowResourceUsageFail.setDescription("This object indicates the number of Netflow entries which were failed to be created for this Netflow resource. A value of -1 indicates that this resource does not maintain this counter.")
_CshcQosResourceUsage_ObjectIdentity = ObjectIdentity
cshcQosResourceUsage = _CshcQosResourceUsage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 7)
)
_CshcQosResourceUsageTable_Object = MibTable
cshcQosResourceUsageTable = _CshcQosResourceUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cshcQosResourceUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cshcQosResourceUsageTable.setDescription("This table contains QoS capacity per resource type and its usage for each entity capable of providing this information.")
_CshcQosResourceUsageEntry_Object = MibTableRow
cshcQosResourceUsageEntry = _CshcQosResourceUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 7, 1, 1)
)
cshcQosResourceUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcQosResourceType"),
)
if mibBuilder.loadTexts:
    cshcQosResourceUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshcQosResourceUsageEntry.setDescription("Each row contains management information for QoS capacity and its usage on an entity, as specified by entPhysicalIndex in ENTITY-MIB.")


class _CshcQosResourceType_Type(Integer32):
    """Custom type cshcQosResourceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("aggregatePolicers", 1),
          ("distributedPolicers", 2),
          ("policerProfiles", 3))
    )


_CshcQosResourceType_Type.__name__ = "Integer32"
_CshcQosResourceType_Object = MibTableColumn
cshcQosResourceType = _CshcQosResourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 7, 1, 1, 1),
    _CshcQosResourceType_Type()
)
cshcQosResourceType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshcQosResourceType.setStatus("current")
if mibBuilder.loadTexts:
    cshcQosResourceType.setDescription("This object indicates the QoS resource type.")
_CshcQosResourceUsed_Type = Unsigned32
_CshcQosResourceUsed_Object = MibTableColumn
cshcQosResourceUsed = _CshcQosResourceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 7, 1, 1, 2),
    _CshcQosResourceUsed_Type()
)
cshcQosResourceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcQosResourceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cshcQosResourceUsed.setDescription("This object indicates the number of QoS entries that are currently in use.")
_CshcQosResourceTotal_Type = Unsigned32
_CshcQosResourceTotal_Object = MibTableColumn
cshcQosResourceTotal = _CshcQosResourceTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 1, 7, 1, 1, 3),
    _CshcQosResourceTotal_Type()
)
cshcQosResourceTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshcQosResourceTotal.setStatus("current")
if mibBuilder.loadTexts:
    cshcQosResourceTotal.setDescription("This object indicates the total number of QoS entries available.")
_CiscoSwitchHardwareCapacityMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSwitchHardwareCapacityMIBConformance = _CiscoSwitchHardwareCapacityMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2)
)
_CiscoSwitchHardwareCapacityMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSwitchHardwareCapacityMIBCompliances = _CiscoSwitchHardwareCapacityMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 1)
)
_CiscoSwitchHardwareCapacityMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSwitchHardwareCapacityMIBGroups = _CiscoSwitchHardwareCapacityMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2)
)

# Managed Objects groups

cshcMacUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 1)
)
cshcMacUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacCollisions"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacTotal"))
)
if mibBuilder.loadTexts:
    cshcMacUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacUsageGroup.setDescription("A collection of objects which provides Layer 2 forwarding hardware capacity information in the device.")

cshcVpnCamUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 2)
)
cshcVpnCamUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcVpnCamUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcVpnCamTotal"))
)
if mibBuilder.loadTexts:
    cshcVpnCamUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcVpnCamUsageGroup.setDescription("A collection of objects which provides VPN CAM hardware capacity information in the device.")

cshcFibTcamUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 3)
)
cshcFibTcamUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshc72bitsFibTcamUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshc72bitsFibTcamTotal"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshc144bitsFibTcamUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshc144bitsFibTcamTotal"))
)
if mibBuilder.loadTexts:
    cshcFibTcamUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcFibTcamUsageGroup.setDescription("A collection of objects which provides FIB TCAM hardware capacity information in the device.")

cshcProtocolFibTcamUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 4)
)
cshcProtocolFibTcamUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamTotal"))
)
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageGroup.setDescription("A collection of objects which provides FIB TCAM hardware capacity information in conjunction with Layer 3 protocol in the device.")

cshcAdjacencyUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 5)
)
cshcAdjacencyUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyTotal"))
)
if mibBuilder.loadTexts:
    cshcAdjacencyUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyUsageGroup.setDescription("A collection of objects which provides adjacency hardware capacity information in the device.")

cshcForwardingLoadGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 6)
)
cshcForwardingLoadGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingLoadPktRate"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingLoadPktPeakRate"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingLoadPktPeakTime"))
)
if mibBuilder.loadTexts:
    cshcForwardingLoadGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingLoadGroup.setDescription("A collection of objects which provides forwarding load information in the device.")

cshcModuleInterfaceDropsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 7)
)
cshcModuleInterfaceDropsGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModTxTotalDroppedPackets"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModRxTotalDroppedPackets"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModTxTopDropPort"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModRxTopDropPort"))
)
if mibBuilder.loadTexts:
    cshcModuleInterfaceDropsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcModuleInterfaceDropsGroup.setDescription("A collection of objects which provides linecard drop traffic information on the device.")

cshcInterfaceBufferGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 8)
)
cshcInterfaceBufferGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInterfaceTransmitBufferSize"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInterfaceReceiveBufferSize"))
)
if mibBuilder.loadTexts:
    cshcInterfaceBufferGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcInterfaceBufferGroup.setDescription("A collection of objects which provides interface buffer information on the device.")

cshcInternalChannelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 9)
)
cshcInternalChannelGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIntlChnlRxPacketRate"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIntlChnlRxTotalPackets"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIntlChnlRxDroppedPackets"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIntlChnlTxPacketRate"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIntlChnlTxTotalPackets"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIntlChnlTxDroppedPackets"))
)
if mibBuilder.loadTexts:
    cshcInternalChannelGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcInternalChannelGroup.setDescription("A collection of objects which provides internal channel information on the device.")

cshcCPURateLimiterResourcesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 10)
)
cshcCPURateLimiterResourcesGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterTotal"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterReserved"))
)
if mibBuilder.loadTexts:
    cshcCPURateLimiterResourcesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcCPURateLimiterResourcesGroup.setDescription("A collection of objects which provides CPU rate limiter resource in the device.")

cshcIcamResourcesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 11)
)
cshcIcamResourcesGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIcamCreated"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIcamFailed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIcamUtilization"))
)
if mibBuilder.loadTexts:
    cshcIcamResourcesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcIcamResourcesGroup.setDescription("A collection of objects which provides ICAM resources information in the device.")

cshcNetflowFlowMaskResourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 12)
)
cshcNetflowFlowMaskResourceGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskType"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskFeature"))
)
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskResourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowMaskResourceGroup.setDescription("A collection of objects which provides Netflow FlowMask information in the device.")

cshcFibTcamUsageExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 13)
)
cshcFibTcamUsageExtGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshc288bitsFibTcamUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshc288bitsFibTcamTotal"))
)
if mibBuilder.loadTexts:
    cshcFibTcamUsageExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcFibTcamUsageExtGroup.setDescription("A collection of objects which provides additional FIB TCAM hardware capacity information in the device.")

cshcNetflowFlowResourceUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 14)
)
cshcNetflowFlowResourceUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowResourceUsageDescr"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowResourceUsageUtil"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowResourceUsageUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowResourceUsageFree"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowResourceUsageFail"))
)
if mibBuilder.loadTexts:
    cshcNetflowFlowResourceUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcNetflowFlowResourceUsageGroup.setDescription("A collection of objects which provides Netflow resource usage information in the device.")

cshcMacUsageExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 15)
)
cshcMacUsageExtGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacMcast"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUcast"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacLines"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacLinesFull"))
)
if mibBuilder.loadTexts:
    cshcMacUsageExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcMacUsageExtGroup.setDescription("A collection of objects which provides additional Layer 2 forwarding hardware capacity information in the device.")

cshcProtocolFibTcamUsageExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 16)
)
cshcProtocolFibTcamUsageExtGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamLogicalUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamLogicalTotal"))
)
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamUsageExtGroup.setDescription("A collection of objects which provides additional FIB TCAM hardware capacity information in conjunction with Layer 3 protocol in the device.")

cshcAdjacencyResourceUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 17)
)
cshcAdjacencyResourceUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyResourceDescr"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyResourceUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyResourceTotal"))
)
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcAdjacencyResourceUsageGroup.setDescription("A collection of objects which provides adjacency hardware capacity information per resource in the device.")

cshcQosResourceUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 18)
)
cshcQosResourceUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcQosResourceUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcQosResourceTotal"))
)
if mibBuilder.loadTexts:
    cshcQosResourceUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcQosResourceUsageGroup.setDescription("A collection of objects which provides QoS hardware capacity information per resource in the device.")

cshcModTopDropIfIndexListGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 19)
)
cshcModTopDropIfIndexListGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModTxTopDropIfIndexList"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModRxTopDropIfIndexList"))
)
if mibBuilder.loadTexts:
    cshcModTopDropIfIndexListGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcModTopDropIfIndexListGroup.setDescription("A collection of objects which provides information on multiple interfaces with largest number of drop traffic on a module.")

cshcMetResourceUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 20)
)
cshcMetResourceUsageGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMetResourceDescr"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMetResourceUsed"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMetResourceTotal"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMetResourceMcastGrp"))
)
if mibBuilder.loadTexts:
    cshcMetResourceUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcMetResourceUsageGroup.setDescription("A collection of objects which provides MET hardware capacity information per resource in the device.")

cshcProtocolFibTcamWidthTypeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 21)
)
cshcProtocolFibTcamWidthTypeGroup.setObjects(
    ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamWidthType")
)
if mibBuilder.loadTexts:
    cshcProtocolFibTcamWidthTypeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcProtocolFibTcamWidthTypeGroup.setDescription("A collection of objects which provides FIB TCAM entry width information in conjunction with Layer 3 protocol in the device.")

cshcForwardingResourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 2, 22)
)
cshcForwardingResourceGroup.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingResourceDescr"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingResourceValue"))
)
if mibBuilder.loadTexts:
    cshcForwardingResourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshcForwardingResourceGroup.setDescription("A collection of objects which provides forwarding table resource information in the device.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSwitchHardwareCapacityMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 1, 1)
)
ciscoSwitchHardwareCapacityMIBCompliance.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcVpnCamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingLoadGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModuleInterfaceDropsGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInterfaceBufferGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInternalChannelGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIcamResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskResourceGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance.setDescription("The compliance statement for CISCO-SWITCH-HARDWARE-CAPACITY-MIB. This statement is deprecated and superseded by ciscoSwitchHardwareCapacityMIBCompliance1.")

ciscoSwitchHardwareCapacityMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 1, 2)
)
ciscoSwitchHardwareCapacityMIBCompliance1.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcVpnCamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingLoadGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModuleInterfaceDropsGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInterfaceBufferGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInternalChannelGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIcamResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskResourceGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcFibTcamUsageExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance1.setDescription("The compliance statement for CISCO-SWITCH-HARDWARE-CAPACITY-MIB. This statement is deprecated and superseded by ciscoSwitchHardwareCapacityMIBCompliance2.")

ciscoSwitchHardwareCapacityMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 1, 3)
)
ciscoSwitchHardwareCapacityMIBCompliance2.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcVpnCamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingLoadGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModuleInterfaceDropsGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInterfaceBufferGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInternalChannelGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIcamResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskResourceGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcFibTcamUsageExtGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowResourceUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUsageExtGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamUsageExtGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyResourceUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcQosResourceUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModTopDropIfIndexListGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMetResourceUsageGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance2.setDescription("The compliance statement for CISCO-SWITCH-HARDWARE-CAPACITY-MIB")

ciscoSwitchHardwareCapacityMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 663, 2, 1, 4)
)
ciscoSwitchHardwareCapacityMIBCompliance3.setObjects(
      *(("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcVpnCamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingLoadGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModuleInterfaceDropsGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInterfaceBufferGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcInternalChannelGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcCPURateLimiterResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcIcamResourcesGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowMaskResourceGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcFibTcamUsageExtGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcNetflowFlowResourceUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMacUsageExtGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamUsageExtGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcAdjacencyResourceUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcQosResourceUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcModTopDropIfIndexListGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcMetResourceUsageGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcProtocolFibTcamWidthTypeGroup"),
        ("CISCO-SWITCH-HARDWARE-CAPACITY-MIB", "cshcForwardingResourceGroup"))
)
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSwitchHardwareCapacityMIBCompliance3.setDescription("The compliance statement for CISCO-SWITCH-HARDWARE-CAPACITY-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-HARDWARE-CAPACITY-MIB",
    **{"CshcInternalChannelType": CshcInternalChannelType,
       "ciscoSwitchHardwareCapacityMIB": ciscoSwitchHardwareCapacityMIB,
       "ciscoSwitchHardwareCapacityMIBNotifs": ciscoSwitchHardwareCapacityMIBNotifs,
       "ciscoSwitchHardwareCapacityMIBObjects": ciscoSwitchHardwareCapacityMIBObjects,
       "cshcForwarding": cshcForwarding,
       "cshcL2Forwarding": cshcL2Forwarding,
       "cshcMacUsageTable": cshcMacUsageTable,
       "cshcMacUsageEntry": cshcMacUsageEntry,
       "cshcMacCollisions": cshcMacCollisions,
       "cshcMacUsed": cshcMacUsed,
       "cshcMacTotal": cshcMacTotal,
       "cshcMacMcast": cshcMacMcast,
       "cshcMacUcast": cshcMacUcast,
       "cshcMacLines": cshcMacLines,
       "cshcMacLinesFull": cshcMacLinesFull,
       "cshcVpnCamUsageTable": cshcVpnCamUsageTable,
       "cshcVpnCamUsageEntry": cshcVpnCamUsageEntry,
       "cshcVpnCamUsed": cshcVpnCamUsed,
       "cshcVpnCamTotal": cshcVpnCamTotal,
       "cshcL3Forwarding": cshcL3Forwarding,
       "cshcFibTcamUsageTable": cshcFibTcamUsageTable,
       "cshcFibTcamUsageEntry": cshcFibTcamUsageEntry,
       "cshc72bitsFibTcamUsed": cshc72bitsFibTcamUsed,
       "cshc72bitsFibTcamTotal": cshc72bitsFibTcamTotal,
       "cshc144bitsFibTcamUsed": cshc144bitsFibTcamUsed,
       "cshc144bitsFibTcamTotal": cshc144bitsFibTcamTotal,
       "cshc288bitsFibTcamUsed": cshc288bitsFibTcamUsed,
       "cshc288bitsFibTcamTotal": cshc288bitsFibTcamTotal,
       "cshcProtocolFibTcamUsageTable": cshcProtocolFibTcamUsageTable,
       "cshcProtocolFibTcamUsageEntry": cshcProtocolFibTcamUsageEntry,
       "cshcProtocolFibTcamProtocol": cshcProtocolFibTcamProtocol,
       "cshcProtocolFibTcamUsed": cshcProtocolFibTcamUsed,
       "cshcProtocolFibTcamTotal": cshcProtocolFibTcamTotal,
       "cshcProtocolFibTcamLogicalUsed": cshcProtocolFibTcamLogicalUsed,
       "cshcProtocolFibTcamLogicalTotal": cshcProtocolFibTcamLogicalTotal,
       "cshcProtocolFibTcamWidthType": cshcProtocolFibTcamWidthType,
       "cshcAdjacencyUsageTable": cshcAdjacencyUsageTable,
       "cshcAdjacencyUsageEntry": cshcAdjacencyUsageEntry,
       "cshcAdjacencyUsed": cshcAdjacencyUsed,
       "cshcAdjacencyTotal": cshcAdjacencyTotal,
       "cshcForwardingLoadTable": cshcForwardingLoadTable,
       "cshcForwardingLoadEntry": cshcForwardingLoadEntry,
       "cshcForwardingLoadPktRate": cshcForwardingLoadPktRate,
       "cshcForwardingLoadPktPeakRate": cshcForwardingLoadPktPeakRate,
       "cshcForwardingLoadPktPeakTime": cshcForwardingLoadPktPeakTime,
       "cshcAdjacencyResourceUsageTable": cshcAdjacencyResourceUsageTable,
       "cshcAdjacencyResourceUsageEntry": cshcAdjacencyResourceUsageEntry,
       "cshcAdjacencyResourceIndex": cshcAdjacencyResourceIndex,
       "cshcAdjacencyResourceDescr": cshcAdjacencyResourceDescr,
       "cshcAdjacencyResourceUsed": cshcAdjacencyResourceUsed,
       "cshcAdjacencyResourceTotal": cshcAdjacencyResourceTotal,
       "cshcMetResourceUsageTable": cshcMetResourceUsageTable,
       "cshcMetResourceUsageEntry": cshcMetResourceUsageEntry,
       "cshcMetResourceIndex": cshcMetResourceIndex,
       "cshcMetResourceDescr": cshcMetResourceDescr,
       "cshcMetResourceUsed": cshcMetResourceUsed,
       "cshcMetResourceTotal": cshcMetResourceTotal,
       "cshcMetResourceMcastGrp": cshcMetResourceMcastGrp,
       "cshcForwardingResourceTable": cshcForwardingResourceTable,
       "cshcForwardingResourceEntry": cshcForwardingResourceEntry,
       "cshcForwardingResourceIndex": cshcForwardingResourceIndex,
       "cshcForwardingResourceDescr": cshcForwardingResourceDescr,
       "cshcForwardingResourceValue": cshcForwardingResourceValue,
       "cshcInterface": cshcInterface,
       "cshcModuleInterfaceDropsTable": cshcModuleInterfaceDropsTable,
       "cshcModuleInterfaceDropsEntry": cshcModuleInterfaceDropsEntry,
       "cshcModTxTotalDroppedPackets": cshcModTxTotalDroppedPackets,
       "cshcModRxTotalDroppedPackets": cshcModRxTotalDroppedPackets,
       "cshcModTxTopDropPort": cshcModTxTopDropPort,
       "cshcModRxTopDropPort": cshcModRxTopDropPort,
       "cshcModTxTopDropIfIndexList": cshcModTxTopDropIfIndexList,
       "cshcModRxTopDropIfIndexList": cshcModRxTopDropIfIndexList,
       "cshcInterfaceBufferTable": cshcInterfaceBufferTable,
       "cshcInterfaceBufferEntry": cshcInterfaceBufferEntry,
       "cshcInterfaceTransmitBufferSize": cshcInterfaceTransmitBufferSize,
       "cshcInterfaceReceiveBufferSize": cshcInterfaceReceiveBufferSize,
       "cshcInternalChannelTable": cshcInternalChannelTable,
       "cshcInternalChannelEntry": cshcInternalChannelEntry,
       "cshcIntlChnlType": cshcIntlChnlType,
       "cshcIntlChnlRxPacketRate": cshcIntlChnlRxPacketRate,
       "cshcIntlChnlRxTotalPackets": cshcIntlChnlRxTotalPackets,
       "cshcIntlChnlRxDroppedPackets": cshcIntlChnlRxDroppedPackets,
       "cshcIntlChnlTxPacketRate": cshcIntlChnlTxPacketRate,
       "cshcIntlChnlTxTotalPackets": cshcIntlChnlTxTotalPackets,
       "cshcIntlChnlTxDroppedPackets": cshcIntlChnlTxDroppedPackets,
       "cshcCPURateLimiterResources": cshcCPURateLimiterResources,
       "cshcCPURateLimiterResourcesTable": cshcCPURateLimiterResourcesTable,
       "cshcCPURateLimiterResourcesEntry": cshcCPURateLimiterResourcesEntry,
       "cshcCPURateLimiterNetworkLayer": cshcCPURateLimiterNetworkLayer,
       "cshcCPURateLimiterTotal": cshcCPURateLimiterTotal,
       "cshcCPURateLimiterUsed": cshcCPURateLimiterUsed,
       "cshcCPURateLimiterReserved": cshcCPURateLimiterReserved,
       "cshcIcamResources": cshcIcamResources,
       "cshcIcamUtilizationTable": cshcIcamUtilizationTable,
       "cshcIcamUtilizationEntry": cshcIcamUtilizationEntry,
       "cshcIcamCreated": cshcIcamCreated,
       "cshcIcamFailed": cshcIcamFailed,
       "cshcIcamUtilization": cshcIcamUtilization,
       "cshcNetflowFlowMaskResources": cshcNetflowFlowMaskResources,
       "cshcNetflowFlowMaskTable": cshcNetflowFlowMaskTable,
       "cshcNetflowFlowMaskEntry": cshcNetflowFlowMaskEntry,
       "cshcNetflowFlowMaskAddrType": cshcNetflowFlowMaskAddrType,
       "cshcNetflowFlowMaskIndex": cshcNetflowFlowMaskIndex,
       "cshcNetflowFlowMaskType": cshcNetflowFlowMaskType,
       "cshcNetflowFlowMaskFeature": cshcNetflowFlowMaskFeature,
       "cshcNetflowResourceUsage": cshcNetflowResourceUsage,
       "cshcNetflowResourceUsageTable": cshcNetflowResourceUsageTable,
       "cshcNetflowResourceUsageEntry": cshcNetflowResourceUsageEntry,
       "cshcNetflowResourceUsageIndex": cshcNetflowResourceUsageIndex,
       "cshcNetflowResourceUsageDescr": cshcNetflowResourceUsageDescr,
       "cshcNetflowResourceUsageUtil": cshcNetflowResourceUsageUtil,
       "cshcNetflowResourceUsageUsed": cshcNetflowResourceUsageUsed,
       "cshcNetflowResourceUsageFree": cshcNetflowResourceUsageFree,
       "cshcNetflowResourceUsageFail": cshcNetflowResourceUsageFail,
       "cshcQosResourceUsage": cshcQosResourceUsage,
       "cshcQosResourceUsageTable": cshcQosResourceUsageTable,
       "cshcQosResourceUsageEntry": cshcQosResourceUsageEntry,
       "cshcQosResourceType": cshcQosResourceType,
       "cshcQosResourceUsed": cshcQosResourceUsed,
       "cshcQosResourceTotal": cshcQosResourceTotal,
       "ciscoSwitchHardwareCapacityMIBConformance": ciscoSwitchHardwareCapacityMIBConformance,
       "ciscoSwitchHardwareCapacityMIBCompliances": ciscoSwitchHardwareCapacityMIBCompliances,
       "ciscoSwitchHardwareCapacityMIBCompliance": ciscoSwitchHardwareCapacityMIBCompliance,
       "ciscoSwitchHardwareCapacityMIBCompliance1": ciscoSwitchHardwareCapacityMIBCompliance1,
       "ciscoSwitchHardwareCapacityMIBCompliance2": ciscoSwitchHardwareCapacityMIBCompliance2,
       "ciscoSwitchHardwareCapacityMIBCompliance3": ciscoSwitchHardwareCapacityMIBCompliance3,
       "ciscoSwitchHardwareCapacityMIBGroups": ciscoSwitchHardwareCapacityMIBGroups,
       "cshcMacUsageGroup": cshcMacUsageGroup,
       "cshcVpnCamUsageGroup": cshcVpnCamUsageGroup,
       "cshcFibTcamUsageGroup": cshcFibTcamUsageGroup,
       "cshcProtocolFibTcamUsageGroup": cshcProtocolFibTcamUsageGroup,
       "cshcAdjacencyUsageGroup": cshcAdjacencyUsageGroup,
       "cshcForwardingLoadGroup": cshcForwardingLoadGroup,
       "cshcModuleInterfaceDropsGroup": cshcModuleInterfaceDropsGroup,
       "cshcInterfaceBufferGroup": cshcInterfaceBufferGroup,
       "cshcInternalChannelGroup": cshcInternalChannelGroup,
       "cshcCPURateLimiterResourcesGroup": cshcCPURateLimiterResourcesGroup,
       "cshcIcamResourcesGroup": cshcIcamResourcesGroup,
       "cshcNetflowFlowMaskResourceGroup": cshcNetflowFlowMaskResourceGroup,
       "cshcFibTcamUsageExtGroup": cshcFibTcamUsageExtGroup,
       "cshcNetflowFlowResourceUsageGroup": cshcNetflowFlowResourceUsageGroup,
       "cshcMacUsageExtGroup": cshcMacUsageExtGroup,
       "cshcProtocolFibTcamUsageExtGroup": cshcProtocolFibTcamUsageExtGroup,
       "cshcAdjacencyResourceUsageGroup": cshcAdjacencyResourceUsageGroup,
       "cshcQosResourceUsageGroup": cshcQosResourceUsageGroup,
       "cshcModTopDropIfIndexListGroup": cshcModTopDropIfIndexListGroup,
       "cshcMetResourceUsageGroup": cshcMetResourceUsageGroup,
       "cshcProtocolFibTcamWidthTypeGroup": cshcProtocolFibTcamWidthTypeGroup,
       "cshcForwardingResourceGroup": cshcForwardingResourceGroup}
)
