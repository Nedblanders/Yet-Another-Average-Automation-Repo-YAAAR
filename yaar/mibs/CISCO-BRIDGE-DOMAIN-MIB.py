# SNMP MIB module (CISCO-BRIDGE-DOMAIN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BRIDGE-DOMAIN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:15 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoBridgeDomainMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642)
)
if mibBuilder.loadTexts:
    ciscoBridgeDomainMIB.setRevisions(
        ("2007-12-29 00:00",
         "2007-12-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBridgeDomainMIB.setLastUpdated("200712290000Z")
if mibBuilder.loadTexts:
    ciscoBridgeDomainMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBridgeDomainMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ethermibs@cisco.com")
if mibBuilder.loadTexts:
    ciscoBridgeDomainMIB.setDescription("A bridge domain is one of the means by which it is possible to define a broadcast domain on a bridging device. It is an alternative to 802.1D bridge-groups and to 802.1Q VLAN bridging. Bridge domain is the service specification, and specifies the broadcast domain number on which this frame of this particular service instance must be made available on. The physical and virtual interfaces that can comprise a bridge domain are heterogeneous in nature comprising Ethernet service instances, WAN Virtual Circuit for ATM or Frame Relay and VFIs. However, the frame encapsulations for all interface types are essentially Ethernet. Without bridge-domains, VLANs would have to be globally unique per device and one would only be restricted to the theoretical maximum of 4095 VLANs for single tagged traffic. However with the introduction of bridge-domains, one can associate a service instance with a bridge-domain and all service instances in the same bridge-domain form a broadcast domain. Bridge-domain ID determines the broadcast domain and the VLAN id is merely used to match and map traffic. With bridge domain feature configured VLAN IDs would be unique per interface only and not globally. Thus bridge domains make VLAN ids have only local significance per port Differences between Bridge Domains and 802.1AD Bridges: ======================================================= 1. Scope of the VLAN technology which uses 802.1 AD is global to the box. But in case of Bridge domain, the scope of vlan is local to interface 2. Switchport 802.1AD restricts the number of broadcast domain on a box to 4095. However, with Bridge domains, we can have up to 16k broadcast domain. 3. Under a single Bridge domain service instance, there can be flexible service mapping criterion.(i.e match based on outer vlan, outer cos, inner vlan, inner cos and payload ethertype). Whereas in case of switch port 802.1AD/dot1q this is not supported. Similarities between Bridge Domains and 802.1AD Bridges: ======================================================= 1. Both use the same MAC address lookup for forwarding. 2. Both work with protocols like STP, DTP etc. 3. Both of them classify 'ports' in a system into Bridges/Bridge Domains. Ethernet service instance is the instantiation of an Ethernet virtual circuit on a given port on a given router. In other words, an Ethernet service instance is an object that holds information about the layer 2 service that is being offered on a given port of a given router as part of a given Ethernet virtual circuit. Bridge domains feature is currently supported on ethernet service instances only and can be later extented to other interfaces like ATM and Frame Relay. This MIB helps the network management personnel to find out the details of various broadcast domains configured in the network. Definition of terms and acronyms: ATM: Asynchronous Transfer mode BD: Bridge Domain C-mac: Customer MAC EVC: Ethernet Virtual Circuit FR: Frame Relay SH: Split Horizon VFI: Virtual Forwarding Instance VLAN: Virtual Local Area Network WAN: Wide Area Network")


# Types definitions


# TEXTUAL-CONVENTIONS



class CbdType(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("ether", 2),
          ("atmVc", 3),
          ("frVc", 4))
    )

    if mibBuilder.loadTexts:
        description = "Defines the different types of bridge domain members: 'other': none of the following 'ether': Ethernet Service Instance 'atmVc': ATM Virtual connection 'frVc': Frame Relay Virtual Connection"


# MIB Managed Objects in the order of their OIDs

_CiscoBdMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoBdMIBNotifications = _CiscoBdMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 0)
)
_CiscoBdNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoBdNotificationPrefix = _CiscoBdNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 0, 0)
)
_CiscoBdMIBObjects_ObjectIdentity = ObjectIdentity
ciscoBdMIBObjects = _CiscoBdMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1)
)
_CbdSystemInfo_ObjectIdentity = ObjectIdentity
cbdSystemInfo = _CbdSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 1)
)
_CbdMembersConfigured_Type = Unsigned32
_CbdMembersConfigured_Object = MibScalar
cbdMembersConfigured = _CbdMembersConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 1, 1),
    _CbdMembersConfigured_Type()
)
cbdMembersConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbdMembersConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cbdMembersConfigured.setDescription("This object indicates the number of bridge domain members configured on this bridge domain.")
_CbdMemberInfo_ObjectIdentity = ObjectIdentity
cbdMemberInfo = _CbdMemberInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2)
)
_CbdMemberInfoTable_Object = MibTable
cbdMemberInfoTable = _CbdMemberInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cbdMemberInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberInfoTable.setDescription("This table provides the bridge domain member attributes of the members currently configured for each bridge domain.")
_CbdMemberInfoEntry_Object = MibTableRow
cbdMemberInfoEntry = _CbdMemberInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1)
)
cbdMemberInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-BRIDGE-DOMAIN-MIB", "cbdSIIndex"),
)
if mibBuilder.loadTexts:
    cbdMemberInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberInfoEntry.setDescription("A conceptual row in cbdMemberInfoTable. This is indexed by ifIndex and cbdSIIndex. Each row is created when a bridge domain member is configured under a service instance.")


