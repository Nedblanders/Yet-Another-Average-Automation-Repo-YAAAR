# SNMP MIB module (CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:37 2026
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

(VlanIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-PRIVATE-VLAN-MIB",
    "VlanIndexOrZero")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoNetworkVirtualizationOverlayMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 820)
)
if mibBuilder.loadTexts:
    ciscoNetworkVirtualizationOverlayMIB.setRevisions(
        ("2015-01-26 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoNetworkVirtualizationOverlayMIB.setLastUpdated("201907080000Z")
if mibBuilder.loadTexts:
    ciscoNetworkVirtualizationOverlayMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNetworkVirtualizationOverlayMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNetworkVirtualizationOverlayMIB.setDescription("This MIB module is for managing Network Virtualization Overlay functionality on Cisco devices. The following terms are used throughout this MIB: NVE Network Virtualization Endpoint NVGRE Network Virtualization using Generic Routing Encapsulation NVO Network Virtualization Overlay VLAN Virtual Local Area Network VNet Virtual Network VNI Virtual Network Identifier VXLAN Virtual Extensible LAN")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CnvoMIBNotifs_ObjectIdentity = ObjectIdentity
cnvoMIBNotifs = _CnvoMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 0)
)
_CnvoMIBObjects_ObjectIdentity = ObjectIdentity
cnvoMIBObjects = _CnvoMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1)
)
_CnvoNvoObjects_ObjectIdentity = ObjectIdentity
cnvoNvoObjects = _CnvoNvoObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1)
)
_CnvoNvoTable_Object = MibTable
cnvoNvoTable = _CnvoNvoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cnvoNvoTable.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoTable.setDescription("This table provides network virtualization overlays configured on the system.")
_CnvoNvoEntry_Object = MibTableRow
cnvoNvoEntry = _CnvoNvoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1, 1)
)
cnvoNvoEntry.setIndexNames(
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoInstanceId"),
)
if mibBuilder.loadTexts:
    cnvoNvoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoEntry.setDescription("An entry containing management information for network virtualization overlay.")
_CnvoNvoInstanceId_Type = Unsigned32
_CnvoNvoInstanceId_Object = MibTableColumn
cnvoNvoInstanceId = _CnvoNvoInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1, 1, 1),
    _CnvoNvoInstanceId_Type()
)
cnvoNvoInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnvoNvoInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoInstanceId.setDescription("A unique number to identify a NVO instance.")


class _CnvoNvoEncapType_Type(Integer32):
    """Custom type cnvoNvoEncapType based on Integer32"""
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
          ("vxlan", 2),
          ("nvgre", 3))
    )


_CnvoNvoEncapType_Type.__name__ = "Integer32"
_CnvoNvoEncapType_Object = MibTableColumn
cnvoNvoEncapType = _CnvoNvoEncapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1, 1, 2),
    _CnvoNvoEncapType_Type()
)
cnvoNvoEncapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnvoNvoEncapType.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoEncapType.setDescription("This object specifies the encapsulation type for the NVO instance. 'unknown' - The read-only value 'unknown' indicates that encapsulation type is none of the following 'vxlan' - encapsulation type is VXLAN 'nvgre' - encapsulation type is NVGRE This object may be modified when the row is active.")


