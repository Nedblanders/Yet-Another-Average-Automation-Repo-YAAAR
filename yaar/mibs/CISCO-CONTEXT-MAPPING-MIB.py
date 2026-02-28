# SNMP MIB module (CISCO-CONTEXT-MAPPING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CONTEXT-MAPPING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:06 2026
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

(CiscoBridgeDomain,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoBridgeDomain")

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
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoContextMappingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 468)
)
if mibBuilder.loadTexts:
    ciscoContextMappingMIB.setRevisions(
        ("2008-11-22 00:00",
         "2008-05-30 00:00",
         "2008-02-01 00:00",
         "2005-03-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoContextMappingMIB.setLastUpdated("200811220000Z")
if mibBuilder.loadTexts:
    ciscoContextMappingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoContextMappingMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoContextMappingMIB.setDescription("A single SNMP agent sometimes needs to support multiple instances of the same MIB module, and does so through the use of multiple SNMP contexts. This typically occurs because the technology has evolved to have extra dimension(s), i.e., one or more extra data and/or identifier values which are different in the different contexts, but were not defined in INDEX clause(s) of the original MIB module. In such cases, network management applications need to know the specific data/identifier values in each context, and this MIB module provides mapping tables which contain that information. Within a network there can be multiple Virtual Private Networks (VPNs) configured using Virtual Routing and Forwarding Instances (VRFs). Within a VPN there can be multiple topologies when Multi-topology Routing (MTR) is used. Also, Interior Gateway Protocols (IGPs) can have multiple protocol instances running on the device. A network can have multiple broadcast domains configured using Bridge Domain Identifiers. With MTR routing, VRFs, and Bridge domains, a router now needs to support multiple instances of several existing MIB modules, and this can be achieved if the router's SNMP agent provides access to each instance of the same MIB module via a different SNMP context (see Section 3.1.1 of RFC 3411). For MTR routing, VRFs, and Bridge domains, a different SNMP context is needed depending on one or more of the following: the VRF, the topology-identifier, the routing protocol instance, and the bridge domain identifier. In other words, the router's management information can be accessed through multiple SNMP contexts where each such context represents a specific VRF, a specific topology-identifier, a specific routing protocol instance and/or a bridge domain identifier. This MIB module provides a mapping of each such SNMP context to the corresponding VRF, the corresponding topology, the corresponding routing protocol instance, and the corresponding bridge domain identifier. Some SNMP contexts are independent of VRFs, independent of a topology, independent of a routing protocol instance, or independent of a bridge domain and in such a case, the mapping is to the zero length string. With the Cisco package licensing strategy, the features available in the image are grouped into multiple packages and each packages can be managed to operate at different feature levels based on the available license. This MIB module provides option to associate an SNMP context to a feature package group. This will allow manageability of license MIB objects specific to a feature package group. As technology evolves more we may need additional identifiers to identify the context. Then we would need to add those additional identifiers into the mapping.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CContextMappingMIBObjects_ObjectIdentity = ObjectIdentity
cContextMappingMIBObjects = _CContextMappingMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1)
)
_CContextMappingTable_Object = MibTable
cContextMappingTable = _CContextMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1)
)
if mibBuilder.loadTexts:
    cContextMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingTable.setDescription("This table contains information on which cContextMappingVacmContextName is mapped to which VRF, topology, and routing protocol instance. This table is indexed by SNMP VACM context. Configuring a row in this table for an SNMP context does not require that the context be already defined, i.e., a row can be created in this table for a context before the corresponding row is created in RFC 3415's vacmContextTable. To create a row in this table, a manager must set cContextMappingRowStatus to either 'createAndGo' or 'createAndWait'. To delete a row in this table, a manager must set cContextMappingRowStatus to 'destroy'.")
_CContextMappingEntry_Object = MibTableRow
cContextMappingEntry = _CContextMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1, 1)
)
cContextMappingEntry.setIndexNames(
    (0, "CISCO-CONTEXT-MAPPING-MIB", "cContextMappingVacmContextName"),
)
if mibBuilder.loadTexts:
    cContextMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingEntry.setDescription("Information relating to a single mapping of cContextMappingVacmContextName to the corresponding VRF, the corresponding topology, and the corresponding routing protocol instance.")


