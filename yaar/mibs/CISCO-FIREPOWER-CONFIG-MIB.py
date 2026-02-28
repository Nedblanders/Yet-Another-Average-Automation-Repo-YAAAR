# SNMP MIB module (CISCO-FIREPOWER-CONFIG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-CONFIG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:23:59 2026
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

(CfprConfigImpactResponseState,
 CfprConfigSorterDirection,
 CfprLsConfigIssues,
 CfprLsConfigState,
 CfprMoMoClassId,
 CfprTrigAckChanges,
 CfprTrigAckMode) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprConfigImpactResponseState",
    "CfprConfigSorterDirection",
    "CfprLsConfigIssues",
    "CfprLsConfigState",
    "CfprMoMoClassId",
    "CfprTrigAckChanges",
    "CfprTrigAckMode")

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

cfprConfigObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13)
)
if mibBuilder.loadTexts:
    cfprConfigObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprConfigObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprConfigObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprConfigObjects.setDescription("MIB representation of the Cisco Firepower CONFIG management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprConfigImpactTable_Object = MibTable
cfprConfigImpactTable = _CfprConfigImpactTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1)
)
if mibBuilder.loadTexts:
    cfprConfigImpactTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactTable.setDescription("Cisco Firepower config:Impact managed object table")
_CfprConfigImpactEntry_Object = MibTableRow
cfprConfigImpactEntry = _CfprConfigImpactEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1)
)
cfprConfigImpactEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CONFIG-MIB", "cfprConfigImpactInstanceId"),
)
if mibBuilder.loadTexts:
    cfprConfigImpactEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactEntry.setDescription("Entry for the cfprConfigImpactTable table.")