class _CnvoNvoSourceInterface_Type(InterfaceIndexOrZero):
    """Custom type cnvoNvoSourceInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_CnvoNvoSourceInterface_Type.__name__ = "InterfaceIndexOrZero"
_CnvoNvoSourceInterface_Object = MibTableColumn
cnvoNvoSourceInterface = _CnvoNvoSourceInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1, 1, 3),
    _CnvoNvoSourceInterface_Type()
)
cnvoNvoSourceInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnvoNvoSourceInterface.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoSourceInterface.setDescription("This object specifies the Source Interface for the NVO instance. This object may be modified when the row is active.")
_CnvoNvoConfiguredVni_Type = SnmpAdminString
_CnvoNvoConfiguredVni_Object = MibTableColumn
cnvoNvoConfiguredVni = _CnvoNvoConfiguredVni_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1, 1, 4),
    _CnvoNvoConfiguredVni_Type()
)
cnvoNvoConfiguredVni.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoConfiguredVni.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoConfiguredVni.setDescription("This object indicates the list of VNIs associated with this NVO instance.")


class _CnvoNvoStorageType_Type(StorageType):
    """Custom type cnvoNvoStorageType based on StorageType"""
    defaultValue = 2


_CnvoNvoStorageType_Type.__name__ = "StorageType"
_CnvoNvoStorageType_Object = MibTableColumn
cnvoNvoStorageType = _CnvoNvoStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1, 1, 5),
    _CnvoNvoStorageType_Type()
)
cnvoNvoStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnvoNvoStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CnvoNvoRowStatus_Type = RowStatus
_CnvoNvoRowStatus_Object = MibTableColumn
cnvoNvoRowStatus = _CnvoNvoRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 1, 1, 6),
    _CnvoNvoRowStatus_Type()
)
cnvoNvoRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnvoNvoRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoRowStatus.setDescription("This object specifies the status of this conceptual row.")
_CnvoVNetTable_Object = MibTable
cnvoVNetTable = _CnvoVNetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cnvoVNetTable.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetTable.setDescription("This table provides information for virtual networks on the system.")
_CnvoVNetEntry_Object = MibTableRow
cnvoVNetEntry = _CnvoVNetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1)
)
cnvoVNetEntry.setIndexNames(
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoInstanceId"),
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetLocalVNetId"),
)
if mibBuilder.loadTexts:
    cnvoVNetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetEntry.setDescription("An entry containing status information for a virtual network.")
_CnvoVNetLocalVNetId_Type = Unsigned32
_CnvoVNetLocalVNetId_Object = MibTableColumn
cnvoVNetLocalVNetId = _CnvoVNetLocalVNetId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 1),
    _CnvoVNetLocalVNetId_Type()
)
cnvoVNetLocalVNetId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnvoVNetLocalVNetId.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetLocalVNetId.setDescription("A unique number to identify a local virtual network.")
_CnvoVNetIpMcastAddrType_Type = InetAddressType
_CnvoVNetIpMcastAddrType_Object = MibTableColumn
cnvoVNetIpMcastAddrType = _CnvoVNetIpMcastAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 2),
    _CnvoVNetIpMcastAddrType_Type()
)
cnvoVNetIpMcastAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetIpMcastAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetIpMcastAddrType.setDescription("This object indicates the type of Internet address to be used as Multicast Group Address.")
_CnvoVNetIpMcastAddr_Type = InetAddress
_CnvoVNetIpMcastAddr_Object = MibTableColumn
cnvoVNetIpMcastAddr = _CnvoVNetIpMcastAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 3),
    _CnvoVNetIpMcastAddr_Type()
)
cnvoVNetIpMcastAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnvoVNetIpMcastAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetIpMcastAddr.setDescription("This object specifies the Internet address to be used as Multicast Group Address. The type of this address is determined by cnvoVNetIpMcastAddrType.")
_CnvoVNetVlan_Type = VlanIndexOrZero
_CnvoVNetVlan_Object = MibTableColumn
cnvoVNetVlan = _CnvoVNetVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 4),
    _CnvoVNetVlan_Type()
)
cnvoVNetVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnvoVNetVlan.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVlan.setDescription("This object specifies the mapping vlan for the virtual network.")


class _CnvoVNetArpSuppression_Type(Integer32):
    """Custom type cnvoVNetArpSuppression based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("arpSupON", 1),
          ("arpSupOFF", 2))
    )


_CnvoVNetArpSuppression_Type.__name__ = "Integer32"
_CnvoVNetArpSuppression_Object = MibTableColumn
cnvoVNetArpSuppression = _CnvoVNetArpSuppression_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 5),
    _CnvoVNetArpSuppression_Type()
)
cnvoVNetArpSuppression.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnvoVNetArpSuppression.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetArpSuppression.setDescription("This object specifies if ARP seppression is turned ON/OFF for the virtual network.")


class _CnvoVNetReplication_Type(Integer32):
    """Custom type cnvoVNetReplication based on Integer32"""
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
        *(("mcast", 1),
          ("unconf", 2),
          ("ucastBgp", 3),
          ("ucastStatic", 4))
    )


_CnvoVNetReplication_Type.__name__ = "Integer32"
_CnvoVNetReplication_Object = MibTableColumn
cnvoVNetReplication = _CnvoVNetReplication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 6),
    _CnvoVNetReplication_Type()
)
cnvoVNetReplication.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnvoVNetReplication.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetReplication.setDescription("This object specifies the replication mode of the virtual network identifier.")


class _CnvoVNetHostReachability_Type(Integer32):
    """Custom type cnvoVNetHostReachability based on Integer32"""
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
          ("hostReachabilityUnconf", 2),
          ("dataPlaneL2", 3),
          ("controlPlaneL3", 4))
    )


