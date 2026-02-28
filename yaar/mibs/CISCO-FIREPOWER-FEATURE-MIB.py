# SNMP MIB module (CISCO-FIREPOWER-FEATURE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-FEATURE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:25:00 2026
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

(CfprManagedObjectDn,
 CfprManagedObjectId,
 ciscoFirepowerMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-MIB",
    "CfprManagedObjectDn",
    "CfprManagedObjectId",
    "ciscoFirepowerMIBObjects")

(CfprFeatureSupportabilityType,) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprFeatureSupportabilityType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoAlarmSeverity,
 CiscoInetAddressMask,
 CiscoNetworkAddress,
 TimeIntervalSec,
 Unsigned64) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoAlarmSeverity",
    "CiscoInetAddressMask",
    "CiscoNetworkAddress",
    "TimeIntervalSec",
    "Unsigned64")

(InetAddressIPv4,
 InetAddressIPv6) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressIPv6")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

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
 MacAddress,
 PhysAddress,
 RowPointer,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowPointer",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cfprFeatureObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29)
)
if mibBuilder.loadTexts:
    cfprFeatureObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprFeatureObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprFeatureObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprFeatureObjects.setDescription("MIB representation of the Cisco Firepower FEATURE management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprFeatureContextEpTable_Object = MibTable
cfprFeatureContextEpTable = _CfprFeatureContextEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 1)
)
if mibBuilder.loadTexts:
    cfprFeatureContextEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureContextEpTable.setDescription("Cisco Firepower feature:ContextEp managed object table")
_CfprFeatureContextEpEntry_Object = MibTableRow
cfprFeatureContextEpEntry = _CfprFeatureContextEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 1, 1)
)
cfprFeatureContextEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureContextEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureContextEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureContextEpEntry.setDescription("Entry for the cfprFeatureContextEpTable table.")
_CfprFeatureContextEpInstanceId_Type = CfprManagedObjectId
_CfprFeatureContextEpInstanceId_Object = MibTableColumn
cfprFeatureContextEpInstanceId = _CfprFeatureContextEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 1, 1, 1),
    _CfprFeatureContextEpInstanceId_Type()
)
cfprFeatureContextEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureContextEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureContextEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureContextEpDn_Type = CfprManagedObjectDn
_CfprFeatureContextEpDn_Object = MibTableColumn
cfprFeatureContextEpDn = _CfprFeatureContextEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 1, 1, 2),
    _CfprFeatureContextEpDn_Type()
)
cfprFeatureContextEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureContextEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureContextEpDn.setDescription("Cisco Firepower feature:ContextEp:dn managed object property")
_CfprFeatureContextEpRn_Type = SnmpAdminString
_CfprFeatureContextEpRn_Object = MibTableColumn
cfprFeatureContextEpRn = _CfprFeatureContextEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 1, 1, 3),
    _CfprFeatureContextEpRn_Type()
)
cfprFeatureContextEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureContextEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureContextEpRn.setDescription("Cisco Firepower feature:ContextEp:rn managed object property")
_CfprFeatureDefinitionTable_Object = MibTable
cfprFeatureDefinitionTable = _CfprFeatureDefinitionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2)
)
if mibBuilder.loadTexts:
    cfprFeatureDefinitionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionTable.setDescription("Cisco Firepower feature:Definition managed object table")