class _CContextMappingVacmContextName_Type(SnmpAdminString):
    """Custom type cContextMappingVacmContextName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CContextMappingVacmContextName_Type.__name__ = "SnmpAdminString"
_CContextMappingVacmContextName_Object = MibTableColumn
cContextMappingVacmContextName = _CContextMappingVacmContextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1, 1, 1),
    _CContextMappingVacmContextName_Type()
)
cContextMappingVacmContextName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cContextMappingVacmContextName.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingVacmContextName.setDescription("The vacmContextName given to the SNMP context. This is a human readable name identifying a particular SNMP VACM context at a particular SNMP entity. The empty contextName (zero length) represents the default context.")


class _CContextMappingVrfName_Type(SnmpAdminString):
    """Custom type cContextMappingVrfName based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CContextMappingVrfName_Type.__name__ = "SnmpAdminString"
_CContextMappingVrfName_Object = MibTableColumn
cContextMappingVrfName = _CContextMappingVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1, 1, 2),
    _CContextMappingVrfName_Type()
)
cContextMappingVrfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingVrfName.setDescription("The value of an instance of this object identifies the name given to the VRF to which the SNMP context is mapped to. This is typically a human-readable string. This is the same ASCII string used in the router's console interface to refer to this VRF. When the value of this object is the zero length string it indicates that the SNMP context is independent of any VRF.")


class _CContextMappingTopologyName_Type(SnmpAdminString):
    """Custom type cContextMappingTopologyName based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CContextMappingTopologyName_Type.__name__ = "SnmpAdminString"
_CContextMappingTopologyName_Object = MibTableColumn
cContextMappingTopologyName = _CContextMappingTopologyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1, 1, 3),
    _CContextMappingTopologyName_Type()
)
cContextMappingTopologyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingTopologyName.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingTopologyName.setDescription("The value of an instance of this object identifies the name given to the topology to which the SNMP context is mapped to. This is typically a human-readable string. This is the same ASCII string used in the router's console interface to refer to this topology. When the value of this object is the zero length string it indicates that the SNMP context is independent of any topology.")


class _CContextMappingProtoInstName_Type(SnmpAdminString):
    """Custom type cContextMappingProtoInstName based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CContextMappingProtoInstName_Type.__name__ = "SnmpAdminString"
_CContextMappingProtoInstName_Object = MibTableColumn
cContextMappingProtoInstName = _CContextMappingProtoInstName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1, 1, 4),
    _CContextMappingProtoInstName_Type()
)
cContextMappingProtoInstName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingProtoInstName.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingProtoInstName.setDescription("The value of an instance of this object identifies the name given to the protocol instance to which the SNMP context is mapped to. This is typically a human-readable string. This is the same ASCII string used in the router's console interface to refer to this protocol instance. When the value of this object is the zero length string it indicates that the SNMP context is independent of any protocol instance.")


class _CContextMappingStorageType_Type(StorageType):
    """Custom type cContextMappingStorageType based on StorageType"""
    defaultValue = 3


_CContextMappingStorageType_Type.__name__ = "StorageType"
_CContextMappingStorageType_Object = MibTableColumn
cContextMappingStorageType = _CContextMappingStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1, 1, 5),
    _CContextMappingStorageType_Type()
)
cContextMappingStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CContextMappingRowStatus_Type = RowStatus
_CContextMappingRowStatus_Object = MibTableColumn
cContextMappingRowStatus = _CContextMappingRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 1, 1, 6),
    _CContextMappingRowStatus_Type()
)
cContextMappingRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingRowStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table.")
_CContextMappingBridgeDomainTable_Object = MibTable
cContextMappingBridgeDomainTable = _CContextMappingBridgeDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 2)
)
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainTable.setDescription("This table contains information on which cContextMappingVacmContextName is mapped to which bridge domain. A Bridge Domain is one of the means by which it is possible to define an Ethernet broadcast domain on a bridging device. A network can have multiple broadcast domains configured. This table helps the network management personnel to find out the details of various broadcast domains configured in the network. An entry need to exist in cContextMappingTable, to create an entry in this table.")
_CContextMappingBridgeDomainEntry_Object = MibTableRow
cContextMappingBridgeDomainEntry = _CContextMappingBridgeDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 2, 1)
)
cContextMappingBridgeDomainEntry.setIndexNames(
    (0, "CISCO-CONTEXT-MAPPING-MIB", "cContextMappingVacmContextName"),
)
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainEntry.setDescription("Information relating to a single mapping of cContextMappingVacmContextName to the corresponding bridge domain. To create a row in this table, a manager must set cContextMappingBridgeDomainRowStatus to either 'createAndGo' or 'createAndWait'. To delete a row in this table, a manager must set cContextMappingBridgeDomainRowStatus to 'destroy'.")
_CContextMappingBridgeDomainIdentifier_Type = CiscoBridgeDomain
_CContextMappingBridgeDomainIdentifier_Object = MibTableColumn
cContextMappingBridgeDomainIdentifier = _CContextMappingBridgeDomainIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 2, 1, 1),
    _CContextMappingBridgeDomainIdentifier_Type()
)
cContextMappingBridgeDomainIdentifier.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainIdentifier.setReference("CISCO-BRIDGE-DOMAIN-MIB")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainIdentifier.setDescription("The value of an instance of this object identifies the bridge domain to which the SNMP context is mapped to.")