class _CbdSIIndex_Type(Unsigned32):
    """Custom type cbdSIIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CbdSIIndex_Type.__name__ = "Unsigned32"
_CbdSIIndex_Object = MibTableColumn
cbdSIIndex = _CbdSIIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 1),
    _CbdSIIndex_Type()
)
cbdSIIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cbdSIIndex.setStatus("current")
if mibBuilder.loadTexts:
    cbdSIIndex.setDescription("This object indicates an arbitary index that uniquely identifies the Service Instance to which this bridge domain member belongs to.")


class _CbdMemberType_Type(CbdType):
    """Custom type cbdMemberType based on CbdType"""
    defaultValue = 1


_CbdMemberType_Type.__name__ = "CbdType"
_CbdMemberType_Object = MibTableColumn
cbdMemberType = _CbdMemberType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 2),
    _CbdMemberType_Type()
)
cbdMemberType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbdMemberType.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberType.setDescription("This object identifies the type of the bridge domain member like ATM VC, Frame Relay VC, or Ethernet service.")


class _CbdMemberOperState_Type(Integer32):
    """Custom type cbdMemberOperState based on Integer32"""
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
          ("up", 2),
          ("down", 3))
    )


_CbdMemberOperState_Type.__name__ = "Integer32"
_CbdMemberOperState_Object = MibTableColumn
cbdMemberOperState = _CbdMemberOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 3),
    _CbdMemberOperState_Type()
)
cbdMemberOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbdMemberOperState.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberOperState.setDescription("This object indicates the operational state of the bridge domain Member. Operational state of the Bridge domain member is same as the operational state of the underlying service instance. Bridge domain members are configured under service instances and multiple service instances can be attached to a single physical interface defining various kinds of services. Bridge domain members have many to one relationship with interface Indexes. When ifOperStatus of the underlying interface is down, the state of cbdMemberOperState should be down. When ifOperStatus of the underlying interface is up, cbdMemberOperState can be either up or down based on the state of underlying service instance. 'unknown': the bridge domain member is an unknown state. 'up': the bridge domain member is fully operational and able to bridge the traffic. This means that both the physical interface and the underlying service instance are administratively up. 'down': the Bridge Domain member is down and not capable of bridging. This state means either the underlying service instance is down or the interface is down.")


class _CbdMemberAdminState_Type(Integer32):
    """Custom type cbdMemberAdminState based on Integer32"""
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
          ("up", 2),
          ("down", 3))
    )


_CbdMemberAdminState_Type.__name__ = "Integer32"
_CbdMemberAdminState_Object = MibTableColumn
cbdMemberAdminState = _CbdMemberAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 4),
    _CbdMemberAdminState_Type()
)
cbdMemberAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbdMemberAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberAdminState.setDescription("This object indicates the administrative state of the bridge domain Member. Admin state of the Bridge domain member is same as the admin state of the underlying service instance. Bridge domain members are configured under service instances and multiple service instances can be attached to a single physical interface defining various kinds of services. Bridge Domain members have many to one relationship with interface Indexes. When ifAdminStatus of the unerlying interface is down the state of cbdMemberAdminState should be down. When ifOperStatus of the underlying interface is up cbdMemberAdminState can be either up or down based on the state of underlying service instance. 'unknown': the bridge domain member is in unknown administrative state. 'up': the Bridge Domain member is administratively up. This means that both the physical interface and the underlying service instance are administratively up. 'admindown': the Bridge Domain member is down as it is administratively configured to be down and is not capable of bridging. This means that either the underlying service instance is configured as administratively down or the physical interface is configured as administratively down.")
_CbdMemberSplitHorizon_Type = TruthValue
_CbdMemberSplitHorizon_Object = MibTableColumn
cbdMemberSplitHorizon = _CbdMemberSplitHorizon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 5),
    _CbdMemberSplitHorizon_Type()
)
cbdMemberSplitHorizon.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbdMemberSplitHorizon.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberSplitHorizon.setDescription("This object indicates whether split horizon is configured on this bridge domain member.")


class _CbdMemberSplitHorizonNum_Type(Unsigned32):
    """Custom type cbdMemberSplitHorizonNum based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CbdMemberSplitHorizonNum_Type.__name__ = "Unsigned32"
_CbdMemberSplitHorizonNum_Object = MibTableColumn
cbdMemberSplitHorizonNum = _CbdMemberSplitHorizonNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 6),
    _CbdMemberSplitHorizonNum_Type()
)
cbdMemberSplitHorizonNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbdMemberSplitHorizonNum.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberSplitHorizonNum.setDescription("This object indicates the split horizon number if configured on the bridge domain member. Split horizon is used to avoid sending traffic between interfaces. Frames are not forwarded to the members belonging to the same split horizon group.")