_CfprFeatureDefinitionEntry_Object = MibTableRow
cfprFeatureDefinitionEntry = _CfprFeatureDefinitionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2, 1)
)
cfprFeatureDefinitionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureDefinitionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureDefinitionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionEntry.setDescription("Entry for the cfprFeatureDefinitionTable table.")
_CfprFeatureDefinitionInstanceId_Type = CfprManagedObjectId
_CfprFeatureDefinitionInstanceId_Object = MibTableColumn
cfprFeatureDefinitionInstanceId = _CfprFeatureDefinitionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2, 1, 1),
    _CfprFeatureDefinitionInstanceId_Type()
)
cfprFeatureDefinitionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureDefinitionDn_Type = CfprManagedObjectDn
_CfprFeatureDefinitionDn_Object = MibTableColumn
cfprFeatureDefinitionDn = _CfprFeatureDefinitionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2, 1, 2),
    _CfprFeatureDefinitionDn_Type()
)
cfprFeatureDefinitionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionDn.setDescription("Cisco Firepower feature:Definition:dn managed object property")
_CfprFeatureDefinitionRn_Type = SnmpAdminString
_CfprFeatureDefinitionRn_Object = MibTableColumn
cfprFeatureDefinitionRn = _CfprFeatureDefinitionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2, 1, 3),
    _CfprFeatureDefinitionRn_Type()
)
cfprFeatureDefinitionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRn.setDescription("Cisco Firepower feature:Definition:rn managed object property")
_CfprFeatureDefinitionDescription_Type = SnmpAdminString
_CfprFeatureDefinitionDescription_Object = MibTableColumn
cfprFeatureDefinitionDescription = _CfprFeatureDefinitionDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2, 1, 4),
    _CfprFeatureDefinitionDescription_Type()
)
cfprFeatureDefinitionDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionDescription.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionDescription.setDescription("Cisco Firepower feature:Definition:description managed object property")
_CfprFeatureDefinitionName_Type = SnmpAdminString
_CfprFeatureDefinitionName_Object = MibTableColumn
cfprFeatureDefinitionName = _CfprFeatureDefinitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2, 1, 5),
    _CfprFeatureDefinitionName_Type()
)
cfprFeatureDefinitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionName.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionName.setDescription("Cisco Firepower feature:Definition:name managed object property")
_CfprFeatureDefinitionRevision_Type = SnmpAdminString
_CfprFeatureDefinitionRevision_Object = MibTableColumn
cfprFeatureDefinitionRevision = _CfprFeatureDefinitionRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 2, 1, 6),
    _CfprFeatureDefinitionRevision_Type()
)
cfprFeatureDefinitionRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRevision.setDescription("Cisco Firepower feature:Definition:revision managed object property")
_CfprFeatureDefinitionInstanceTable_Object = MibTable
cfprFeatureDefinitionInstanceTable = _CfprFeatureDefinitionInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3)
)
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceTable.setDescription("Cisco Firepower feature:DefinitionInstance managed object table")
_CfprFeatureDefinitionInstanceEntry_Object = MibTableRow
cfprFeatureDefinitionInstanceEntry = _CfprFeatureDefinitionInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1)
)
cfprFeatureDefinitionInstanceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureDefinitionInstanceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceEntry.setDescription("Entry for the cfprFeatureDefinitionInstanceTable table.")
_CfprFeatureDefinitionInstanceInstanceId_Type = CfprManagedObjectId
_CfprFeatureDefinitionInstanceInstanceId_Object = MibTableColumn
cfprFeatureDefinitionInstanceInstanceId = _CfprFeatureDefinitionInstanceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1, 1),
    _CfprFeatureDefinitionInstanceInstanceId_Type()
)
cfprFeatureDefinitionInstanceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureDefinitionInstanceDn_Type = CfprManagedObjectDn
_CfprFeatureDefinitionInstanceDn_Object = MibTableColumn
cfprFeatureDefinitionInstanceDn = _CfprFeatureDefinitionInstanceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1, 2),
    _CfprFeatureDefinitionInstanceDn_Type()
)
cfprFeatureDefinitionInstanceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceDn.setDescription("Cisco Firepower feature:DefinitionInstance:dn managed object property")
_CfprFeatureDefinitionInstanceRn_Type = SnmpAdminString
_CfprFeatureDefinitionInstanceRn_Object = MibTableColumn
cfprFeatureDefinitionInstanceRn = _CfprFeatureDefinitionInstanceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1, 3),
    _CfprFeatureDefinitionInstanceRn_Type()
)
cfprFeatureDefinitionInstanceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceRn.setDescription("Cisco Firepower feature:DefinitionInstance:rn managed object property")
_CfprFeatureDefinitionInstanceName_Type = SnmpAdminString
_CfprFeatureDefinitionInstanceName_Object = MibTableColumn
cfprFeatureDefinitionInstanceName = _CfprFeatureDefinitionInstanceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1, 4),
    _CfprFeatureDefinitionInstanceName_Type()
)
cfprFeatureDefinitionInstanceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceName.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceName.setDescription("Cisco Firepower feature:DefinitionInstance:name managed object property")
_CfprFeatureDefinitionInstanceRevision_Type = SnmpAdminString
_CfprFeatureDefinitionInstanceRevision_Object = MibTableColumn
cfprFeatureDefinitionInstanceRevision = _CfprFeatureDefinitionInstanceRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1, 5),
    _CfprFeatureDefinitionInstanceRevision_Type()
)
cfprFeatureDefinitionInstanceRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceRevision.setDescription("Cisco Firepower feature:DefinitionInstance:revision managed object property")
_CfprFeatureDefinitionInstanceSupportability_Type = CfprFeatureSupportabilityType
_CfprFeatureDefinitionInstanceSupportability_Object = MibTableColumn
cfprFeatureDefinitionInstanceSupportability = _CfprFeatureDefinitionInstanceSupportability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1, 6),
    _CfprFeatureDefinitionInstanceSupportability_Type()
)
cfprFeatureDefinitionInstanceSupportability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceSupportability.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceSupportability.setDescription("Cisco Firepower feature:DefinitionInstance:supportability managed object property")
_CfprFeatureDefinitionInstanceTargetDn_Type = SnmpAdminString
_CfprFeatureDefinitionInstanceTargetDn_Object = MibTableColumn
cfprFeatureDefinitionInstanceTargetDn = _CfprFeatureDefinitionInstanceTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 3, 1, 7),
    _CfprFeatureDefinitionInstanceTargetDn_Type()
)
cfprFeatureDefinitionInstanceTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionInstanceTargetDn.setDescription("Cisco Firepower feature:DefinitionInstance:targetDn managed object property")
_CfprFeatureDefinitionRefTable_Object = MibTable
cfprFeatureDefinitionRefTable = _CfprFeatureDefinitionRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4)
)
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefTable.setDescription("Cisco Firepower feature:DefinitionRef managed object table")
_CfprFeatureDefinitionRefEntry_Object = MibTableRow
cfprFeatureDefinitionRefEntry = _CfprFeatureDefinitionRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1)
)
cfprFeatureDefinitionRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureDefinitionRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefEntry.setDescription("Entry for the cfprFeatureDefinitionRefTable table.")
_CfprFeatureDefinitionRefInstanceId_Type = CfprManagedObjectId
_CfprFeatureDefinitionRefInstanceId_Object = MibTableColumn
cfprFeatureDefinitionRefInstanceId = _CfprFeatureDefinitionRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1, 1),
    _CfprFeatureDefinitionRefInstanceId_Type()
)
cfprFeatureDefinitionRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureDefinitionRefDn_Type = CfprManagedObjectDn
_CfprFeatureDefinitionRefDn_Object = MibTableColumn
cfprFeatureDefinitionRefDn = _CfprFeatureDefinitionRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1, 2),
    _CfprFeatureDefinitionRefDn_Type()
)
cfprFeatureDefinitionRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefDn.setDescription("Cisco Firepower feature:DefinitionRef:dn managed object property")
_CfprFeatureDefinitionRefRn_Type = SnmpAdminString
_CfprFeatureDefinitionRefRn_Object = MibTableColumn
cfprFeatureDefinitionRefRn = _CfprFeatureDefinitionRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1, 3),
    _CfprFeatureDefinitionRefRn_Type()
)
cfprFeatureDefinitionRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefRn.setDescription("Cisco Firepower feature:DefinitionRef:rn managed object property")
_CfprFeatureDefinitionRefName_Type = SnmpAdminString
_CfprFeatureDefinitionRefName_Object = MibTableColumn
cfprFeatureDefinitionRefName = _CfprFeatureDefinitionRefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1, 4),
    _CfprFeatureDefinitionRefName_Type()
)
cfprFeatureDefinitionRefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefName.setDescription("Cisco Firepower feature:DefinitionRef:name managed object property")
_CfprFeatureDefinitionRefRevision_Type = SnmpAdminString
_CfprFeatureDefinitionRefRevision_Object = MibTableColumn
cfprFeatureDefinitionRefRevision = _CfprFeatureDefinitionRefRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1, 5),
    _CfprFeatureDefinitionRefRevision_Type()
)
cfprFeatureDefinitionRefRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefRevision.setDescription("Cisco Firepower feature:DefinitionRef:revision managed object property")
_CfprFeatureDefinitionRefSupportability_Type = CfprFeatureSupportabilityType
_CfprFeatureDefinitionRefSupportability_Object = MibTableColumn
cfprFeatureDefinitionRefSupportability = _CfprFeatureDefinitionRefSupportability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1, 6),
    _CfprFeatureDefinitionRefSupportability_Type()
)
cfprFeatureDefinitionRefSupportability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefSupportability.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefSupportability.setDescription("Cisco Firepower feature:DefinitionRef:supportability managed object property")
_CfprFeatureDefinitionRefTargetDn_Type = SnmpAdminString
_CfprFeatureDefinitionRefTargetDn_Object = MibTableColumn
cfprFeatureDefinitionRefTargetDn = _CfprFeatureDefinitionRefTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 4, 1, 7),
    _CfprFeatureDefinitionRefTargetDn_Type()
)
cfprFeatureDefinitionRefTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureDefinitionRefTargetDn.setDescription("Cisco Firepower feature:DefinitionRef:targetDn managed object property")
_CfprFeatureFruCapProviderInstanceTable_Object = MibTable
cfprFeatureFruCapProviderInstanceTable = _CfprFeatureFruCapProviderInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5)
)
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceTable.setDescription("Cisco Firepower feature:FruCapProviderInstance managed object table")
_CfprFeatureFruCapProviderInstanceEntry_Object = MibTableRow
cfprFeatureFruCapProviderInstanceEntry = _CfprFeatureFruCapProviderInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1)
)
cfprFeatureFruCapProviderInstanceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureFruCapProviderInstanceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceEntry.setDescription("Entry for the cfprFeatureFruCapProviderInstanceTable table.")
_CfprFeatureFruCapProviderInstanceInstanceId_Type = CfprManagedObjectId
_CfprFeatureFruCapProviderInstanceInstanceId_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceInstanceId = _CfprFeatureFruCapProviderInstanceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 1),
    _CfprFeatureFruCapProviderInstanceInstanceId_Type()
)
cfprFeatureFruCapProviderInstanceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureFruCapProviderInstanceDn_Type = CfprManagedObjectDn
_CfprFeatureFruCapProviderInstanceDn_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceDn = _CfprFeatureFruCapProviderInstanceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 2),
    _CfprFeatureFruCapProviderInstanceDn_Type()
)
cfprFeatureFruCapProviderInstanceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceDn.setDescription("Cisco Firepower feature:FruCapProviderInstance:dn managed object property")
_CfprFeatureFruCapProviderInstanceRn_Type = SnmpAdminString
_CfprFeatureFruCapProviderInstanceRn_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceRn = _CfprFeatureFruCapProviderInstanceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 3),
    _CfprFeatureFruCapProviderInstanceRn_Type()
)
cfprFeatureFruCapProviderInstanceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceRn.setDescription("Cisco Firepower feature:FruCapProviderInstance:rn managed object property")
_CfprFeatureFruCapProviderInstanceModel_Type = SnmpAdminString
_CfprFeatureFruCapProviderInstanceModel_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceModel = _CfprFeatureFruCapProviderInstanceModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 4),
    _CfprFeatureFruCapProviderInstanceModel_Type()
)
cfprFeatureFruCapProviderInstanceModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceModel.setDescription("Cisco Firepower feature:FruCapProviderInstance:model managed object property")
_CfprFeatureFruCapProviderInstanceRevision_Type = SnmpAdminString
_CfprFeatureFruCapProviderInstanceRevision_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceRevision = _CfprFeatureFruCapProviderInstanceRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 5),
    _CfprFeatureFruCapProviderInstanceRevision_Type()
)
cfprFeatureFruCapProviderInstanceRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceRevision.setDescription("Cisco Firepower feature:FruCapProviderInstance:revision managed object property")
_CfprFeatureFruCapProviderInstanceSupportability_Type = CfprFeatureSupportabilityType
_CfprFeatureFruCapProviderInstanceSupportability_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceSupportability = _CfprFeatureFruCapProviderInstanceSupportability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 6),
    _CfprFeatureFruCapProviderInstanceSupportability_Type()
)
cfprFeatureFruCapProviderInstanceSupportability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceSupportability.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceSupportability.setDescription("Cisco Firepower feature:FruCapProviderInstance:supportability managed object property")
_CfprFeatureFruCapProviderInstanceTargetDn_Type = SnmpAdminString
_CfprFeatureFruCapProviderInstanceTargetDn_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceTargetDn = _CfprFeatureFruCapProviderInstanceTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 7),
    _CfprFeatureFruCapProviderInstanceTargetDn_Type()
)
cfprFeatureFruCapProviderInstanceTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceTargetDn.setDescription("Cisco Firepower feature:FruCapProviderInstance:targetDn managed object property")
_CfprFeatureFruCapProviderInstanceVendor_Type = SnmpAdminString
_CfprFeatureFruCapProviderInstanceVendor_Object = MibTableColumn
cfprFeatureFruCapProviderInstanceVendor = _CfprFeatureFruCapProviderInstanceVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 5, 1, 8),
    _CfprFeatureFruCapProviderInstanceVendor_Type()
)
cfprFeatureFruCapProviderInstanceVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderInstanceVendor.setDescription("Cisco Firepower feature:FruCapProviderInstance:vendor managed object property")
_CfprFeatureFruCapProviderRefTable_Object = MibTable
cfprFeatureFruCapProviderRefTable = _CfprFeatureFruCapProviderRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6)
)
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefTable.setDescription("Cisco Firepower feature:FruCapProviderRef managed object table")
_CfprFeatureFruCapProviderRefEntry_Object = MibTableRow
cfprFeatureFruCapProviderRefEntry = _CfprFeatureFruCapProviderRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1)
)
cfprFeatureFruCapProviderRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureFruCapProviderRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefEntry.setDescription("Entry for the cfprFeatureFruCapProviderRefTable table.")
_CfprFeatureFruCapProviderRefInstanceId_Type = CfprManagedObjectId
_CfprFeatureFruCapProviderRefInstanceId_Object = MibTableColumn
cfprFeatureFruCapProviderRefInstanceId = _CfprFeatureFruCapProviderRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 1),
    _CfprFeatureFruCapProviderRefInstanceId_Type()
)
cfprFeatureFruCapProviderRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureFruCapProviderRefDn_Type = CfprManagedObjectDn
_CfprFeatureFruCapProviderRefDn_Object = MibTableColumn
cfprFeatureFruCapProviderRefDn = _CfprFeatureFruCapProviderRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 2),
    _CfprFeatureFruCapProviderRefDn_Type()
)
cfprFeatureFruCapProviderRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefDn.setDescription("Cisco Firepower feature:FruCapProviderRef:dn managed object property")
_CfprFeatureFruCapProviderRefRn_Type = SnmpAdminString
_CfprFeatureFruCapProviderRefRn_Object = MibTableColumn
cfprFeatureFruCapProviderRefRn = _CfprFeatureFruCapProviderRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 3),
    _CfprFeatureFruCapProviderRefRn_Type()
)
cfprFeatureFruCapProviderRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefRn.setDescription("Cisco Firepower feature:FruCapProviderRef:rn managed object property")
_CfprFeatureFruCapProviderRefModel_Type = SnmpAdminString
_CfprFeatureFruCapProviderRefModel_Object = MibTableColumn
cfprFeatureFruCapProviderRefModel = _CfprFeatureFruCapProviderRefModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 4),
    _CfprFeatureFruCapProviderRefModel_Type()
)
cfprFeatureFruCapProviderRefModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefModel.setDescription("Cisco Firepower feature:FruCapProviderRef:model managed object property")
_CfprFeatureFruCapProviderRefRevision_Type = SnmpAdminString
_CfprFeatureFruCapProviderRefRevision_Object = MibTableColumn
cfprFeatureFruCapProviderRefRevision = _CfprFeatureFruCapProviderRefRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 5),
    _CfprFeatureFruCapProviderRefRevision_Type()
)
cfprFeatureFruCapProviderRefRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefRevision.setDescription("Cisco Firepower feature:FruCapProviderRef:revision managed object property")
_CfprFeatureFruCapProviderRefSupportability_Type = CfprFeatureSupportabilityType
_CfprFeatureFruCapProviderRefSupportability_Object = MibTableColumn
cfprFeatureFruCapProviderRefSupportability = _CfprFeatureFruCapProviderRefSupportability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 6),
    _CfprFeatureFruCapProviderRefSupportability_Type()
)
cfprFeatureFruCapProviderRefSupportability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefSupportability.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefSupportability.setDescription("Cisco Firepower feature:FruCapProviderRef:supportability managed object property")
_CfprFeatureFruCapProviderRefTargetDn_Type = SnmpAdminString
_CfprFeatureFruCapProviderRefTargetDn_Object = MibTableColumn
cfprFeatureFruCapProviderRefTargetDn = _CfprFeatureFruCapProviderRefTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 7),
    _CfprFeatureFruCapProviderRefTargetDn_Type()
)
cfprFeatureFruCapProviderRefTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefTargetDn.setDescription("Cisco Firepower feature:FruCapProviderRef:targetDn managed object property")
_CfprFeatureFruCapProviderRefVendor_Type = SnmpAdminString
_CfprFeatureFruCapProviderRefVendor_Object = MibTableColumn
cfprFeatureFruCapProviderRefVendor = _CfprFeatureFruCapProviderRefVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 6, 1, 8),
    _CfprFeatureFruCapProviderRefVendor_Type()
)
cfprFeatureFruCapProviderRefVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureFruCapProviderRefVendor.setDescription("Cisco Firepower feature:FruCapProviderRef:vendor managed object property")
_CfprFeatureProviderTable_Object = MibTable
cfprFeatureProviderTable = _CfprFeatureProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 7)
)
if mibBuilder.loadTexts:
    cfprFeatureProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderTable.setDescription("Cisco Firepower feature:Provider managed object table")