class _CContextMappingBridgeDomainStorageType_Type(StorageType):
    """Custom type cContextMappingBridgeDomainStorageType based on StorageType"""
    defaultValue = 3


_CContextMappingBridgeDomainStorageType_Type.__name__ = "StorageType"
_CContextMappingBridgeDomainStorageType_Object = MibTableColumn
cContextMappingBridgeDomainStorageType = _CContextMappingBridgeDomainStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 2, 1, 2),
    _CContextMappingBridgeDomainStorageType_Type()
)
cContextMappingBridgeDomainStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CContextMappingBridgeDomainRowStatus_Type = RowStatus
_CContextMappingBridgeDomainRowStatus_Object = MibTableColumn
cContextMappingBridgeDomainRowStatus = _CContextMappingBridgeDomainRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 2, 1, 3),
    _CContextMappingBridgeDomainRowStatus_Type()
)
cContextMappingBridgeDomainRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainRowStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table.")
_CContextMappingBridgeInstanceTable_Object = MibTable
cContextMappingBridgeInstanceTable = _CContextMappingBridgeInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 3)
)
if mibBuilder.loadTexts:
    cContextMappingBridgeInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstanceTable.setReference("BRIDGE-MIB")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstanceTable.setDescription("This table contains information on mapping between cContextMappingVacmContextName and bridge instance. Bridge instance is an instance of a physical or logical bridge which has unique bridge-id. If an entry is deleted from cContextMappingTable, the corresponding entry in this table will also get deleted. If an entry needs to be created in this table, the corresponding entry must exist in cContextMappingTable.")
_CContextMappingBridgeInstanceEntry_Object = MibTableRow
cContextMappingBridgeInstanceEntry = _CContextMappingBridgeInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 3, 1)
)
cContextMappingBridgeInstanceEntry.setIndexNames(
    (0, "CISCO-CONTEXT-MAPPING-MIB", "cContextMappingVacmContextName"),
)
if mibBuilder.loadTexts:
    cContextMappingBridgeInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstanceEntry.setDescription("Information relating to a single mapping of cContextMappingVacmContextName to the corresponding bridge instance. To create a row in this table, a manager must set cContextMappingBridgeInstRowStatus to either 'createAndGo' or 'createAndWait'. To delete a row in this table, a manager must set cContextMappingBridgeInstRowStatus to 'destroy'.")
_CContextMappingBridgeInstName_Type = SnmpAdminString
_CContextMappingBridgeInstName_Object = MibTableColumn
cContextMappingBridgeInstName = _CContextMappingBridgeInstName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 3, 1, 1),
    _CContextMappingBridgeInstName_Type()
)
cContextMappingBridgeInstName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstName.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstName.setDescription("The object identifies the name given to bridge instance to which the SNMP context is mapped to. Value of this object cannot be changed when the RowStatus object in the same row is 'active'. This is typically a human-readable string. This is the same ASCII string used in the router's console interface to refer to this bridge instance. When the value of this object is a zero length string, it indicates that the SNMP context is independent of any bridge instances.")


class _CContextMappingBridgeInstStorageType_Type(StorageType):
    """Custom type cContextMappingBridgeInstStorageType based on StorageType"""
    defaultValue = 3


_CContextMappingBridgeInstStorageType_Type.__name__ = "StorageType"
_CContextMappingBridgeInstStorageType_Object = MibTableColumn
cContextMappingBridgeInstStorageType = _CContextMappingBridgeInstStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 3, 1, 2),
    _CContextMappingBridgeInstStorageType_Type()
)
cContextMappingBridgeInstStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstStorageType.setDescription("The storage type for this conceptual row. Value of this object cannot be changed when the RowStatus object in the same row is 'active'. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CContextMappingBridgeInstRowStatus_Type = RowStatus
_CContextMappingBridgeInstRowStatus_Object = MibTableColumn
cContextMappingBridgeInstRowStatus = _CContextMappingBridgeInstRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 3, 1, 3),
    _CContextMappingBridgeInstRowStatus_Type()
)
cContextMappingBridgeInstRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstRowStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table.")
_CContextMappingLicenseGroupTable_Object = MibTable
cContextMappingLicenseGroupTable = _CContextMappingLicenseGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 4)
)
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupTable.setDescription("This table contains information on which cContextMappingVacmContextName is mapped to which License Group. Group level licensing is used where each Technology Package is enabled via a License.")
_CContextMappingLicenseGroupEntry_Object = MibTableRow
cContextMappingLicenseGroupEntry = _CContextMappingLicenseGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 4, 1)
)
cContextMappingLicenseGroupEntry.setIndexNames(
    (0, "CISCO-CONTEXT-MAPPING-MIB", "cContextMappingVacmContextName"),
)
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupEntry.setDescription("Information relating to a single mapping of CContextMappingVacmContextName to the corresponding License Group.")