class _CbdMemberStorageType_Type(StorageType):
    """Custom type cbdMemberStorageType based on StorageType"""
    defaultValue = 3


_CbdMemberStorageType_Type.__name__ = "StorageType"
_CbdMemberStorageType_Object = MibTableColumn
cbdMemberStorageType = _CbdMemberStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 7),
    _CbdMemberStorageType_Type()
)
cbdMemberStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbdMemberStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberStorageType.setDescription("This object specifies the storage type of this conceptual row. This object can only have a value 'nonVolatile'. Other values are not applicable for this conceptual row and are not supported.")


class _CbdMemberStatus_Type(RowStatus):
    """Custom type cbdMemberStatus based on RowStatus"""
    defaultValue = 1


_CbdMemberStatus_Type.__name__ = "RowStatus"
_CbdMemberStatus_Object = MibTableColumn
cbdMemberStatus = _CbdMemberStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 8),
    _CbdMemberStatus_Type()
)
cbdMemberStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbdMemberStatus.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberStatus.setDescription("This object enables the SNMP agent to create, modify, and delete rows in the cbdMemberInfoTable.")
_CbdMembercMac_Type = TruthValue
_CbdMembercMac_Object = MibTableColumn
cbdMembercMac = _CbdMembercMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 1, 2, 1, 1, 9),
    _CbdMembercMac_Type()
)
cbdMembercMac.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbdMembercMac.setStatus("current")
if mibBuilder.loadTexts:
    cbdMembercMac.setDescription("This object indicates if cmac is configured on this bridge domain member. Cmac denotes if this bridge domain is configured as a customer domain.")
_CiscoBdMIBConformance_ObjectIdentity = ObjectIdentity
ciscoBdMIBConformance = _CiscoBdMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 2)
)
_CiscoBdMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoBdMIBCompliances = _CiscoBdMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 2, 1)
)
_CiscoBdMIBGroups_ObjectIdentity = ObjectIdentity
ciscoBdMIBGroups = _CiscoBdMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 2, 2)
)

# Managed Objects groups

cbdSystemInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 2, 2, 1)
)
cbdSystemInfoGroup.setObjects(
    ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMembersConfigured")
)
if mibBuilder.loadTexts:
    cbdSystemInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cbdSystemInfoGroup.setDescription("This group contain information about bridge domain.")

cbdMemberInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 2, 2, 2)
)
cbdMemberInfoGroup.setObjects(
      *(("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberType"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberOperState"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberAdminState"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberSplitHorizon"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberSplitHorizonNum"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberStorageType"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberStatus"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMembercMac"))
)
if mibBuilder.loadTexts:
    cbdMemberInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cbdMemberInfoGroup.setDescription("This group contain information related to bridge domain members.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoBdMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 642, 2, 1, 1)
)
ciscoBdMIBComplianceRev1.setObjects(
      *(("CISCO-BRIDGE-DOMAIN-MIB", "cbdSystemInfoGroup"),
        ("CISCO-BRIDGE-DOMAIN-MIB", "cbdMemberInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoBdMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBdMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-BRIDGE-DOMAIN-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BRIDGE-DOMAIN-MIB",
    **{"CbdType": CbdType,
       "ciscoBridgeDomainMIB": ciscoBridgeDomainMIB,
       "ciscoBdMIBNotifications": ciscoBdMIBNotifications,
       "ciscoBdNotificationPrefix": ciscoBdNotificationPrefix,
       "ciscoBdMIBObjects": ciscoBdMIBObjects,
       "cbdSystemInfo": cbdSystemInfo,
       "cbdMembersConfigured": cbdMembersConfigured,
       "cbdMemberInfo": cbdMemberInfo,
       "cbdMemberInfoTable": cbdMemberInfoTable,
       "cbdMemberInfoEntry": cbdMemberInfoEntry,
       "cbdSIIndex": cbdSIIndex,
       "cbdMemberType": cbdMemberType,
       "cbdMemberOperState": cbdMemberOperState,
       "cbdMemberAdminState": cbdMemberAdminState,
       "cbdMemberSplitHorizon": cbdMemberSplitHorizon,
       "cbdMemberSplitHorizonNum": cbdMemberSplitHorizonNum,
       "cbdMemberStorageType": cbdMemberStorageType,
       "cbdMemberStatus": cbdMemberStatus,
       "cbdMembercMac": cbdMembercMac,
       "ciscoBdMIBConformance": ciscoBdMIBConformance,
       "ciscoBdMIBCompliances": ciscoBdMIBCompliances,
       "ciscoBdMIBComplianceRev1": ciscoBdMIBComplianceRev1,
       "ciscoBdMIBGroups": ciscoBdMIBGroups,
       "cbdSystemInfoGroup": cbdSystemInfoGroup,
       "cbdMemberInfoGroup": cbdMemberInfoGroup}
)