_CfprFeatureProviderEntry_Object = MibTableRow
cfprFeatureProviderEntry = _CfprFeatureProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 7, 1)
)
cfprFeatureProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderEntry.setDescription("Entry for the cfprFeatureProviderTable table.")
_CfprFeatureProviderInstanceId_Type = CfprManagedObjectId
_CfprFeatureProviderInstanceId_Object = MibTableColumn
cfprFeatureProviderInstanceId = _CfprFeatureProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 7, 1, 1),
    _CfprFeatureProviderInstanceId_Type()
)
cfprFeatureProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureProviderDn_Type = CfprManagedObjectDn
_CfprFeatureProviderDn_Object = MibTableColumn
cfprFeatureProviderDn = _CfprFeatureProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 7, 1, 2),
    _CfprFeatureProviderDn_Type()
)
cfprFeatureProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderDn.setDescription("Cisco Firepower feature:Provider:dn managed object property")
_CfprFeatureProviderRn_Type = SnmpAdminString
_CfprFeatureProviderRn_Object = MibTableColumn
cfprFeatureProviderRn = _CfprFeatureProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 7, 1, 3),
    _CfprFeatureProviderRn_Type()
)
cfprFeatureProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderRn.setDescription("Cisco Firepower feature:Provider:rn managed object property")
_CfprFeatureProviderName_Type = SnmpAdminString
_CfprFeatureProviderName_Object = MibTableColumn
cfprFeatureProviderName = _CfprFeatureProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 7, 1, 4),
    _CfprFeatureProviderName_Type()
)
cfprFeatureProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderName.setDescription("Cisco Firepower feature:Provider:name managed object property")
_CfprFeatureProviderInstanceTable_Object = MibTable
cfprFeatureProviderInstanceTable = _CfprFeatureProviderInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 8)
)
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceTable.setDescription("Cisco Firepower feature:ProviderInstance managed object table")
_CfprFeatureProviderInstanceEntry_Object = MibTableRow
cfprFeatureProviderInstanceEntry = _CfprFeatureProviderInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 8, 1)
)
cfprFeatureProviderInstanceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-FEATURE-MIB", "cfprFeatureProviderInstanceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceEntry.setDescription("Entry for the cfprFeatureProviderInstanceTable table.")
_CfprFeatureProviderInstanceInstanceId_Type = CfprManagedObjectId
_CfprFeatureProviderInstanceInstanceId_Object = MibTableColumn
cfprFeatureProviderInstanceInstanceId = _CfprFeatureProviderInstanceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 8, 1, 1),
    _CfprFeatureProviderInstanceInstanceId_Type()
)
cfprFeatureProviderInstanceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprFeatureProviderInstanceDn_Type = CfprManagedObjectDn
_CfprFeatureProviderInstanceDn_Object = MibTableColumn
cfprFeatureProviderInstanceDn = _CfprFeatureProviderInstanceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 8, 1, 2),
    _CfprFeatureProviderInstanceDn_Type()
)
cfprFeatureProviderInstanceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceDn.setDescription("Cisco Firepower feature:ProviderInstance:dn managed object property")
_CfprFeatureProviderInstanceRn_Type = SnmpAdminString
_CfprFeatureProviderInstanceRn_Object = MibTableColumn
cfprFeatureProviderInstanceRn = _CfprFeatureProviderInstanceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 8, 1, 3),
    _CfprFeatureProviderInstanceRn_Type()
)
cfprFeatureProviderInstanceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceRn.setDescription("Cisco Firepower feature:ProviderInstance:rn managed object property")
_CfprFeatureProviderInstanceName_Type = SnmpAdminString
_CfprFeatureProviderInstanceName_Object = MibTableColumn
cfprFeatureProviderInstanceName = _CfprFeatureProviderInstanceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 8, 1, 4),
    _CfprFeatureProviderInstanceName_Type()
)
cfprFeatureProviderInstanceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceName.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceName.setDescription("Cisco Firepower feature:ProviderInstance:name managed object property")
_CfprFeatureProviderInstanceOperProviderDn_Type = SnmpAdminString
_CfprFeatureProviderInstanceOperProviderDn_Object = MibTableColumn
cfprFeatureProviderInstanceOperProviderDn = _CfprFeatureProviderInstanceOperProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 29, 8, 1, 5),
    _CfprFeatureProviderInstanceOperProviderDn_Type()
)
cfprFeatureProviderInstanceOperProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceOperProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprFeatureProviderInstanceOperProviderDn.setDescription("Cisco Firepower feature:ProviderInstance:operProviderDn managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-FEATURE-MIB",
    **{"cfprFeatureObjects": cfprFeatureObjects,
       "cfprFeatureContextEpTable": cfprFeatureContextEpTable,
       "cfprFeatureContextEpEntry": cfprFeatureContextEpEntry,
       "cfprFeatureContextEpInstanceId": cfprFeatureContextEpInstanceId,
       "cfprFeatureContextEpDn": cfprFeatureContextEpDn,
       "cfprFeatureContextEpRn": cfprFeatureContextEpRn,
       "cfprFeatureDefinitionTable": cfprFeatureDefinitionTable,
       "cfprFeatureDefinitionEntry": cfprFeatureDefinitionEntry,
       "cfprFeatureDefinitionInstanceId": cfprFeatureDefinitionInstanceId,
       "cfprFeatureDefinitionDn": cfprFeatureDefinitionDn,
       "cfprFeatureDefinitionRn": cfprFeatureDefinitionRn,
       "cfprFeatureDefinitionDescription": cfprFeatureDefinitionDescription,
       "cfprFeatureDefinitionName": cfprFeatureDefinitionName,
       "cfprFeatureDefinitionRevision": cfprFeatureDefinitionRevision,
       "cfprFeatureDefinitionInstanceTable": cfprFeatureDefinitionInstanceTable,
       "cfprFeatureDefinitionInstanceEntry": cfprFeatureDefinitionInstanceEntry,
       "cfprFeatureDefinitionInstanceInstanceId": cfprFeatureDefinitionInstanceInstanceId,
       "cfprFeatureDefinitionInstanceDn": cfprFeatureDefinitionInstanceDn,
       "cfprFeatureDefinitionInstanceRn": cfprFeatureDefinitionInstanceRn,
       "cfprFeatureDefinitionInstanceName": cfprFeatureDefinitionInstanceName,
       "cfprFeatureDefinitionInstanceRevision": cfprFeatureDefinitionInstanceRevision,
       "cfprFeatureDefinitionInstanceSupportability": cfprFeatureDefinitionInstanceSupportability,
       "cfprFeatureDefinitionInstanceTargetDn": cfprFeatureDefinitionInstanceTargetDn,
       "cfprFeatureDefinitionRefTable": cfprFeatureDefinitionRefTable,
       "cfprFeatureDefinitionRefEntry": cfprFeatureDefinitionRefEntry,
       "cfprFeatureDefinitionRefInstanceId": cfprFeatureDefinitionRefInstanceId,
       "cfprFeatureDefinitionRefDn": cfprFeatureDefinitionRefDn,
       "cfprFeatureDefinitionRefRn": cfprFeatureDefinitionRefRn,
       "cfprFeatureDefinitionRefName": cfprFeatureDefinitionRefName,
       "cfprFeatureDefinitionRefRevision": cfprFeatureDefinitionRefRevision,
       "cfprFeatureDefinitionRefSupportability": cfprFeatureDefinitionRefSupportability,
       "cfprFeatureDefinitionRefTargetDn": cfprFeatureDefinitionRefTargetDn,
       "cfprFeatureFruCapProviderInstanceTable": cfprFeatureFruCapProviderInstanceTable,
       "cfprFeatureFruCapProviderInstanceEntry": cfprFeatureFruCapProviderInstanceEntry,
       "cfprFeatureFruCapProviderInstanceInstanceId": cfprFeatureFruCapProviderInstanceInstanceId,
       "cfprFeatureFruCapProviderInstanceDn": cfprFeatureFruCapProviderInstanceDn,
       "cfprFeatureFruCapProviderInstanceRn": cfprFeatureFruCapProviderInstanceRn,
       "cfprFeatureFruCapProviderInstanceModel": cfprFeatureFruCapProviderInstanceModel,
       "cfprFeatureFruCapProviderInstanceRevision": cfprFeatureFruCapProviderInstanceRevision,
       "cfprFeatureFruCapProviderInstanceSupportability": cfprFeatureFruCapProviderInstanceSupportability,
       "cfprFeatureFruCapProviderInstanceTargetDn": cfprFeatureFruCapProviderInstanceTargetDn,
       "cfprFeatureFruCapProviderInstanceVendor": cfprFeatureFruCapProviderInstanceVendor,
       "cfprFeatureFruCapProviderRefTable": cfprFeatureFruCapProviderRefTable,
       "cfprFeatureFruCapProviderRefEntry": cfprFeatureFruCapProviderRefEntry,
       "cfprFeatureFruCapProviderRefInstanceId": cfprFeatureFruCapProviderRefInstanceId,
       "cfprFeatureFruCapProviderRefDn": cfprFeatureFruCapProviderRefDn,
       "cfprFeatureFruCapProviderRefRn": cfprFeatureFruCapProviderRefRn,
       "cfprFeatureFruCapProviderRefModel": cfprFeatureFruCapProviderRefModel,
       "cfprFeatureFruCapProviderRefRevision": cfprFeatureFruCapProviderRefRevision,
       "cfprFeatureFruCapProviderRefSupportability": cfprFeatureFruCapProviderRefSupportability,
       "cfprFeatureFruCapProviderRefTargetDn": cfprFeatureFruCapProviderRefTargetDn,
       "cfprFeatureFruCapProviderRefVendor": cfprFeatureFruCapProviderRefVendor,
       "cfprFeatureProviderTable": cfprFeatureProviderTable,
       "cfprFeatureProviderEntry": cfprFeatureProviderEntry,
       "cfprFeatureProviderInstanceId": cfprFeatureProviderInstanceId,
       "cfprFeatureProviderDn": cfprFeatureProviderDn,
       "cfprFeatureProviderRn": cfprFeatureProviderRn,
       "cfprFeatureProviderName": cfprFeatureProviderName,
       "cfprFeatureProviderInstanceTable": cfprFeatureProviderInstanceTable,
       "cfprFeatureProviderInstanceEntry": cfprFeatureProviderInstanceEntry,
       "cfprFeatureProviderInstanceInstanceId": cfprFeatureProviderInstanceInstanceId,
       "cfprFeatureProviderInstanceDn": cfprFeatureProviderInstanceDn,
       "cfprFeatureProviderInstanceRn": cfprFeatureProviderInstanceRn,
       "cfprFeatureProviderInstanceName": cfprFeatureProviderInstanceName,
       "cfprFeatureProviderInstanceOperProviderDn": cfprFeatureProviderInstanceOperProviderDn}
)