class _CContextMappingLicenseGroupName_Type(SnmpAdminString):
    """Custom type cContextMappingLicenseGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CContextMappingLicenseGroupName_Type.__name__ = "SnmpAdminString"
_CContextMappingLicenseGroupName_Object = MibTableColumn
cContextMappingLicenseGroupName = _CContextMappingLicenseGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 4, 1, 1),
    _CContextMappingLicenseGroupName_Type()
)
cContextMappingLicenseGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupName.setDescription("The value of an instance of this object identifies the name given to the Group to which the SNMP context is mapped. Feature sets from all groups will be combined to form universal image. User can configure multiple groups as needed. For example: In Next generation ISRs will use the universal image package level licensing model for its licensing need. Each group has the feature set needed for that specific technology. Feature sets from different groups are combined to form universal image and each feature set for a group can be enabled using a valid license key. There will be a base level ipbase package in which the router boots with out any license key. The following are the different Technology Groups. 1.crypto 2.data 3.ip 4.legacy 5.novpn-security 6.security 7.uc")


class _CContextMappingLicenseGroupStorageType_Type(StorageType):
    """Custom type cContextMappingLicenseGroupStorageType based on StorageType"""
    defaultValue = 3


_CContextMappingLicenseGroupStorageType_Type.__name__ = "StorageType"
_CContextMappingLicenseGroupStorageType_Object = MibTableColumn
cContextMappingLicenseGroupStorageType = _CContextMappingLicenseGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 4, 1, 2),
    _CContextMappingLicenseGroupStorageType_Type()
)
cContextMappingLicenseGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CContextMappingLicenseGroupRowStatus_Type = RowStatus
_CContextMappingLicenseGroupRowStatus_Object = MibTableColumn
cContextMappingLicenseGroupRowStatus = _CContextMappingLicenseGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 1, 4, 1, 3),
    _CContextMappingLicenseGroupRowStatus_Type()
)
cContextMappingLicenseGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupRowStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table.")
_CContextMappingMIBConformance_ObjectIdentity = ObjectIdentity
cContextMappingMIBConformance = _CContextMappingMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2)
)
_CContextMappingMIBCompliances_ObjectIdentity = ObjectIdentity
cContextMappingMIBCompliances = _CContextMappingMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 1)
)
_CContextMappingMIBGroups_ObjectIdentity = ObjectIdentity
cContextMappingMIBGroups = _CContextMappingMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 2)
)

# Managed Objects groups

cContextMappingDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 2, 1)
)
cContextMappingDataGroup.setObjects(
      *(("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingVrfName"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingTopologyName"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingProtoInstName"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingStorageType"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingRowStatus"))
)
if mibBuilder.loadTexts:
    cContextMappingDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingDataGroup.setDescription("The collection of objects providing the context mapping data between the SNMP context to the corresponding VRF, the corresponding topology, and the corresponding routing protocol instance.")

cContextMappingBridgeDomainDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 2, 2)
)
cContextMappingBridgeDomainDataGroup.setObjects(
      *(("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeDomainIdentifier"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeDomainStorageType"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeDomainRowStatus"))
)
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeDomainDataGroup.setDescription("The collection of objects providing the context mapping data between the SNMP context to the corresponding bridge domain.")

cContextMappingBridgeInstanceDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 2, 3)
)
cContextMappingBridgeInstanceDataGroup.setObjects(
      *(("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeInstName"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeInstStorageType"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeInstRowStatus"))
)
if mibBuilder.loadTexts:
    cContextMappingBridgeInstanceDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingBridgeInstanceDataGroup.setDescription("The collection of objects providing the context mapping data between the SNMP context to the corresponding bridge instance.")

cContextMappingLicenseGroupDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 2, 4)
)
cContextMappingLicenseGroupDataGroup.setObjects(
      *(("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingLicenseGroupName"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingLicenseGroupStorageType"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingLicenseGroupStorageType"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingLicenseGroupRowStatus"))
)
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    cContextMappingLicenseGroupDataGroup.setDescription("The collection of objects providing the context mapping data between the SNMP context to the corresponding LicenseGroupName.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cContextMappingMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 1, 1)
)
cContextMappingMIBCompliance.setObjects(
    ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingDataGroup")
)
if mibBuilder.loadTexts:
    cContextMappingMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cContextMappingMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-CONTEXT-MAPPING-MIB.")

cContextMappingMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 1, 2)
)
cContextMappingMIBComplianceRev1.setObjects(
      *(("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingDataGroup"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeDomainDataGroup"))
)
if mibBuilder.loadTexts:
    cContextMappingMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cContextMappingMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-CONTEXT-MAPPING-MIB. This compliance statement is superceded by cContextMappingMIBComplianceRev2.")

cContextMappingMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 1, 3)
)
cContextMappingMIBComplianceRev2.setObjects(
      *(("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingDataGroup"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeDomainDataGroup"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeInstanceDataGroup"))
)
if mibBuilder.loadTexts:
    cContextMappingMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cContextMappingMIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-CONTEXT-MAPPING-MIB.")

cContextMappingMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 468, 2, 1, 4)
)
cContextMappingMIBComplianceRev3.setObjects(
      *(("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingDataGroup"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeDomainDataGroup"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingBridgeInstanceDataGroup"),
        ("CISCO-CONTEXT-MAPPING-MIB", "cContextMappingLicenseGroupDataGroup"))
)
if mibBuilder.loadTexts:
    cContextMappingMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cContextMappingMIBComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO-CONTEXT-MAPPING-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CONTEXT-MAPPING-MIB",
    **{"ciscoContextMappingMIB": ciscoContextMappingMIB,
       "cContextMappingMIBObjects": cContextMappingMIBObjects,
       "cContextMappingTable": cContextMappingTable,
       "cContextMappingEntry": cContextMappingEntry,
       "cContextMappingVacmContextName": cContextMappingVacmContextName,
       "cContextMappingVrfName": cContextMappingVrfName,
       "cContextMappingTopologyName": cContextMappingTopologyName,
       "cContextMappingProtoInstName": cContextMappingProtoInstName,
       "cContextMappingStorageType": cContextMappingStorageType,
       "cContextMappingRowStatus": cContextMappingRowStatus,
       "cContextMappingBridgeDomainTable": cContextMappingBridgeDomainTable,
       "cContextMappingBridgeDomainEntry": cContextMappingBridgeDomainEntry,
       "cContextMappingBridgeDomainIdentifier": cContextMappingBridgeDomainIdentifier,
       "cContextMappingBridgeDomainStorageType": cContextMappingBridgeDomainStorageType,
       "cContextMappingBridgeDomainRowStatus": cContextMappingBridgeDomainRowStatus,
       "cContextMappingBridgeInstanceTable": cContextMappingBridgeInstanceTable,
       "cContextMappingBridgeInstanceEntry": cContextMappingBridgeInstanceEntry,
       "cContextMappingBridgeInstName": cContextMappingBridgeInstName,
       "cContextMappingBridgeInstStorageType": cContextMappingBridgeInstStorageType,
       "cContextMappingBridgeInstRowStatus": cContextMappingBridgeInstRowStatus,
       "cContextMappingLicenseGroupTable": cContextMappingLicenseGroupTable,
       "cContextMappingLicenseGroupEntry": cContextMappingLicenseGroupEntry,
       "cContextMappingLicenseGroupName": cContextMappingLicenseGroupName,
       "cContextMappingLicenseGroupStorageType": cContextMappingLicenseGroupStorageType,
       "cContextMappingLicenseGroupRowStatus": cContextMappingLicenseGroupRowStatus,
       "cContextMappingMIBConformance": cContextMappingMIBConformance,
       "cContextMappingMIBCompliances": cContextMappingMIBCompliances,
       "cContextMappingMIBCompliance": cContextMappingMIBCompliance,
       "cContextMappingMIBComplianceRev1": cContextMappingMIBComplianceRev1,
       "cContextMappingMIBComplianceRev2": cContextMappingMIBComplianceRev2,
       "cContextMappingMIBComplianceRev3": cContextMappingMIBComplianceRev3,
       "cContextMappingMIBGroups": cContextMappingMIBGroups,
       "cContextMappingDataGroup": cContextMappingDataGroup,
       "cContextMappingBridgeDomainDataGroup": cContextMappingBridgeDomainDataGroup,
       "cContextMappingBridgeInstanceDataGroup": cContextMappingBridgeInstanceDataGroup,
       "cContextMappingLicenseGroupDataGroup": cContextMappingLicenseGroupDataGroup}
)