_CfprConfigImpactInstanceId_Type = CfprManagedObjectId
_CfprConfigImpactInstanceId_Object = MibTableColumn
cfprConfigImpactInstanceId = _CfprConfigImpactInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 1),
    _CfprConfigImpactInstanceId_Type()
)
cfprConfigImpactInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprConfigImpactInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactInstanceId.setDescription("Instance identifier of the managed object.")
_CfprConfigImpactDn_Type = CfprManagedObjectDn
_CfprConfigImpactDn_Object = MibTableColumn
cfprConfigImpactDn = _CfprConfigImpactDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 2),
    _CfprConfigImpactDn_Type()
)
cfprConfigImpactDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactDn.setDescription("Cisco Firepower config:Impact:dn managed object property")
_CfprConfigImpactRn_Type = SnmpAdminString
_CfprConfigImpactRn_Object = MibTableColumn
cfprConfigImpactRn = _CfprConfigImpactRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 3),
    _CfprConfigImpactRn_Type()
)
cfprConfigImpactRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactRn.setDescription("Cisco Firepower config:Impact:rn managed object property")
_CfprConfigImpactAffectedObj_Type = SnmpAdminString
_CfprConfigImpactAffectedObj_Object = MibTableColumn
cfprConfigImpactAffectedObj = _CfprConfigImpactAffectedObj_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 4),
    _CfprConfigImpactAffectedObj_Type()
)
cfprConfigImpactAffectedObj.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactAffectedObj.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactAffectedObj.setDescription("Cisco Firepower config:Impact:affectedObj managed object property")
_CfprConfigImpactAffectedServer_Type = SnmpAdminString
_CfprConfigImpactAffectedServer_Object = MibTableColumn
cfprConfigImpactAffectedServer = _CfprConfigImpactAffectedServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 5),
    _CfprConfigImpactAffectedServer_Type()
)
cfprConfigImpactAffectedServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactAffectedServer.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactAffectedServer.setDescription("Cisco Firepower config:Impact:affectedServer managed object property")
_CfprConfigImpactChanges_Type = CfprTrigAckChanges
_CfprConfigImpactChanges_Object = MibTableColumn
cfprConfigImpactChanges = _CfprConfigImpactChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 6),
    _CfprConfigImpactChanges_Type()
)
cfprConfigImpactChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactChanges.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactChanges.setDescription("Cisco Firepower config:Impact:changes managed object property")
_CfprConfigImpactConfigIssues_Type = CfprLsConfigIssues
_CfprConfigImpactConfigIssues_Object = MibTableColumn
cfprConfigImpactConfigIssues = _CfprConfigImpactConfigIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 7),
    _CfprConfigImpactConfigIssues_Type()
)
cfprConfigImpactConfigIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactConfigIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactConfigIssues.setDescription("Cisco Firepower config:Impact:configIssues managed object property")
_CfprConfigImpactConfigQualifier_Type = CfprLsConfigIssues
_CfprConfigImpactConfigQualifier_Object = MibTableColumn
cfprConfigImpactConfigQualifier = _CfprConfigImpactConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 8),
    _CfprConfigImpactConfigQualifier_Type()
)
cfprConfigImpactConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactConfigQualifier.setDescription("Cisco Firepower config:Impact:configQualifier managed object property")
_CfprConfigImpactConfigState_Type = CfprLsConfigState
_CfprConfigImpactConfigState_Object = MibTableColumn
cfprConfigImpactConfigState = _CfprConfigImpactConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 9),
    _CfprConfigImpactConfigState_Type()
)
cfprConfigImpactConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactConfigState.setDescription("Cisco Firepower config:Impact:configState managed object property")
_CfprConfigImpactDeploymentMode_Type = CfprTrigAckMode
_CfprConfigImpactDeploymentMode_Object = MibTableColumn
cfprConfigImpactDeploymentMode = _CfprConfigImpactDeploymentMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 10),
    _CfprConfigImpactDeploymentMode_Type()
)
cfprConfigImpactDeploymentMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactDeploymentMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactDeploymentMode.setDescription("Cisco Firepower config:Impact:deploymentMode managed object property")
_CfprConfigImpactName_Type = SnmpAdminString
_CfprConfigImpactName_Object = MibTableColumn
cfprConfigImpactName = _CfprConfigImpactName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 11),
    _CfprConfigImpactName_Type()
)
cfprConfigImpactName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactName.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactName.setDescription("Cisco Firepower config:Impact:name managed object property")
_CfprConfigImpactRebootRequired_Type = TruthValue
_CfprConfigImpactRebootRequired_Object = MibTableColumn
cfprConfigImpactRebootRequired = _CfprConfigImpactRebootRequired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 1, 1, 12),
    _CfprConfigImpactRebootRequired_Type()
)
cfprConfigImpactRebootRequired.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigImpactRebootRequired.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigImpactRebootRequired.setDescription("Cisco Firepower config:Impact:rebootRequired managed object property")
_CfprConfigManagedEpImpactResponseTable_Object = MibTable
cfprConfigManagedEpImpactResponseTable = _CfprConfigManagedEpImpactResponseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2)
)
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseTable.setDescription("Cisco Firepower config:ManagedEpImpactResponse managed object table")
_CfprConfigManagedEpImpactResponseEntry_Object = MibTableRow
cfprConfigManagedEpImpactResponseEntry = _CfprConfigManagedEpImpactResponseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1)
)
cfprConfigManagedEpImpactResponseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CONFIG-MIB", "cfprConfigManagedEpImpactResponseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseEntry.setDescription("Entry for the cfprConfigManagedEpImpactResponseTable table.")
_CfprConfigManagedEpImpactResponseInstanceId_Type = CfprManagedObjectId
_CfprConfigManagedEpImpactResponseInstanceId_Object = MibTableColumn
cfprConfigManagedEpImpactResponseInstanceId = _CfprConfigManagedEpImpactResponseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 1),
    _CfprConfigManagedEpImpactResponseInstanceId_Type()
)
cfprConfigManagedEpImpactResponseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprConfigManagedEpImpactResponseDn_Type = CfprManagedObjectDn
_CfprConfigManagedEpImpactResponseDn_Object = MibTableColumn
cfprConfigManagedEpImpactResponseDn = _CfprConfigManagedEpImpactResponseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 2),
    _CfprConfigManagedEpImpactResponseDn_Type()
)
cfprConfigManagedEpImpactResponseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseDn.setDescription("Cisco Firepower config:ManagedEpImpactResponse:dn managed object property")
_CfprConfigManagedEpImpactResponseRn_Type = SnmpAdminString
_CfprConfigManagedEpImpactResponseRn_Object = MibTableColumn
cfprConfigManagedEpImpactResponseRn = _CfprConfigManagedEpImpactResponseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 3),
    _CfprConfigManagedEpImpactResponseRn_Type()
)
cfprConfigManagedEpImpactResponseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseRn.setDescription("Cisco Firepower config:ManagedEpImpactResponse:rn managed object property")
_CfprConfigManagedEpImpactResponseAffectedServers_Type = Gauge32
_CfprConfigManagedEpImpactResponseAffectedServers_Object = MibTableColumn
cfprConfigManagedEpImpactResponseAffectedServers = _CfprConfigManagedEpImpactResponseAffectedServers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 4),
    _CfprConfigManagedEpImpactResponseAffectedServers_Type()
)
cfprConfigManagedEpImpactResponseAffectedServers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseAffectedServers.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseAffectedServers.setDescription("Cisco Firepower config:ManagedEpImpactResponse:affectedServers managed object property")
_CfprConfigManagedEpImpactResponseAppConnectorId_Type = Gauge32
_CfprConfigManagedEpImpactResponseAppConnectorId_Object = MibTableColumn
cfprConfigManagedEpImpactResponseAppConnectorId = _CfprConfigManagedEpImpactResponseAppConnectorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 5),
    _CfprConfigManagedEpImpactResponseAppConnectorId_Type()
)
cfprConfigManagedEpImpactResponseAppConnectorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseAppConnectorId.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseAppConnectorId.setDescription("Cisco Firepower config:ManagedEpImpactResponse:appConnectorId managed object property")
_CfprConfigManagedEpImpactResponseEpName_Type = SnmpAdminString
_CfprConfigManagedEpImpactResponseEpName_Object = MibTableColumn
cfprConfigManagedEpImpactResponseEpName = _CfprConfigManagedEpImpactResponseEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 6),
    _CfprConfigManagedEpImpactResponseEpName_Type()
)
cfprConfigManagedEpImpactResponseEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseEpName.setDescription("Cisco Firepower config:ManagedEpImpactResponse:epName managed object property")
_CfprConfigManagedEpImpactResponseImpactAnalyzerId_Type = DateAndTime
_CfprConfigManagedEpImpactResponseImpactAnalyzerId_Object = MibTableColumn
cfprConfigManagedEpImpactResponseImpactAnalyzerId = _CfprConfigManagedEpImpactResponseImpactAnalyzerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 7),
    _CfprConfigManagedEpImpactResponseImpactAnalyzerId_Type()
)
cfprConfigManagedEpImpactResponseImpactAnalyzerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseImpactAnalyzerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseImpactAnalyzerId.setDescription("Cisco Firepower config:ManagedEpImpactResponse:impactAnalyzerId managed object property")
_CfprConfigManagedEpImpactResponseRebootRequired_Type = TruthValue
_CfprConfigManagedEpImpactResponseRebootRequired_Object = MibTableColumn
cfprConfigManagedEpImpactResponseRebootRequired = _CfprConfigManagedEpImpactResponseRebootRequired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 8),
    _CfprConfigManagedEpImpactResponseRebootRequired_Type()
)
cfprConfigManagedEpImpactResponseRebootRequired.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseRebootRequired.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseRebootRequired.setDescription("Cisco Firepower config:ManagedEpImpactResponse:rebootRequired managed object property")
_CfprConfigManagedEpImpactResponseSourceConnectorId_Type = Gauge32
_CfprConfigManagedEpImpactResponseSourceConnectorId_Object = MibTableColumn
cfprConfigManagedEpImpactResponseSourceConnectorId = _CfprConfigManagedEpImpactResponseSourceConnectorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 9),
    _CfprConfigManagedEpImpactResponseSourceConnectorId_Type()
)
cfprConfigManagedEpImpactResponseSourceConnectorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseSourceConnectorId.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseSourceConnectorId.setDescription("Cisco Firepower config:ManagedEpImpactResponse:sourceConnectorId managed object property")
_CfprConfigManagedEpImpactResponseState_Type = CfprConfigImpactResponseState
_CfprConfigManagedEpImpactResponseState_Object = MibTableColumn
cfprConfigManagedEpImpactResponseState = _CfprConfigManagedEpImpactResponseState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 2, 1, 10),
    _CfprConfigManagedEpImpactResponseState_Type()
)
cfprConfigManagedEpImpactResponseState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseState.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigManagedEpImpactResponseState.setDescription("Cisco Firepower config:ManagedEpImpactResponse:state managed object property")
_CfprConfigSorterTable_Object = MibTable
cfprConfigSorterTable = _CfprConfigSorterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3)
)
if mibBuilder.loadTexts:
    cfprConfigSorterTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterTable.setDescription("Cisco Firepower config:Sorter managed object table")