_CnvoVNetHostReachability_Type.__name__ = "Integer32"
_CnvoVNetHostReachability_Object = MibTableColumn
cnvoVNetHostReachability = _CnvoVNetHostReachability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 7),
    _CnvoVNetHostReachability_Type()
)
cnvoVNetHostReachability.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnvoVNetHostReachability.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetHostReachability.setDescription("This object specifies if the virtual network identifier is configured via data plane, control plane or is unconfigured.")


class _CnvoVNetVniType_Type(Integer32):
    """Custom type cnvoVNetVniType based on Integer32"""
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
          ("l2", 2),
          ("l3", 3))
    )


_CnvoVNetVniType_Type.__name__ = "Integer32"
_CnvoVNetVniType_Object = MibTableColumn
cnvoVNetVniType = _CnvoVNetVniType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 8),
    _CnvoVNetVniType_Type()
)
cnvoVNetVniType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnvoVNetVniType.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVniType.setDescription("This object specifies the type of the virtual network identifier - unknown, L2 or L3.")
_CnvoVNetIpVrfOrBridgeDomainName_Type = SnmpAdminString
_CnvoVNetIpVrfOrBridgeDomainName_Object = MibTableColumn
cnvoVNetIpVrfOrBridgeDomainName = _CnvoVNetIpVrfOrBridgeDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 9),
    _CnvoVNetIpVrfOrBridgeDomainName_Type()
)
cnvoVNetIpVrfOrBridgeDomainName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnvoVNetIpVrfOrBridgeDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetIpVrfOrBridgeDomainName.setDescription("This object specifies the ip vrf (for L3 vni) or bridge-domain name (for L2 vni) virtual network identifier")
_CnvoVNetRouterMacAddr_Type = InetAddress
_CnvoVNetRouterMacAddr_Object = MibTableColumn
cnvoVNetRouterMacAddr = _CnvoVNetRouterMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 2, 1, 10),
    _CnvoVNetRouterMacAddr_Type()
)
cnvoVNetRouterMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetRouterMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetRouterMacAddr.setDescription("This object indicates the hardware MAC of the physical router.")
_CnvoPeerTable_Object = MibTable
cnvoPeerTable = _CnvoPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cnvoPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cnvoPeerTable.setDescription("This table provides information of remote peers for virtual network overlay on this system.")
_CnvoPeerEntry_Object = MibTableRow
cnvoPeerEntry = _CnvoPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 3, 1)
)
cnvoPeerEntry.setIndexNames(
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoInstanceId"),
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoPeerIpAddrType"),
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoPeerIpAddr"),
)
if mibBuilder.loadTexts:
    cnvoPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnvoPeerEntry.setDescription("An entry containing remote peer information for virtual network overlay.")
_CnvoPeerIpAddrType_Type = InetAddressType
_CnvoPeerIpAddrType_Object = MibTableColumn
cnvoPeerIpAddrType = _CnvoPeerIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 3, 1, 1),
    _CnvoPeerIpAddrType_Type()
)
cnvoPeerIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnvoPeerIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cnvoPeerIpAddrType.setDescription("This object indicates the type of Internet address of NVO peer.")