_CfprConfigSorterEntry_Object = MibTableRow
cfprConfigSorterEntry = _CfprConfigSorterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3, 1)
)
cfprConfigSorterEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CONFIG-MIB", "cfprConfigSorterInstanceId"),
)
if mibBuilder.loadTexts:
    cfprConfigSorterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterEntry.setDescription("Entry for the cfprConfigSorterTable table.")
_CfprConfigSorterInstanceId_Type = CfprManagedObjectId
_CfprConfigSorterInstanceId_Object = MibTableColumn
cfprConfigSorterInstanceId = _CfprConfigSorterInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3, 1, 1),
    _CfprConfigSorterInstanceId_Type()
)
cfprConfigSorterInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprConfigSorterInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterInstanceId.setDescription("Instance identifier of the managed object.")
_CfprConfigSorterDn_Type = CfprManagedObjectDn
_CfprConfigSorterDn_Object = MibTableColumn
cfprConfigSorterDn = _CfprConfigSorterDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3, 1, 2),
    _CfprConfigSorterDn_Type()
)
cfprConfigSorterDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigSorterDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterDn.setDescription("Cisco Firepower config:Sorter:dn managed object property")
_CfprConfigSorterRn_Type = SnmpAdminString
_CfprConfigSorterRn_Object = MibTableColumn
cfprConfigSorterRn = _CfprConfigSorterRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3, 1, 3),
    _CfprConfigSorterRn_Type()
)
cfprConfigSorterRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigSorterRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterRn.setDescription("Cisco Firepower config:Sorter:rn managed object property")
_CfprConfigSorterDirection_Type = CfprConfigSorterDirection
_CfprConfigSorterDirection_Object = MibTableColumn
cfprConfigSorterDirection = _CfprConfigSorterDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3, 1, 4),
    _CfprConfigSorterDirection_Type()
)
cfprConfigSorterDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigSorterDirection.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterDirection.setDescription("Cisco Firepower config:Sorter:direction managed object property")
_CfprConfigSorterSortClass_Type = CfprMoMoClassId
_CfprConfigSorterSortClass_Object = MibTableColumn
cfprConfigSorterSortClass = _CfprConfigSorterSortClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3, 1, 5),
    _CfprConfigSorterSortClass_Type()
)
cfprConfigSorterSortClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigSorterSortClass.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterSortClass.setDescription("Cisco Firepower config:Sorter:sortClass managed object property")
_CfprConfigSorterSortProp_Type = SnmpAdminString
_CfprConfigSorterSortProp_Object = MibTableColumn
cfprConfigSorterSortProp = _CfprConfigSorterSortProp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 13, 3, 1, 6),
    _CfprConfigSorterSortProp_Type()
)
cfprConfigSorterSortProp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprConfigSorterSortProp.setStatus("current")
if mibBuilder.loadTexts:
    cfprConfigSorterSortProp.setDescription("Cisco Firepower config:Sorter:sortProp managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-CONFIG-MIB",
    **{"cfprConfigObjects": cfprConfigObjects,
       "cfprConfigImpactTable": cfprConfigImpactTable,
       "cfprConfigImpactEntry": cfprConfigImpactEntry,
       "cfprConfigImpactInstanceId": cfprConfigImpactInstanceId,
       "cfprConfigImpactDn": cfprConfigImpactDn,
       "cfprConfigImpactRn": cfprConfigImpactRn,
       "cfprConfigImpactAffectedObj": cfprConfigImpactAffectedObj,
       "cfprConfigImpactAffectedServer": cfprConfigImpactAffectedServer,
       "cfprConfigImpactChanges": cfprConfigImpactChanges,
       "cfprConfigImpactConfigIssues": cfprConfigImpactConfigIssues,
       "cfprConfigImpactConfigQualifier": cfprConfigImpactConfigQualifier,
       "cfprConfigImpactConfigState": cfprConfigImpactConfigState,
       "cfprConfigImpactDeploymentMode": cfprConfigImpactDeploymentMode,
       "cfprConfigImpactName": cfprConfigImpactName,
       "cfprConfigImpactRebootRequired": cfprConfigImpactRebootRequired,
       "cfprConfigManagedEpImpactResponseTable": cfprConfigManagedEpImpactResponseTable,
       "cfprConfigManagedEpImpactResponseEntry": cfprConfigManagedEpImpactResponseEntry,
       "cfprConfigManagedEpImpactResponseInstanceId": cfprConfigManagedEpImpactResponseInstanceId,
       "cfprConfigManagedEpImpactResponseDn": cfprConfigManagedEpImpactResponseDn,
       "cfprConfigManagedEpImpactResponseRn": cfprConfigManagedEpImpactResponseRn,
       "cfprConfigManagedEpImpactResponseAffectedServers": cfprConfigManagedEpImpactResponseAffectedServers,
       "cfprConfigManagedEpImpactResponseAppConnectorId": cfprConfigManagedEpImpactResponseAppConnectorId,
       "cfprConfigManagedEpImpactResponseEpName": cfprConfigManagedEpImpactResponseEpName,
       "cfprConfigManagedEpImpactResponseImpactAnalyzerId": cfprConfigManagedEpImpactResponseImpactAnalyzerId,
       "cfprConfigManagedEpImpactResponseRebootRequired": cfprConfigManagedEpImpactResponseRebootRequired,
       "cfprConfigManagedEpImpactResponseSourceConnectorId": cfprConfigManagedEpImpactResponseSourceConnectorId,
       "cfprConfigManagedEpImpactResponseState": cfprConfigManagedEpImpactResponseState,
       "cfprConfigSorterTable": cfprConfigSorterTable,
       "cfprConfigSorterEntry": cfprConfigSorterEntry,
       "cfprConfigSorterInstanceId": cfprConfigSorterInstanceId,
       "cfprConfigSorterDn": cfprConfigSorterDn,
       "cfprConfigSorterRn": cfprConfigSorterRn,
       "cfprConfigSorterDirection": cfprConfigSorterDirection,
       "cfprConfigSorterSortClass": cfprConfigSorterSortClass,
       "cfprConfigSorterSortProp": cfprConfigSorterSortProp}
)