class _CnvoPeerIpAddr_Type(InetAddress):
    """Custom type cnvoPeerIpAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CnvoPeerIpAddr_Type.__name__ = "InetAddress"
_CnvoPeerIpAddr_Object = MibTableColumn
cnvoPeerIpAddr = _CnvoPeerIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 3, 1, 2),
    _CnvoPeerIpAddr_Type()
)
cnvoPeerIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnvoPeerIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnvoPeerIpAddr.setDescription("This object indicates the Internet address of NVO peer. The type of this address is determined by cnvoPeerIpAddrType.")
_CnvoPeerUpTime_Type = DateAndTime
_CnvoPeerUpTime_Object = MibTableColumn
cnvoPeerUpTime = _CnvoPeerUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 3, 1, 3),
    _CnvoPeerUpTime_Type()
)
cnvoPeerUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoPeerUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cnvoPeerUpTime.setDescription("This object indicates the time at which the peer became up. This object contains value 0x0000010100000000 when the NVO peer is down.")


class _CnvoPeerLearningSourceType_Type(Integer32):
    """Custom type cnvoPeerLearningSourceType based on Integer32"""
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
          ("dataPlane", 2),
          ("controlPlane", 3))
    )


_CnvoPeerLearningSourceType_Type.__name__ = "Integer32"
_CnvoPeerLearningSourceType_Object = MibTableColumn
cnvoPeerLearningSourceType = _CnvoPeerLearningSourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 3, 1, 4),
    _CnvoPeerLearningSourceType_Type()
)
cnvoPeerLearningSourceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoPeerLearningSourceType.setStatus("current")
if mibBuilder.loadTexts:
    cnvoPeerLearningSourceType.setDescription("This object indicates the way in which in peer was learnt - either via data plane or control plane.")
_CnvoVNetStatsTable_Object = MibTable
cnvoVNetStatsTable = _CnvoVNetStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cnvoVNetStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetStatsTable.setDescription("This table provides statistics information of virtual networks on the system.")
_CnvoVNetStatsEntry_Object = MibTableRow
cnvoVNetStatsEntry = _CnvoVNetStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1)
)
cnvoVNetStatsEntry.setIndexNames(
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoInstanceId"),
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetLocalVNetId"),
)
if mibBuilder.loadTexts:
    cnvoVNetStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetStatsEntry.setDescription("An entry containing statistics information for a virtual network.")
_CnvoVNetOutUnicastPackets_Type = Counter64
_CnvoVNetOutUnicastPackets_Object = MibTableColumn
cnvoVNetOutUnicastPackets = _CnvoVNetOutUnicastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 1),
    _CnvoVNetOutUnicastPackets_Type()
)
cnvoVNetOutUnicastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetOutUnicastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetOutUnicastPackets.setDescription("This object indicates the total number of unicast packets transmitted out of this virtual network.")
_CnvoVNetOutUnicastBytes_Type = Counter64
_CnvoVNetOutUnicastBytes_Object = MibTableColumn
cnvoVNetOutUnicastBytes = _CnvoVNetOutUnicastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 2),
    _CnvoVNetOutUnicastBytes_Type()
)
cnvoVNetOutUnicastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetOutUnicastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetOutUnicastBytes.setDescription("This object indicates the number of bytes for unicast packet transmitted out of this virtual network.")
_CnvoVNetOutMulticastPackets_Type = Counter64
_CnvoVNetOutMulticastPackets_Object = MibTableColumn
cnvoVNetOutMulticastPackets = _CnvoVNetOutMulticastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 3),
    _CnvoVNetOutMulticastPackets_Type()
)
cnvoVNetOutMulticastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetOutMulticastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetOutMulticastPackets.setDescription("This object indicates the number of multicast packets transmitted out of this virtual network.")
_CnvoVNetOutMulticastBytes_Type = Counter64
_CnvoVNetOutMulticastBytes_Object = MibTableColumn
cnvoVNetOutMulticastBytes = _CnvoVNetOutMulticastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 4),
    _CnvoVNetOutMulticastBytes_Type()
)
cnvoVNetOutMulticastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetOutMulticastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetOutMulticastBytes.setDescription("This object indicates the number of bytes for multicast packet transmitted of this virtual network.")
_CnvoVNetInUnicastPackets_Type = Counter64
_CnvoVNetInUnicastPackets_Object = MibTableColumn
cnvoVNetInUnicastPackets = _CnvoVNetInUnicastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 5),
    _CnvoVNetInUnicastPackets_Type()
)
cnvoVNetInUnicastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetInUnicastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetInUnicastPackets.setDescription("This object indicates the number of unicast packets received by this virtual network.")
_CnvoVNetInUnicastBytes_Type = Counter64
_CnvoVNetInUnicastBytes_Object = MibTableColumn
cnvoVNetInUnicastBytes = _CnvoVNetInUnicastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 6),
    _CnvoVNetInUnicastBytes_Type()
)
cnvoVNetInUnicastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetInUnicastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetInUnicastBytes.setDescription("This object indicates the number of bytes for unicast packet received by this virtual network.")
_CnvoVNetInMulticastPackets_Type = Counter64
_CnvoVNetInMulticastPackets_Object = MibTableColumn
cnvoVNetInMulticastPackets = _CnvoVNetInMulticastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 7),
    _CnvoVNetInMulticastPackets_Type()
)
cnvoVNetInMulticastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetInMulticastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetInMulticastPackets.setDescription("This object indicates the number of multicast packets received by this virtual network.")
_CnvoVNetInMulticastBytes_Type = Counter64
_CnvoVNetInMulticastBytes_Object = MibTableColumn
cnvoVNetInMulticastBytes = _CnvoVNetInMulticastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 4, 1, 8),
    _CnvoVNetInMulticastBytes_Type()
)
cnvoVNetInMulticastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetInMulticastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetInMulticastBytes.setDescription("This object indicates the number of bytes for multicast packet received by this virtual network.")
_CnvoNvoPeerStatsTable_Object = MibTable
cnvoNvoPeerStatsTable = _CnvoNvoPeerStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cnvoNvoPeerStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerStatsTable.setDescription("This table provides remote peers statistics information for virtual network overlay.")
_CnvoNvoPeerStatsEntry_Object = MibTableRow
cnvoNvoPeerStatsEntry = _CnvoNvoPeerStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1)
)
cnvoNvoPeerStatsEntry.setIndexNames(
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoInstanceId"),
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoPeerIpAddrType"),
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoPeerIpAddr"),
)
if mibBuilder.loadTexts:
    cnvoNvoPeerStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerStatsEntry.setDescription("An entry containing statistics information for a particular peer of a virtual network overlay.")
_CnvoNvoPeerOutUnicastPackets_Type = Counter64
_CnvoNvoPeerOutUnicastPackets_Object = MibTableColumn
cnvoNvoPeerOutUnicastPackets = _CnvoNvoPeerOutUnicastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 1),
    _CnvoNvoPeerOutUnicastPackets_Type()
)
cnvoNvoPeerOutUnicastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutUnicastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutUnicastPackets.setDescription("This object indicates the number of unicast packets transmitted to the peer.")
_CnvoNvoPeerOutUnicastBytes_Type = Counter64
_CnvoNvoPeerOutUnicastBytes_Object = MibTableColumn
cnvoNvoPeerOutUnicastBytes = _CnvoNvoPeerOutUnicastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 2),
    _CnvoNvoPeerOutUnicastBytes_Type()
)
cnvoNvoPeerOutUnicastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutUnicastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutUnicastBytes.setDescription("This object indicates the number of bytes for unicast packet transmitted to the peer.")
_CnvoNvoPeerOutMulticastPackets_Type = Counter64
_CnvoNvoPeerOutMulticastPackets_Object = MibTableColumn
cnvoNvoPeerOutMulticastPackets = _CnvoNvoPeerOutMulticastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 3),
    _CnvoNvoPeerOutMulticastPackets_Type()
)
cnvoNvoPeerOutMulticastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutMulticastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutMulticastPackets.setDescription("This object indicates the number of multicast packets transmitted to the peer.")
_CnvoNvoPeerOutMulticastBytes_Type = Counter64
_CnvoNvoPeerOutMulticastBytes_Object = MibTableColumn
cnvoNvoPeerOutMulticastBytes = _CnvoNvoPeerOutMulticastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 4),
    _CnvoNvoPeerOutMulticastBytes_Type()
)
cnvoNvoPeerOutMulticastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutMulticastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerOutMulticastBytes.setDescription("This object indicates the number of bytes for multicast packet transmitted to the peer.")
_CnvoNvoPeerInUnicastPackets_Type = Counter64
_CnvoNvoPeerInUnicastPackets_Object = MibTableColumn
cnvoNvoPeerInUnicastPackets = _CnvoNvoPeerInUnicastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 5),
    _CnvoNvoPeerInUnicastPackets_Type()
)
cnvoNvoPeerInUnicastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerInUnicastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerInUnicastPackets.setDescription("This object indicates the number of unicast packets received from the peer.")
_CnvoNvoPeerInUnicastBytes_Type = Counter64
_CnvoNvoPeerInUnicastBytes_Object = MibTableColumn
cnvoNvoPeerInUnicastBytes = _CnvoNvoPeerInUnicastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 6),
    _CnvoNvoPeerInUnicastBytes_Type()
)
cnvoNvoPeerInUnicastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerInUnicastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerInUnicastBytes.setDescription("This object indicates the number of bytes for unicast packet received from the peer.")
_CnvoNvoPeerInMulticastPackets_Type = Counter64
_CnvoNvoPeerInMulticastPackets_Object = MibTableColumn
cnvoNvoPeerInMulticastPackets = _CnvoNvoPeerInMulticastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 7),
    _CnvoNvoPeerInMulticastPackets_Type()
)
cnvoNvoPeerInMulticastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerInMulticastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerInMulticastPackets.setDescription("This object indicates the number of multicast packets received from the peer.")
_CnvoNvoPeerInMulticastBytes_Type = Counter64
_CnvoNvoPeerInMulticastBytes_Object = MibTableColumn
cnvoNvoPeerInMulticastBytes = _CnvoNvoPeerInMulticastBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 5, 1, 8),
    _CnvoNvoPeerInMulticastBytes_Type()
)
cnvoNvoPeerInMulticastBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoNvoPeerInMulticastBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPeerInMulticastBytes.setDescription("This object indicates the number of bytes for multicast packet received from the peer.")
_CnvoVNetVrfStatsTable_Object = MibTable
cnvoVNetVrfStatsTable = _CnvoVNetVrfStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsTable.setDescription("This table provides statistics information of vxlan Static route per vni per vrf on the system.")
_CnvoVNetVrfStatsEntry_Object = MibTableRow
cnvoVNetVrfStatsEntry = _CnvoVNetVrfStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6, 1)
)
cnvoVNetVrfStatsEntry.setIndexNames(
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVrfStatsVrfName"),
    (0, "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVrfStatsVni"),
)
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsEntry.setDescription("An entry containing statistics information for vxlan Static route per vni per vrf.")
_CnvoVNetVrfStatsVrfName_Type = SnmpAdminString
_CnvoVNetVrfStatsVrfName_Object = MibTableColumn
cnvoVNetVrfStatsVrfName = _CnvoVNetVrfStatsVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6, 1, 1),
    _CnvoVNetVrfStatsVrfName_Type()
)
cnvoVNetVrfStatsVrfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsVrfName.setDescription("This object indicates the VRF where traffic stats belongs to. The zero length value indicates the default")
_CnvoVNetVrfStatsVni_Type = Unsigned32
_CnvoVNetVrfStatsVni_Object = MibTableColumn
cnvoVNetVrfStatsVni = _CnvoVNetVrfStatsVni_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6, 1, 2),
    _CnvoVNetVrfStatsVni_Type()
)
cnvoVNetVrfStatsVni.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsVni.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsVni.setDescription("The vni number where the stats entry belongs to.")
_CnvoVNetVrfIngressPackets_Type = Counter64
_CnvoVNetVrfIngressPackets_Object = MibTableColumn
cnvoVNetVrfIngressPackets = _CnvoVNetVrfIngressPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6, 1, 3),
    _CnvoVNetVrfIngressPackets_Type()
)
cnvoVNetVrfIngressPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetVrfIngressPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfIngressPackets.setDescription("This object indicates the total number of ingress packets transmitted out of this virtual network.")
_CnvoVNetVrfIngressBytes_Type = Counter64
_CnvoVNetVrfIngressBytes_Object = MibTableColumn
cnvoVNetVrfIngressBytes = _CnvoVNetVrfIngressBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6, 1, 4),
    _CnvoVNetVrfIngressBytes_Type()
)
cnvoVNetVrfIngressBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetVrfIngressBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfIngressBytes.setDescription("This object indicates the total number of ingress bytes transmitted out of this virtual network.")
_CnvoVNetVrfEgressPackets_Type = Counter64
_CnvoVNetVrfEgressPackets_Object = MibTableColumn
cnvoVNetVrfEgressPackets = _CnvoVNetVrfEgressPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6, 1, 5),
    _CnvoVNetVrfEgressPackets_Type()
)
cnvoVNetVrfEgressPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetVrfEgressPackets.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfEgressPackets.setDescription("This object indicates the total number of egress packets transmitted out of this virtual network.")
_CnvoVNetVrfEgressBytes_Type = Counter64
_CnvoVNetVrfEgressBytes_Object = MibTableColumn
cnvoVNetVrfEgressBytes = _CnvoVNetVrfEgressBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 1, 1, 6, 1, 6),
    _CnvoVNetVrfEgressBytes_Type()
)
cnvoVNetVrfEgressBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnvoVNetVrfEgressBytes.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfEgressBytes.setDescription("This object indicates the total number of egress bytes transmitted out of this virtual network.")
_CnvoMIBConform_ObjectIdentity = ObjectIdentity
cnvoMIBConform = _CnvoMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2)
)
_CnvoMIBCompliances_ObjectIdentity = ObjectIdentity
cnvoMIBCompliances = _CnvoMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 1)
)
_CnvoMIBGroups_ObjectIdentity = ObjectIdentity
cnvoMIBGroups = _CnvoMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2)
)

# Managed Objects groups

cnvoNvoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 1)
)
cnvoNvoGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoEncapType"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoSourceInterface"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoConfiguredVni"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoStorageType"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoRowStatus"))
)
if mibBuilder.loadTexts:
    cnvoNvoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoGroup.setDescription("A collection of objects providing NVO information.")

cnvoVirtualNetworkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 2)
)
cnvoVirtualNetworkGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetIpMcastAddrType"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetIpMcastAddr"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVlan"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetArpSuppression"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetReplication"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetHostReachability"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVniType"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetIpVrfOrBridgeDomainName"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetRouterMacAddr"))
)
if mibBuilder.loadTexts:
    cnvoVirtualNetworkGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVirtualNetworkGroup.setDescription("A collection of objects providing VNI status information.")

cnvoPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 3)
)
cnvoPeerGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoPeerUpTime"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoPeerLearningSourceType"))
)
if mibBuilder.loadTexts:
    cnvoPeerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoPeerGroup.setDescription("A collection of objects providing NVO peer information.")

cnvoVirtualNetworkStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 4)
)
cnvoVirtualNetworkStatsGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetOutUnicastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetOutUnicastBytes"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetOutMulticastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetOutMulticastBytes"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetInUnicastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetInUnicastBytes"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetInMulticastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetInMulticastBytes"))
)
if mibBuilder.loadTexts:
    cnvoVirtualNetworkStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVirtualNetworkStatsGroup.setDescription("A collection of objects providing virtual network statistics information.")

cnvoNvoPerPeerOutUnicastStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 5)
)
cnvoNvoPerPeerOutUnicastStatsGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerOutUnicastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerOutUnicastBytes"))
)
if mibBuilder.loadTexts:
    cnvoNvoPerPeerOutUnicastStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPerPeerOutUnicastStatsGroup.setDescription("A collection of objects providing transmitted peer unicast statistics information.")

cnvoNvoPerPeerInUnicastStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 6)
)
cnvoNvoPerPeerInUnicastStatsGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerInUnicastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerInUnicastBytes"))
)
if mibBuilder.loadTexts:
    cnvoNvoPerPeerInUnicastStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPerPeerInUnicastStatsGroup.setDescription("A collection of objects providing received peer unicast statistics information.")

cnvoNvoPerPeerInMulticastStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 7)
)
cnvoNvoPerPeerInMulticastStatsGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerInMulticastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerInMulticastBytes"))
)
if mibBuilder.loadTexts:
    cnvoNvoPerPeerInMulticastStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPerPeerInMulticastStatsGroup.setDescription("A collection of objects providing received peer multicast statistics information.")

cnvoNvoPerPeerOutMulticastStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 8)
)
cnvoNvoPerPeerOutMulticastStatsGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerOutMulticastPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPeerOutMulticastBytes"))
)
if mibBuilder.loadTexts:
    cnvoNvoPerPeerOutMulticastStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoNvoPerPeerOutMulticastStatsGroup.setDescription("A collection of objects providing transmitted peer unicast statistics information.")

cnvoVNetVrfStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 2, 9)
)
cnvoVNetVrfStatsGroup.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVrfIngressPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVrfIngressBytes"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVrfEgressPackets"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVrfEgressBytes"))
)
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnvoVNetVrfStatsGroup.setDescription("A collection of objects providing vxlan Static Route traffic stats.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cnvoMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 820, 2, 1, 1)
)
cnvoMIBCompliance.setObjects(
      *(("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVirtualNetworkGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoPeerGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVirtualNetworkStatsGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPerPeerOutUnicastStatsGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPerPeerOutMulticastStatsGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPerPeerInUnicastStatsGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoNvoPerPeerInMulticastStatsGroup"),
        ("CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB", "cnvoVNetVrfStatsGroup"))
)
if mibBuilder.loadTexts:
    cnvoMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cnvoMIBCompliance.setDescription("The compliance statement for CISCO-NETWORK-VIRTUALIZATION- OVERLAY-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NETWORK-VIRTUALIZATION-OVERLAY-MIB",
    **{"ciscoNetworkVirtualizationOverlayMIB": ciscoNetworkVirtualizationOverlayMIB,
       "cnvoMIBNotifs": cnvoMIBNotifs,
       "cnvoMIBObjects": cnvoMIBObjects,
       "cnvoNvoObjects": cnvoNvoObjects,
       "cnvoNvoTable": cnvoNvoTable,
       "cnvoNvoEntry": cnvoNvoEntry,
       "cnvoNvoInstanceId": cnvoNvoInstanceId,
       "cnvoNvoEncapType": cnvoNvoEncapType,
       "cnvoNvoSourceInterface": cnvoNvoSourceInterface,
       "cnvoNvoConfiguredVni": cnvoNvoConfiguredVni,
       "cnvoNvoStorageType": cnvoNvoStorageType,
       "cnvoNvoRowStatus": cnvoNvoRowStatus,
       "cnvoVNetTable": cnvoVNetTable,
       "cnvoVNetEntry": cnvoVNetEntry,
       "cnvoVNetLocalVNetId": cnvoVNetLocalVNetId,
       "cnvoVNetIpMcastAddrType": cnvoVNetIpMcastAddrType,
       "cnvoVNetIpMcastAddr": cnvoVNetIpMcastAddr,
       "cnvoVNetVlan": cnvoVNetVlan,
       "cnvoVNetArpSuppression": cnvoVNetArpSuppression,
       "cnvoVNetReplication": cnvoVNetReplication,
       "cnvoVNetHostReachability": cnvoVNetHostReachability,
       "cnvoVNetVniType": cnvoVNetVniType,
       "cnvoVNetIpVrfOrBridgeDomainName": cnvoVNetIpVrfOrBridgeDomainName,
       "cnvoVNetRouterMacAddr": cnvoVNetRouterMacAddr,
       "cnvoPeerTable": cnvoPeerTable,
       "cnvoPeerEntry": cnvoPeerEntry,
       "cnvoPeerIpAddrType": cnvoPeerIpAddrType,
       "cnvoPeerIpAddr": cnvoPeerIpAddr,
       "cnvoPeerUpTime": cnvoPeerUpTime,
       "cnvoPeerLearningSourceType": cnvoPeerLearningSourceType,
       "cnvoVNetStatsTable": cnvoVNetStatsTable,
       "cnvoVNetStatsEntry": cnvoVNetStatsEntry,
       "cnvoVNetOutUnicastPackets": cnvoVNetOutUnicastPackets,
       "cnvoVNetOutUnicastBytes": cnvoVNetOutUnicastBytes,
       "cnvoVNetOutMulticastPackets": cnvoVNetOutMulticastPackets,
       "cnvoVNetOutMulticastBytes": cnvoVNetOutMulticastBytes,
       "cnvoVNetInUnicastPackets": cnvoVNetInUnicastPackets,
       "cnvoVNetInUnicastBytes": cnvoVNetInUnicastBytes,
       "cnvoVNetInMulticastPackets": cnvoVNetInMulticastPackets,
       "cnvoVNetInMulticastBytes": cnvoVNetInMulticastBytes,
       "cnvoNvoPeerStatsTable": cnvoNvoPeerStatsTable,
       "cnvoNvoPeerStatsEntry": cnvoNvoPeerStatsEntry,
       "cnvoNvoPeerOutUnicastPackets": cnvoNvoPeerOutUnicastPackets,
       "cnvoNvoPeerOutUnicastBytes": cnvoNvoPeerOutUnicastBytes,
       "cnvoNvoPeerOutMulticastPackets": cnvoNvoPeerOutMulticastPackets,
       "cnvoNvoPeerOutMulticastBytes": cnvoNvoPeerOutMulticastBytes,
       "cnvoNvoPeerInUnicastPackets": cnvoNvoPeerInUnicastPackets,
       "cnvoNvoPeerInUnicastBytes": cnvoNvoPeerInUnicastBytes,
       "cnvoNvoPeerInMulticastPackets": cnvoNvoPeerInMulticastPackets,
       "cnvoNvoPeerInMulticastBytes": cnvoNvoPeerInMulticastBytes,
       "cnvoVNetVrfStatsTable": cnvoVNetVrfStatsTable,
       "cnvoVNetVrfStatsEntry": cnvoVNetVrfStatsEntry,
       "cnvoVNetVrfStatsVrfName": cnvoVNetVrfStatsVrfName,
       "cnvoVNetVrfStatsVni": cnvoVNetVrfStatsVni,
       "cnvoVNetVrfIngressPackets": cnvoVNetVrfIngressPackets,
       "cnvoVNetVrfIngressBytes": cnvoVNetVrfIngressBytes,
       "cnvoVNetVrfEgressPackets": cnvoVNetVrfEgressPackets,
       "cnvoVNetVrfEgressBytes": cnvoVNetVrfEgressBytes,
       "cnvoMIBConform": cnvoMIBConform,
       "cnvoMIBCompliances": cnvoMIBCompliances,
       "cnvoMIBCompliance": cnvoMIBCompliance,
       "cnvoMIBGroups": cnvoMIBGroups,
       "cnvoNvoGroup": cnvoNvoGroup,
       "cnvoVirtualNetworkGroup": cnvoVirtualNetworkGroup,
       "cnvoPeerGroup": cnvoPeerGroup,
       "cnvoVirtualNetworkStatsGroup": cnvoVirtualNetworkStatsGroup,
       "cnvoNvoPerPeerOutUnicastStatsGroup": cnvoNvoPerPeerOutUnicastStatsGroup,
       "cnvoNvoPerPeerInUnicastStatsGroup": cnvoNvoPerPeerInUnicastStatsGroup,
       "cnvoNvoPerPeerInMulticastStatsGroup": cnvoNvoPerPeerInMulticastStatsGroup,
       "cnvoNvoPerPeerOutMulticastStatsGroup": cnvoNvoPerPeerOutMulticastStatsGroup,
       "cnvoVNetVrfStatsGroup": cnvoVNetVrfStatsGroup}
)
