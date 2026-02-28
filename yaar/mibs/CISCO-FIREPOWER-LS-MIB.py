# SNMP MIB module (CISCO-FIREPOWER-LS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-LS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:26:00 2026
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

(CfprConditionRemoteInvRslt,
 CfprFabricVConMappingScheme,
 CfprFabricVConTransportPref,
 CfprFsmCompletion,
 CfprFsmFsmStageStatus,
 CfprLsAgentCapability,
 CfprLsAgentMode,
 CfprLsApply,
 CfprLsAssignment,
 CfprLsAssocState,
 CfprLsComputeBindingOperState,
 CfprLsConfigIssues,
 CfprLsConfigState,
 CfprLsConfigWarnings,
 CfprLsFcZoneGroupSwitchId,
 CfprLsFcZoneState,
 CfprLsOperState,
 CfprLsOwner,
 CfprLsPowerState,
 CfprLsResolveFromRemoteServer,
 CfprLsServerFsmCurrentFsm,
 CfprLsServerFsmStageName,
 CfprLsServerFsmTaskFlags,
 CfprLsServerFsmTaskItem,
 CfprLsType,
 CfprNetworkConfigIssues,
 CfprNetworkSwitchId,
 CfprPolicyPolicyOwner,
 CfprServerConfigIssues,
 CfprSmDeployType,
 CfprStorageConfigIssues,
 CfprStorageFcZoningType,
 CfprVnicConfigIssues,
 CfprVnicExternalMgmtIPMode,
 CfprVnicIScsiConfigIssues,
 CfprVnicMezzMappingScheme,
 CfprVnicOrderScheme,
 CfprVnicPlacement) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprConditionRemoteInvRslt",
    "CfprFabricVConMappingScheme",
    "CfprFabricVConTransportPref",
    "CfprFsmCompletion",
    "CfprFsmFsmStageStatus",
    "CfprLsAgentCapability",
    "CfprLsAgentMode",
    "CfprLsApply",
    "CfprLsAssignment",
    "CfprLsAssocState",
    "CfprLsComputeBindingOperState",
    "CfprLsConfigIssues",
    "CfprLsConfigState",
    "CfprLsConfigWarnings",
    "CfprLsFcZoneGroupSwitchId",
    "CfprLsFcZoneState",
    "CfprLsOperState",
    "CfprLsOwner",
    "CfprLsPowerState",
    "CfprLsResolveFromRemoteServer",
    "CfprLsServerFsmCurrentFsm",
    "CfprLsServerFsmStageName",
    "CfprLsServerFsmTaskFlags",
    "CfprLsServerFsmTaskItem",
    "CfprLsType",
    "CfprNetworkConfigIssues",
    "CfprNetworkSwitchId",
    "CfprPolicyPolicyOwner",
    "CfprServerConfigIssues",
    "CfprSmDeployType",
    "CfprStorageConfigIssues",
    "CfprStorageFcZoningType",
    "CfprVnicConfigIssues",
    "CfprVnicExternalMgmtIPMode",
    "CfprVnicIScsiConfigIssues",
    "CfprVnicMezzMappingScheme",
    "CfprVnicOrderScheme",
    "CfprVnicPlacement")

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

cfprLsObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46)
)
if mibBuilder.loadTexts:
    cfprLsObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprLsObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprLsObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprLsObjects.setDescription("MIB representation of the Cisco Firepower LS management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprLsAgentPolicyTable_Object = MibTable
cfprLsAgentPolicyTable = _CfprLsAgentPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1)
)
if mibBuilder.loadTexts:
    cfprLsAgentPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyTable.setDescription("Cisco Firepower ls:AgentPolicy managed object table")
_CfprLsAgentPolicyEntry_Object = MibTableRow
cfprLsAgentPolicyEntry = _CfprLsAgentPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1)
)
cfprLsAgentPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsAgentPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsAgentPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyEntry.setDescription("Entry for the cfprLsAgentPolicyTable table.")
_CfprLsAgentPolicyInstanceId_Type = CfprManagedObjectId
_CfprLsAgentPolicyInstanceId_Object = MibTableColumn
cfprLsAgentPolicyInstanceId = _CfprLsAgentPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 1),
    _CfprLsAgentPolicyInstanceId_Type()
)
cfprLsAgentPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsAgentPolicyDn_Type = CfprManagedObjectDn
_CfprLsAgentPolicyDn_Object = MibTableColumn
cfprLsAgentPolicyDn = _CfprLsAgentPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 2),
    _CfprLsAgentPolicyDn_Type()
)
cfprLsAgentPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyDn.setDescription("Cisco Firepower ls:AgentPolicy:dn managed object property")
_CfprLsAgentPolicyRn_Type = SnmpAdminString
_CfprLsAgentPolicyRn_Object = MibTableColumn
cfprLsAgentPolicyRn = _CfprLsAgentPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 3),
    _CfprLsAgentPolicyRn_Type()
)
cfprLsAgentPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyRn.setDescription("Cisco Firepower ls:AgentPolicy:rn managed object property")
_CfprLsAgentPolicyCapability_Type = CfprLsAgentCapability
_CfprLsAgentPolicyCapability_Object = MibTableColumn
cfprLsAgentPolicyCapability = _CfprLsAgentPolicyCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 4),
    _CfprLsAgentPolicyCapability_Type()
)
cfprLsAgentPolicyCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyCapability.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyCapability.setDescription("Cisco Firepower ls:AgentPolicy:capability managed object property")
_CfprLsAgentPolicyDescr_Type = SnmpAdminString
_CfprLsAgentPolicyDescr_Object = MibTableColumn
cfprLsAgentPolicyDescr = _CfprLsAgentPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 5),
    _CfprLsAgentPolicyDescr_Type()
)
cfprLsAgentPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyDescr.setDescription("Cisco Firepower ls:AgentPolicy:descr managed object property")
_CfprLsAgentPolicyIntId_Type = SnmpAdminString
_CfprLsAgentPolicyIntId_Object = MibTableColumn
cfprLsAgentPolicyIntId = _CfprLsAgentPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 6),
    _CfprLsAgentPolicyIntId_Type()
)
cfprLsAgentPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyIntId.setDescription("Cisco Firepower ls:AgentPolicy:intId managed object property")
_CfprLsAgentPolicyMode_Type = CfprLsAgentMode
_CfprLsAgentPolicyMode_Object = MibTableColumn
cfprLsAgentPolicyMode = _CfprLsAgentPolicyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 7),
    _CfprLsAgentPolicyMode_Type()
)
cfprLsAgentPolicyMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyMode.setDescription("Cisco Firepower ls:AgentPolicy:mode managed object property")
_CfprLsAgentPolicyName_Type = SnmpAdminString
_CfprLsAgentPolicyName_Object = MibTableColumn
cfprLsAgentPolicyName = _CfprLsAgentPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 8),
    _CfprLsAgentPolicyName_Type()
)
cfprLsAgentPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyName.setDescription("Cisco Firepower ls:AgentPolicy:name managed object property")
_CfprLsAgentPolicyPolicyLevel_Type = Gauge32
_CfprLsAgentPolicyPolicyLevel_Object = MibTableColumn
cfprLsAgentPolicyPolicyLevel = _CfprLsAgentPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 9),
    _CfprLsAgentPolicyPolicyLevel_Type()
)
cfprLsAgentPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyPolicyLevel.setDescription("Cisco Firepower ls:AgentPolicy:policyLevel managed object property")
_CfprLsAgentPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprLsAgentPolicyPolicyOwner_Object = MibTableColumn
cfprLsAgentPolicyPolicyOwner = _CfprLsAgentPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 1, 1, 10),
    _CfprLsAgentPolicyPolicyOwner_Type()
)
cfprLsAgentPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsAgentPolicyPolicyOwner.setDescription("Cisco Firepower ls:AgentPolicy:policyOwner managed object property")
_CfprLsBindingTable_Object = MibTable
cfprLsBindingTable = _CfprLsBindingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2)
)
if mibBuilder.loadTexts:
    cfprLsBindingTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingTable.setDescription("Cisco Firepower ls:Binding managed object table")
_CfprLsBindingEntry_Object = MibTableRow
cfprLsBindingEntry = _CfprLsBindingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1)
)
cfprLsBindingEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsBindingInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsBindingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingEntry.setDescription("Entry for the cfprLsBindingTable table.")
_CfprLsBindingInstanceId_Type = CfprManagedObjectId
_CfprLsBindingInstanceId_Object = MibTableColumn
cfprLsBindingInstanceId = _CfprLsBindingInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 1),
    _CfprLsBindingInstanceId_Type()
)
cfprLsBindingInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsBindingInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsBindingDn_Type = CfprManagedObjectDn
_CfprLsBindingDn_Object = MibTableColumn
cfprLsBindingDn = _CfprLsBindingDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 2),
    _CfprLsBindingDn_Type()
)
cfprLsBindingDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingDn.setDescription("Cisco Firepower ls:Binding:dn managed object property")
_CfprLsBindingRn_Type = SnmpAdminString
_CfprLsBindingRn_Object = MibTableColumn
cfprLsBindingRn = _CfprLsBindingRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 3),
    _CfprLsBindingRn_Type()
)
cfprLsBindingRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingRn.setDescription("Cisco Firepower ls:Binding:rn managed object property")
_CfprLsBindingAssignedToDn_Type = SnmpAdminString
_CfprLsBindingAssignedToDn_Object = MibTableColumn
cfprLsBindingAssignedToDn = _CfprLsBindingAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 4),
    _CfprLsBindingAssignedToDn_Type()
)
cfprLsBindingAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingAssignedToDn.setDescription("Cisco Firepower ls:Binding:assignedToDn managed object property")
_CfprLsBindingComputeEpDn_Type = SnmpAdminString
_CfprLsBindingComputeEpDn_Object = MibTableColumn
cfprLsBindingComputeEpDn = _CfprLsBindingComputeEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 5),
    _CfprLsBindingComputeEpDn_Type()
)
cfprLsBindingComputeEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingComputeEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingComputeEpDn.setDescription("Cisco Firepower ls:Binding:computeEpDn managed object property")
_CfprLsBindingIssues_Type = CfprLsConfigIssues
_CfprLsBindingIssues_Object = MibTableColumn
cfprLsBindingIssues = _CfprLsBindingIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 6),
    _CfprLsBindingIssues_Type()
)
cfprLsBindingIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingIssues.setDescription("Cisco Firepower ls:Binding:issues managed object property")
_CfprLsBindingName_Type = SnmpAdminString
_CfprLsBindingName_Object = MibTableColumn
cfprLsBindingName = _CfprLsBindingName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 7),
    _CfprLsBindingName_Type()
)
cfprLsBindingName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingName.setDescription("Cisco Firepower ls:Binding:name managed object property")
_CfprLsBindingOperState_Type = CfprLsComputeBindingOperState
_CfprLsBindingOperState_Object = MibTableColumn
cfprLsBindingOperState = _CfprLsBindingOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 8),
    _CfprLsBindingOperState_Type()
)
cfprLsBindingOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingOperState.setDescription("Cisco Firepower ls:Binding:operState managed object property")
_CfprLsBindingPnDn_Type = SnmpAdminString
_CfprLsBindingPnDn_Object = MibTableColumn
cfprLsBindingPnDn = _CfprLsBindingPnDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 9),
    _CfprLsBindingPnDn_Type()
)
cfprLsBindingPnDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingPnDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingPnDn.setDescription("Cisco Firepower ls:Binding:pnDn managed object property")
_CfprLsBindingRestrictMigration_Type = TruthValue
_CfprLsBindingRestrictMigration_Object = MibTableColumn
cfprLsBindingRestrictMigration = _CfprLsBindingRestrictMigration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 2, 1, 10),
    _CfprLsBindingRestrictMigration_Type()
)
cfprLsBindingRestrictMigration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsBindingRestrictMigration.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsBindingRestrictMigration.setDescription("Cisco Firepower ls:Binding:restrictMigration managed object property")
_CfprLsFcLocaleTable_Object = MibTable
cfprLsFcLocaleTable = _CfprLsFcLocaleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 3)
)
if mibBuilder.loadTexts:
    cfprLsFcLocaleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcLocaleTable.setDescription("Cisco Firepower ls:FcLocale managed object table")
_CfprLsFcLocaleEntry_Object = MibTableRow
cfprLsFcLocaleEntry = _CfprLsFcLocaleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 3, 1)
)
cfprLsFcLocaleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsFcLocaleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsFcLocaleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcLocaleEntry.setDescription("Entry for the cfprLsFcLocaleTable table.")
_CfprLsFcLocaleInstanceId_Type = CfprManagedObjectId
_CfprLsFcLocaleInstanceId_Object = MibTableColumn
cfprLsFcLocaleInstanceId = _CfprLsFcLocaleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 3, 1, 1),
    _CfprLsFcLocaleInstanceId_Type()
)
cfprLsFcLocaleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsFcLocaleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcLocaleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsFcLocaleDn_Type = CfprManagedObjectDn
_CfprLsFcLocaleDn_Object = MibTableColumn
cfprLsFcLocaleDn = _CfprLsFcLocaleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 3, 1, 2),
    _CfprLsFcLocaleDn_Type()
)
cfprLsFcLocaleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcLocaleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcLocaleDn.setDescription("Cisco Firepower ls:FcLocale:dn managed object property")
_CfprLsFcLocaleRn_Type = SnmpAdminString
_CfprLsFcLocaleRn_Object = MibTableColumn
cfprLsFcLocaleRn = _CfprLsFcLocaleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 3, 1, 3),
    _CfprLsFcLocaleRn_Type()
)
cfprLsFcLocaleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcLocaleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcLocaleRn.setDescription("Cisco Firepower ls:FcLocale:rn managed object property")
_CfprLsFcLocaleSwitchId_Type = CfprNetworkSwitchId
_CfprLsFcLocaleSwitchId_Object = MibTableColumn
cfprLsFcLocaleSwitchId = _CfprLsFcLocaleSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 3, 1, 4),
    _CfprLsFcLocaleSwitchId_Type()
)
cfprLsFcLocaleSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcLocaleSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcLocaleSwitchId.setDescription("Cisco Firepower ls:FcLocale:switchId managed object property")
_CfprLsFcZoneTable_Object = MibTable
cfprLsFcZoneTable = _CfprLsFcZoneTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4)
)
if mibBuilder.loadTexts:
    cfprLsFcZoneTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneTable.setDescription("Cisco Firepower ls:FcZone managed object table")
_CfprLsFcZoneEntry_Object = MibTableRow
cfprLsFcZoneEntry = _CfprLsFcZoneEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1)
)
cfprLsFcZoneEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsFcZoneInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsFcZoneEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneEntry.setDescription("Entry for the cfprLsFcZoneTable table.")
_CfprLsFcZoneInstanceId_Type = CfprManagedObjectId
_CfprLsFcZoneInstanceId_Object = MibTableColumn
cfprLsFcZoneInstanceId = _CfprLsFcZoneInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 1),
    _CfprLsFcZoneInstanceId_Type()
)
cfprLsFcZoneInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsFcZoneInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsFcZoneDn_Type = CfprManagedObjectDn
_CfprLsFcZoneDn_Object = MibTableColumn
cfprLsFcZoneDn = _CfprLsFcZoneDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 2),
    _CfprLsFcZoneDn_Type()
)
cfprLsFcZoneDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneDn.setDescription("Cisco Firepower ls:FcZone:dn managed object property")
_CfprLsFcZoneRn_Type = SnmpAdminString
_CfprLsFcZoneRn_Object = MibTableColumn
cfprLsFcZoneRn = _CfprLsFcZoneRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 3),
    _CfprLsFcZoneRn_Type()
)
cfprLsFcZoneRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneRn.setDescription("Cisco Firepower ls:FcZone:rn managed object property")
_CfprLsFcZoneAdminState_Type = CfprLsFcZoneState
_CfprLsFcZoneAdminState_Object = MibTableColumn
cfprLsFcZoneAdminState = _CfprLsFcZoneAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 4),
    _CfprLsFcZoneAdminState_Type()
)
cfprLsFcZoneAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneAdminState.setDescription("Cisco Firepower ls:FcZone:adminState managed object property")
_CfprLsFcZoneId_Type = Gauge32
_CfprLsFcZoneId_Object = MibTableColumn
cfprLsFcZoneId = _CfprLsFcZoneId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 5),
    _CfprLsFcZoneId_Type()
)
cfprLsFcZoneId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneId.setDescription("Cisco Firepower ls:FcZone:id managed object property")
_CfprLsFcZoneIdentity_Type = SnmpAdminString
_CfprLsFcZoneIdentity_Object = MibTableColumn
cfprLsFcZoneIdentity = _CfprLsFcZoneIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 6),
    _CfprLsFcZoneIdentity_Type()
)
cfprLsFcZoneIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneIdentity.setDescription("Cisco Firepower ls:FcZone:identity managed object property")
_CfprLsFcZoneIniName_Type = SnmpAdminString
_CfprLsFcZoneIniName_Object = MibTableColumn
cfprLsFcZoneIniName = _CfprLsFcZoneIniName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 7),
    _CfprLsFcZoneIniName_Type()
)
cfprLsFcZoneIniName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneIniName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneIniName.setDescription("Cisco Firepower ls:FcZone:iniName managed object property")
_CfprLsFcZoneName_Type = SnmpAdminString
_CfprLsFcZoneName_Object = MibTableColumn
cfprLsFcZoneName = _CfprLsFcZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 8),
    _CfprLsFcZoneName_Type()
)
cfprLsFcZoneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneName.setDescription("Cisco Firepower ls:FcZone:name managed object property")
_CfprLsFcZoneOperState_Type = CfprLsFcZoneState
_CfprLsFcZoneOperState_Object = MibTableColumn
cfprLsFcZoneOperState = _CfprLsFcZoneOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 9),
    _CfprLsFcZoneOperState_Type()
)
cfprLsFcZoneOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneOperState.setDescription("Cisco Firepower ls:FcZone:operState managed object property")
_CfprLsFcZonePeerDn_Type = SnmpAdminString
_CfprLsFcZonePeerDn_Object = MibTableColumn
cfprLsFcZonePeerDn = _CfprLsFcZonePeerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 10),
    _CfprLsFcZonePeerDn_Type()
)
cfprLsFcZonePeerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZonePeerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZonePeerDn.setDescription("Cisco Firepower ls:FcZone:peerDn managed object property")
_CfprLsFcZoneSwitchId_Type = CfprNetworkSwitchId
_CfprLsFcZoneSwitchId_Object = MibTableColumn
cfprLsFcZoneSwitchId = _CfprLsFcZoneSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 11),
    _CfprLsFcZoneSwitchId_Type()
)
cfprLsFcZoneSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneSwitchId.setDescription("Cisco Firepower ls:FcZone:switchId managed object property")
_CfprLsFcZoneUsrLbl_Type = SnmpAdminString
_CfprLsFcZoneUsrLbl_Object = MibTableColumn
cfprLsFcZoneUsrLbl = _CfprLsFcZoneUsrLbl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 12),
    _CfprLsFcZoneUsrLbl_Type()
)
cfprLsFcZoneUsrLbl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneUsrLbl.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneUsrLbl.setDescription("Cisco Firepower ls:FcZone:usrLbl managed object property")
_CfprLsFcZoneVnetId_Type = Gauge32
_CfprLsFcZoneVnetId_Object = MibTableColumn
cfprLsFcZoneVnetId = _CfprLsFcZoneVnetId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 13),
    _CfprLsFcZoneVnetId_Type()
)
cfprLsFcZoneVnetId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneVnetId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneVnetId.setDescription("Cisco Firepower ls:FcZone:vnetId managed object property")
_CfprLsFcZoneZoningType_Type = CfprStorageFcZoningType
_CfprLsFcZoneZoningType_Object = MibTableColumn
cfprLsFcZoneZoningType = _CfprLsFcZoneZoningType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 4, 1, 14),
    _CfprLsFcZoneZoningType_Type()
)
cfprLsFcZoneZoningType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneZoningType.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneZoningType.setDescription("Cisco Firepower ls:FcZone:zoningType managed object property")
_CfprLsFcZoneGroupTable_Object = MibTable
cfprLsFcZoneGroupTable = _CfprLsFcZoneGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5)
)
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupTable.setDescription("Cisco Firepower ls:FcZoneGroup managed object table")
_CfprLsFcZoneGroupEntry_Object = MibTableRow
cfprLsFcZoneGroupEntry = _CfprLsFcZoneGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5, 1)
)
cfprLsFcZoneGroupEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsFcZoneGroupInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupEntry.setDescription("Entry for the cfprLsFcZoneGroupTable table.")
_CfprLsFcZoneGroupInstanceId_Type = CfprManagedObjectId
_CfprLsFcZoneGroupInstanceId_Object = MibTableColumn
cfprLsFcZoneGroupInstanceId = _CfprLsFcZoneGroupInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5, 1, 1),
    _CfprLsFcZoneGroupInstanceId_Type()
)
cfprLsFcZoneGroupInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsFcZoneGroupDn_Type = CfprManagedObjectDn
_CfprLsFcZoneGroupDn_Object = MibTableColumn
cfprLsFcZoneGroupDn = _CfprLsFcZoneGroupDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5, 1, 2),
    _CfprLsFcZoneGroupDn_Type()
)
cfprLsFcZoneGroupDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupDn.setDescription("Cisco Firepower ls:FcZoneGroup:dn managed object property")
_CfprLsFcZoneGroupRn_Type = SnmpAdminString
_CfprLsFcZoneGroupRn_Object = MibTableColumn
cfprLsFcZoneGroupRn = _CfprLsFcZoneGroupRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5, 1, 3),
    _CfprLsFcZoneGroupRn_Type()
)
cfprLsFcZoneGroupRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupRn.setDescription("Cisco Firepower ls:FcZoneGroup:rn managed object property")
_CfprLsFcZoneGroupId_Type = Gauge32
_CfprLsFcZoneGroupId_Object = MibTableColumn
cfprLsFcZoneGroupId = _CfprLsFcZoneGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5, 1, 4),
    _CfprLsFcZoneGroupId_Type()
)
cfprLsFcZoneGroupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupId.setDescription("Cisco Firepower ls:FcZoneGroup:id managed object property")
_CfprLsFcZoneGroupName_Type = SnmpAdminString
_CfprLsFcZoneGroupName_Object = MibTableColumn
cfprLsFcZoneGroupName = _CfprLsFcZoneGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5, 1, 5),
    _CfprLsFcZoneGroupName_Type()
)
cfprLsFcZoneGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupName.setDescription("Cisco Firepower ls:FcZoneGroup:name managed object property")
_CfprLsFcZoneGroupSwitchId_Type = CfprLsFcZoneGroupSwitchId
_CfprLsFcZoneGroupSwitchId_Object = MibTableColumn
cfprLsFcZoneGroupSwitchId = _CfprLsFcZoneGroupSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 5, 1, 6),
    _CfprLsFcZoneGroupSwitchId_Type()
)
cfprLsFcZoneGroupSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsFcZoneGroupSwitchId.setDescription("Cisco Firepower ls:FcZoneGroup:switchId managed object property")
_CfprLsIssuesTable_Object = MibTable
cfprLsIssuesTable = _CfprLsIssuesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6)
)
if mibBuilder.loadTexts:
    cfprLsIssuesTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesTable.setDescription("Cisco Firepower ls:Issues managed object table")
_CfprLsIssuesEntry_Object = MibTableRow
cfprLsIssuesEntry = _CfprLsIssuesEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1)
)
cfprLsIssuesEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsIssuesInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsIssuesEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesEntry.setDescription("Entry for the cfprLsIssuesTable table.")
_CfprLsIssuesInstanceId_Type = CfprManagedObjectId
_CfprLsIssuesInstanceId_Object = MibTableColumn
cfprLsIssuesInstanceId = _CfprLsIssuesInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 1),
    _CfprLsIssuesInstanceId_Type()
)
cfprLsIssuesInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsIssuesInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsIssuesDn_Type = CfprManagedObjectDn
_CfprLsIssuesDn_Object = MibTableColumn
cfprLsIssuesDn = _CfprLsIssuesDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 2),
    _CfprLsIssuesDn_Type()
)
cfprLsIssuesDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesDn.setDescription("Cisco Firepower ls:Issues:dn managed object property")
_CfprLsIssuesRn_Type = SnmpAdminString
_CfprLsIssuesRn_Object = MibTableColumn
cfprLsIssuesRn = _CfprLsIssuesRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 3),
    _CfprLsIssuesRn_Type()
)
cfprLsIssuesRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesRn.setDescription("Cisco Firepower ls:Issues:rn managed object property")
_CfprLsIssuesConfigWarnings_Type = CfprLsConfigWarnings
_CfprLsIssuesConfigWarnings_Object = MibTableColumn
cfprLsIssuesConfigWarnings = _CfprLsIssuesConfigWarnings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 4),
    _CfprLsIssuesConfigWarnings_Type()
)
cfprLsIssuesConfigWarnings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesConfigWarnings.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesConfigWarnings.setDescription("Cisco Firepower ls:Issues:configWarnings managed object property")
_CfprLsIssuesIscsiConfigIssues_Type = CfprVnicIScsiConfigIssues
_CfprLsIssuesIscsiConfigIssues_Object = MibTableColumn
cfprLsIssuesIscsiConfigIssues = _CfprLsIssuesIscsiConfigIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 5),
    _CfprLsIssuesIscsiConfigIssues_Type()
)
cfprLsIssuesIscsiConfigIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesIscsiConfigIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesIscsiConfigIssues.setDescription("Cisco Firepower ls:Issues:iscsiConfigIssues managed object property")
_CfprLsIssuesNetworkConfigIssues_Type = CfprNetworkConfigIssues
_CfprLsIssuesNetworkConfigIssues_Object = MibTableColumn
cfprLsIssuesNetworkConfigIssues = _CfprLsIssuesNetworkConfigIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 6),
    _CfprLsIssuesNetworkConfigIssues_Type()
)
cfprLsIssuesNetworkConfigIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesNetworkConfigIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesNetworkConfigIssues.setDescription("Cisco Firepower ls:Issues:networkConfigIssues managed object property")
_CfprLsIssuesServerConfigIssues_Type = CfprServerConfigIssues
_CfprLsIssuesServerConfigIssues_Object = MibTableColumn
cfprLsIssuesServerConfigIssues = _CfprLsIssuesServerConfigIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 7),
    _CfprLsIssuesServerConfigIssues_Type()
)
cfprLsIssuesServerConfigIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesServerConfigIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesServerConfigIssues.setDescription("Cisco Firepower ls:Issues:serverConfigIssues managed object property")
_CfprLsIssuesStorageConfigIssues_Type = CfprStorageConfigIssues
_CfprLsIssuesStorageConfigIssues_Object = MibTableColumn
cfprLsIssuesStorageConfigIssues = _CfprLsIssuesStorageConfigIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 8),
    _CfprLsIssuesStorageConfigIssues_Type()
)
cfprLsIssuesStorageConfigIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesStorageConfigIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesStorageConfigIssues.setDescription("Cisco Firepower ls:Issues:storageConfigIssues managed object property")
_CfprLsIssuesVnicConfigIssues_Type = CfprVnicConfigIssues
_CfprLsIssuesVnicConfigIssues_Object = MibTableColumn
cfprLsIssuesVnicConfigIssues = _CfprLsIssuesVnicConfigIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 6, 1, 9),
    _CfprLsIssuesVnicConfigIssues_Type()
)
cfprLsIssuesVnicConfigIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsIssuesVnicConfigIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsIssuesVnicConfigIssues.setDescription("Cisco Firepower ls:Issues:vnicConfigIssues managed object property")
_CfprLsPowerTable_Object = MibTable
cfprLsPowerTable = _CfprLsPowerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 7)
)
if mibBuilder.loadTexts:
    cfprLsPowerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsPowerTable.setDescription("Cisco Firepower ls:Power managed object table")
_CfprLsPowerEntry_Object = MibTableRow
cfprLsPowerEntry = _CfprLsPowerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 7, 1)
)
cfprLsPowerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsPowerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsPowerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsPowerEntry.setDescription("Entry for the cfprLsPowerTable table.")
_CfprLsPowerInstanceId_Type = CfprManagedObjectId
_CfprLsPowerInstanceId_Object = MibTableColumn
cfprLsPowerInstanceId = _CfprLsPowerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 7, 1, 1),
    _CfprLsPowerInstanceId_Type()
)
cfprLsPowerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsPowerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsPowerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsPowerDn_Type = CfprManagedObjectDn
_CfprLsPowerDn_Object = MibTableColumn
cfprLsPowerDn = _CfprLsPowerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 7, 1, 2),
    _CfprLsPowerDn_Type()
)
cfprLsPowerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsPowerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsPowerDn.setDescription("Cisco Firepower ls:Power:dn managed object property")
_CfprLsPowerRn_Type = SnmpAdminString
_CfprLsPowerRn_Object = MibTableColumn
cfprLsPowerRn = _CfprLsPowerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 7, 1, 3),
    _CfprLsPowerRn_Type()
)
cfprLsPowerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsPowerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsPowerRn.setDescription("Cisco Firepower ls:Power:rn managed object property")
_CfprLsPowerState_Type = CfprLsPowerState
_CfprLsPowerState_Object = MibTableColumn
cfprLsPowerState = _CfprLsPowerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 7, 1, 4),
    _CfprLsPowerState_Type()
)
cfprLsPowerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsPowerState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsPowerState.setDescription("Cisco Firepower ls:Power:state managed object property")
_CfprLsPowerAllocPolicyName_Type = SnmpAdminString
_CfprLsPowerAllocPolicyName_Object = MibTableColumn
cfprLsPowerAllocPolicyName = _CfprLsPowerAllocPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 7, 1, 5),
    _CfprLsPowerAllocPolicyName_Type()
)
cfprLsPowerAllocPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsPowerAllocPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsPowerAllocPolicyName.setDescription("Cisco Firepower ls:Power:allocPolicyName managed object property")
_CfprLsRequirementTable_Object = MibTable
cfprLsRequirementTable = _CfprLsRequirementTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8)
)
if mibBuilder.loadTexts:
    cfprLsRequirementTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementTable.setDescription("Cisco Firepower ls:Requirement managed object table")
_CfprLsRequirementEntry_Object = MibTableRow
cfprLsRequirementEntry = _CfprLsRequirementEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1)
)
cfprLsRequirementEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsRequirementInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsRequirementEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementEntry.setDescription("Entry for the cfprLsRequirementTable table.")
_CfprLsRequirementInstanceId_Type = CfprManagedObjectId
_CfprLsRequirementInstanceId_Object = MibTableColumn
cfprLsRequirementInstanceId = _CfprLsRequirementInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 1),
    _CfprLsRequirementInstanceId_Type()
)
cfprLsRequirementInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsRequirementInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsRequirementDn_Type = CfprManagedObjectDn
_CfprLsRequirementDn_Object = MibTableColumn
cfprLsRequirementDn = _CfprLsRequirementDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 2),
    _CfprLsRequirementDn_Type()
)
cfprLsRequirementDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementDn.setDescription("Cisco Firepower ls:Requirement:dn managed object property")
_CfprLsRequirementRn_Type = SnmpAdminString
_CfprLsRequirementRn_Object = MibTableColumn
cfprLsRequirementRn = _CfprLsRequirementRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 3),
    _CfprLsRequirementRn_Type()
)
cfprLsRequirementRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementRn.setDescription("Cisco Firepower ls:Requirement:rn managed object property")
_CfprLsRequirementAssignedToDn_Type = SnmpAdminString
_CfprLsRequirementAssignedToDn_Object = MibTableColumn
cfprLsRequirementAssignedToDn = _CfprLsRequirementAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 4),
    _CfprLsRequirementAssignedToDn_Type()
)
cfprLsRequirementAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementAssignedToDn.setDescription("Cisco Firepower ls:Requirement:assignedToDn managed object property")
_CfprLsRequirementComputeEpDn_Type = SnmpAdminString
_CfprLsRequirementComputeEpDn_Object = MibTableColumn
cfprLsRequirementComputeEpDn = _CfprLsRequirementComputeEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 5),
    _CfprLsRequirementComputeEpDn_Type()
)
cfprLsRequirementComputeEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementComputeEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementComputeEpDn.setDescription("Cisco Firepower ls:Requirement:computeEpDn managed object property")
_CfprLsRequirementIssues_Type = CfprLsConfigIssues
_CfprLsRequirementIssues_Object = MibTableColumn
cfprLsRequirementIssues = _CfprLsRequirementIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 6),
    _CfprLsRequirementIssues_Type()
)
cfprLsRequirementIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementIssues.setDescription("Cisco Firepower ls:Requirement:issues managed object property")
_CfprLsRequirementName_Type = SnmpAdminString
_CfprLsRequirementName_Object = MibTableColumn
cfprLsRequirementName = _CfprLsRequirementName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 7),
    _CfprLsRequirementName_Type()
)
cfprLsRequirementName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementName.setDescription("Cisco Firepower ls:Requirement:name managed object property")
_CfprLsRequirementOperName_Type = SnmpAdminString
_CfprLsRequirementOperName_Object = MibTableColumn
cfprLsRequirementOperName = _CfprLsRequirementOperName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 8),
    _CfprLsRequirementOperName_Type()
)
cfprLsRequirementOperName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementOperName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementOperName.setDescription("Cisco Firepower ls:Requirement:operName managed object property")
_CfprLsRequirementOperState_Type = CfprLsComputeBindingOperState
_CfprLsRequirementOperState_Object = MibTableColumn
cfprLsRequirementOperState = _CfprLsRequirementOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 9),
    _CfprLsRequirementOperState_Type()
)
cfprLsRequirementOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementOperState.setDescription("Cisco Firepower ls:Requirement:operState managed object property")
_CfprLsRequirementPnDn_Type = SnmpAdminString
_CfprLsRequirementPnDn_Object = MibTableColumn
cfprLsRequirementPnDn = _CfprLsRequirementPnDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 10),
    _CfprLsRequirementPnDn_Type()
)
cfprLsRequirementPnDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementPnDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementPnDn.setDescription("Cisco Firepower ls:Requirement:pnDn managed object property")
_CfprLsRequirementPnPoolDn_Type = SnmpAdminString
_CfprLsRequirementPnPoolDn_Object = MibTableColumn
cfprLsRequirementPnPoolDn = _CfprLsRequirementPnPoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 11),
    _CfprLsRequirementPnPoolDn_Type()
)
cfprLsRequirementPnPoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementPnPoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementPnPoolDn.setDescription("Cisco Firepower ls:Requirement:pnPoolDn managed object property")
_CfprLsRequirementQualifier_Type = SnmpAdminString
_CfprLsRequirementQualifier_Object = MibTableColumn
cfprLsRequirementQualifier = _CfprLsRequirementQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 12),
    _CfprLsRequirementQualifier_Type()
)
cfprLsRequirementQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementQualifier.setDescription("Cisco Firepower ls:Requirement:qualifier managed object property")
_CfprLsRequirementRestrictMigration_Type = TruthValue
_CfprLsRequirementRestrictMigration_Object = MibTableColumn
cfprLsRequirementRestrictMigration = _CfprLsRequirementRestrictMigration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 8, 1, 13),
    _CfprLsRequirementRestrictMigration_Type()
)
cfprLsRequirementRestrictMigration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsRequirementRestrictMigration.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsRequirementRestrictMigration.setDescription("Cisco Firepower ls:Requirement:restrictMigration managed object property")
_CfprLsServerTable_Object = MibTable
cfprLsServerTable = _CfprLsServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9)
)
if mibBuilder.loadTexts:
    cfprLsServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerTable.setDescription("Cisco Firepower ls:Server managed object table")
_CfprLsServerEntry_Object = MibTableRow
cfprLsServerEntry = _CfprLsServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1)
)
cfprLsServerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsServerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerEntry.setDescription("Entry for the cfprLsServerTable table.")
_CfprLsServerInstanceId_Type = CfprManagedObjectId
_CfprLsServerInstanceId_Object = MibTableColumn
cfprLsServerInstanceId = _CfprLsServerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 1),
    _CfprLsServerInstanceId_Type()
)
cfprLsServerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsServerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsServerDn_Type = CfprManagedObjectDn
_CfprLsServerDn_Object = MibTableColumn
cfprLsServerDn = _CfprLsServerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 2),
    _CfprLsServerDn_Type()
)
cfprLsServerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerDn.setDescription("Cisco Firepower ls:Server:dn managed object property")
_CfprLsServerRn_Type = SnmpAdminString
_CfprLsServerRn_Object = MibTableColumn
cfprLsServerRn = _CfprLsServerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 3),
    _CfprLsServerRn_Type()
)
cfprLsServerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerRn.setDescription("Cisco Firepower ls:Server:rn managed object property")
_CfprLsServerAgentPolicyName_Type = SnmpAdminString
_CfprLsServerAgentPolicyName_Object = MibTableColumn
cfprLsServerAgentPolicyName = _CfprLsServerAgentPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 4),
    _CfprLsServerAgentPolicyName_Type()
)
cfprLsServerAgentPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerAgentPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAgentPolicyName.setDescription("Cisco Firepower ls:Server:agentPolicyName managed object property")
_CfprLsServerAssignState_Type = CfprLsAssignment
_CfprLsServerAssignState_Object = MibTableColumn
cfprLsServerAssignState = _CfprLsServerAssignState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 5),
    _CfprLsServerAssignState_Type()
)
cfprLsServerAssignState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerAssignState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAssignState.setDescription("Cisco Firepower ls:Server:assignState managed object property")
_CfprLsServerAssocState_Type = CfprLsAssocState
_CfprLsServerAssocState_Object = MibTableColumn
cfprLsServerAssocState = _CfprLsServerAssocState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 6),
    _CfprLsServerAssocState_Type()
)
cfprLsServerAssocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerAssocState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAssocState.setDescription("Cisco Firepower ls:Server:assocState managed object property")
_CfprLsServerBiosProfileName_Type = SnmpAdminString
_CfprLsServerBiosProfileName_Object = MibTableColumn
cfprLsServerBiosProfileName = _CfprLsServerBiosProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 7),
    _CfprLsServerBiosProfileName_Type()
)
cfprLsServerBiosProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerBiosProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerBiosProfileName.setDescription("Cisco Firepower ls:Server:biosProfileName managed object property")
_CfprLsServerBootPolicyName_Type = SnmpAdminString
_CfprLsServerBootPolicyName_Object = MibTableColumn
cfprLsServerBootPolicyName = _CfprLsServerBootPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 8),
    _CfprLsServerBootPolicyName_Type()
)
cfprLsServerBootPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerBootPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerBootPolicyName.setDescription("Cisco Firepower ls:Server:bootPolicyName managed object property")
_CfprLsServerConfigQualifier_Type = CfprLsConfigIssues
_CfprLsServerConfigQualifier_Object = MibTableColumn
cfprLsServerConfigQualifier = _CfprLsServerConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 9),
    _CfprLsServerConfigQualifier_Type()
)
cfprLsServerConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerConfigQualifier.setDescription("Cisco Firepower ls:Server:configQualifier managed object property")
_CfprLsServerConfigState_Type = CfprLsConfigState
_CfprLsServerConfigState_Object = MibTableColumn
cfprLsServerConfigState = _CfprLsServerConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 10),
    _CfprLsServerConfigState_Type()
)
cfprLsServerConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerConfigState.setDescription("Cisco Firepower ls:Server:configState managed object property")
_CfprLsServerDescr_Type = SnmpAdminString
_CfprLsServerDescr_Object = MibTableColumn
cfprLsServerDescr = _CfprLsServerDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 11),
    _CfprLsServerDescr_Type()
)
cfprLsServerDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerDescr.setDescription("Cisco Firepower ls:Server:descr managed object property")
_CfprLsServerDynamicConPolicyName_Type = SnmpAdminString
_CfprLsServerDynamicConPolicyName_Object = MibTableColumn
cfprLsServerDynamicConPolicyName = _CfprLsServerDynamicConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 12),
    _CfprLsServerDynamicConPolicyName_Type()
)
cfprLsServerDynamicConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerDynamicConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerDynamicConPolicyName.setDescription("Cisco Firepower ls:Server:dynamicConPolicyName managed object property")
_CfprLsServerExtIPPoolName_Type = SnmpAdminString
_CfprLsServerExtIPPoolName_Object = MibTableColumn
cfprLsServerExtIPPoolName = _CfprLsServerExtIPPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 13),
    _CfprLsServerExtIPPoolName_Type()
)
cfprLsServerExtIPPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerExtIPPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtIPPoolName.setDescription("Cisco Firepower ls:Server:extIPPoolName managed object property")
_CfprLsServerExtIPState_Type = CfprVnicExternalMgmtIPMode
_CfprLsServerExtIPState_Object = MibTableColumn
cfprLsServerExtIPState = _CfprLsServerExtIPState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 14),
    _CfprLsServerExtIPState_Type()
)
cfprLsServerExtIPState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerExtIPState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtIPState.setDescription("Cisco Firepower ls:Server:extIPState managed object property")
_CfprLsServerFltAggr_Type = Unsigned64
_CfprLsServerFltAggr_Object = MibTableColumn
cfprLsServerFltAggr = _CfprLsServerFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 15),
    _CfprLsServerFltAggr_Type()
)
cfprLsServerFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFltAggr.setDescription("Cisco Firepower ls:Server:fltAggr managed object property")
_CfprLsServerFsmDescr_Type = SnmpAdminString
_CfprLsServerFsmDescr_Object = MibTableColumn
cfprLsServerFsmDescr = _CfprLsServerFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 16),
    _CfprLsServerFsmDescr_Type()
)
cfprLsServerFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmDescr.setDescription("Cisco Firepower ls:Server:fsmDescr managed object property")
_CfprLsServerFsmFlags_Type = SnmpAdminString
_CfprLsServerFsmFlags_Object = MibTableColumn
cfprLsServerFsmFlags = _CfprLsServerFsmFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 17),
    _CfprLsServerFsmFlags_Type()
)
cfprLsServerFsmFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmFlags.setDescription("Cisco Firepower ls:Server:fsmFlags managed object property")
_CfprLsServerFsmPrev_Type = SnmpAdminString
_CfprLsServerFsmPrev_Object = MibTableColumn
cfprLsServerFsmPrev = _CfprLsServerFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 18),
    _CfprLsServerFsmPrev_Type()
)
cfprLsServerFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmPrev.setDescription("Cisco Firepower ls:Server:fsmPrev managed object property")
_CfprLsServerFsmProgr_Type = Gauge32
_CfprLsServerFsmProgr_Object = MibTableColumn
cfprLsServerFsmProgr = _CfprLsServerFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 19),
    _CfprLsServerFsmProgr_Type()
)
cfprLsServerFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmProgr.setDescription("Cisco Firepower ls:Server:fsmProgr managed object property")
_CfprLsServerFsmRmtInvErrCode_Type = Gauge32
_CfprLsServerFsmRmtInvErrCode_Object = MibTableColumn
cfprLsServerFsmRmtInvErrCode = _CfprLsServerFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 20),
    _CfprLsServerFsmRmtInvErrCode_Type()
)
cfprLsServerFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtInvErrCode.setDescription("Cisco Firepower ls:Server:fsmRmtInvErrCode managed object property")
_CfprLsServerFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprLsServerFsmRmtInvErrDescr_Object = MibTableColumn
cfprLsServerFsmRmtInvErrDescr = _CfprLsServerFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 21),
    _CfprLsServerFsmRmtInvErrDescr_Type()
)
cfprLsServerFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtInvErrDescr.setDescription("Cisco Firepower ls:Server:fsmRmtInvErrDescr managed object property")
_CfprLsServerFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprLsServerFsmRmtInvRslt_Object = MibTableColumn
cfprLsServerFsmRmtInvRslt = _CfprLsServerFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 22),
    _CfprLsServerFsmRmtInvRslt_Type()
)
cfprLsServerFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtInvRslt.setDescription("Cisco Firepower ls:Server:fsmRmtInvRslt managed object property")
_CfprLsServerFsmStageDescr_Type = SnmpAdminString
_CfprLsServerFsmStageDescr_Object = MibTableColumn
cfprLsServerFsmStageDescr = _CfprLsServerFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 23),
    _CfprLsServerFsmStageDescr_Type()
)
cfprLsServerFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageDescr.setDescription("Cisco Firepower ls:Server:fsmStageDescr managed object property")
_CfprLsServerFsmStamp_Type = DateAndTime
_CfprLsServerFsmStamp_Object = MibTableColumn
cfprLsServerFsmStamp = _CfprLsServerFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 24),
    _CfprLsServerFsmStamp_Type()
)
cfprLsServerFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStamp.setDescription("Cisco Firepower ls:Server:fsmStamp managed object property")
_CfprLsServerFsmStatus_Type = SnmpAdminString
_CfprLsServerFsmStatus_Object = MibTableColumn
cfprLsServerFsmStatus = _CfprLsServerFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 25),
    _CfprLsServerFsmStatus_Type()
)
cfprLsServerFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStatus.setDescription("Cisco Firepower ls:Server:fsmStatus managed object property")
_CfprLsServerFsmTry_Type = Gauge32
_CfprLsServerFsmTry_Object = MibTableColumn
cfprLsServerFsmTry = _CfprLsServerFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 26),
    _CfprLsServerFsmTry_Type()
)
cfprLsServerFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTry.setDescription("Cisco Firepower ls:Server:fsmTry managed object property")
_CfprLsServerHostFwPolicyName_Type = SnmpAdminString
_CfprLsServerHostFwPolicyName_Object = MibTableColumn
cfprLsServerHostFwPolicyName = _CfprLsServerHostFwPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 27),
    _CfprLsServerHostFwPolicyName_Type()
)
cfprLsServerHostFwPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerHostFwPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerHostFwPolicyName.setDescription("Cisco Firepower ls:Server:hostFwPolicyName managed object property")
_CfprLsServerIdentPoolName_Type = SnmpAdminString
_CfprLsServerIdentPoolName_Object = MibTableColumn
cfprLsServerIdentPoolName = _CfprLsServerIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 28),
    _CfprLsServerIdentPoolName_Type()
)
cfprLsServerIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerIdentPoolName.setDescription("Cisco Firepower ls:Server:identPoolName managed object property")
_CfprLsServerIntId_Type = SnmpAdminString
_CfprLsServerIntId_Object = MibTableColumn
cfprLsServerIntId = _CfprLsServerIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 29),
    _CfprLsServerIntId_Type()
)
cfprLsServerIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerIntId.setDescription("Cisco Firepower ls:Server:intId managed object property")
_CfprLsServerKvmMgmtPolicyName_Type = SnmpAdminString
_CfprLsServerKvmMgmtPolicyName_Object = MibTableColumn
cfprLsServerKvmMgmtPolicyName = _CfprLsServerKvmMgmtPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 30),
    _CfprLsServerKvmMgmtPolicyName_Type()
)
cfprLsServerKvmMgmtPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerKvmMgmtPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerKvmMgmtPolicyName.setDescription("Cisco Firepower ls:Server:kvmMgmtPolicyName managed object property")
_CfprLsServerLocalDiskPolicyName_Type = SnmpAdminString
_CfprLsServerLocalDiskPolicyName_Object = MibTableColumn
cfprLsServerLocalDiskPolicyName = _CfprLsServerLocalDiskPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 31),
    _CfprLsServerLocalDiskPolicyName_Type()
)
cfprLsServerLocalDiskPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerLocalDiskPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerLocalDiskPolicyName.setDescription("Cisco Firepower ls:Server:localDiskPolicyName managed object property")
_CfprLsServerMaintPolicyName_Type = SnmpAdminString
_CfprLsServerMaintPolicyName_Object = MibTableColumn
cfprLsServerMaintPolicyName = _CfprLsServerMaintPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 32),
    _CfprLsServerMaintPolicyName_Type()
)
cfprLsServerMaintPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerMaintPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerMaintPolicyName.setDescription("Cisco Firepower ls:Server:maintPolicyName managed object property")
_CfprLsServerMgmtAccessPolicyName_Type = SnmpAdminString
_CfprLsServerMgmtAccessPolicyName_Object = MibTableColumn
cfprLsServerMgmtAccessPolicyName = _CfprLsServerMgmtAccessPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 33),
    _CfprLsServerMgmtAccessPolicyName_Type()
)
cfprLsServerMgmtAccessPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerMgmtAccessPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerMgmtAccessPolicyName.setDescription("Cisco Firepower ls:Server:mgmtAccessPolicyName managed object property")
_CfprLsServerMgmtFwPolicyName_Type = SnmpAdminString
_CfprLsServerMgmtFwPolicyName_Object = MibTableColumn
cfprLsServerMgmtFwPolicyName = _CfprLsServerMgmtFwPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 34),
    _CfprLsServerMgmtFwPolicyName_Type()
)
cfprLsServerMgmtFwPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerMgmtFwPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerMgmtFwPolicyName.setDescription("Cisco Firepower ls:Server:mgmtFwPolicyName managed object property")
_CfprLsServerName_Type = SnmpAdminString
_CfprLsServerName_Object = MibTableColumn
cfprLsServerName = _CfprLsServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 35),
    _CfprLsServerName_Type()
)
cfprLsServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerName.setDescription("Cisco Firepower ls:Server:name managed object property")
_CfprLsServerOperBiosProfileName_Type = SnmpAdminString
_CfprLsServerOperBiosProfileName_Object = MibTableColumn
cfprLsServerOperBiosProfileName = _CfprLsServerOperBiosProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 36),
    _CfprLsServerOperBiosProfileName_Type()
)
cfprLsServerOperBiosProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperBiosProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperBiosProfileName.setDescription("Cisco Firepower ls:Server:operBiosProfileName managed object property")
_CfprLsServerOperBootPolicyName_Type = SnmpAdminString
_CfprLsServerOperBootPolicyName_Object = MibTableColumn
cfprLsServerOperBootPolicyName = _CfprLsServerOperBootPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 37),
    _CfprLsServerOperBootPolicyName_Type()
)
cfprLsServerOperBootPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperBootPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperBootPolicyName.setDescription("Cisco Firepower ls:Server:operBootPolicyName managed object property")
_CfprLsServerOperDynamicConPolicyName_Type = SnmpAdminString
_CfprLsServerOperDynamicConPolicyName_Object = MibTableColumn
cfprLsServerOperDynamicConPolicyName = _CfprLsServerOperDynamicConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 38),
    _CfprLsServerOperDynamicConPolicyName_Type()
)
cfprLsServerOperDynamicConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperDynamicConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperDynamicConPolicyName.setDescription("Cisco Firepower ls:Server:operDynamicConPolicyName managed object property")
_CfprLsServerOperExtIPPoolName_Type = SnmpAdminString
_CfprLsServerOperExtIPPoolName_Object = MibTableColumn
cfprLsServerOperExtIPPoolName = _CfprLsServerOperExtIPPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 39),
    _CfprLsServerOperExtIPPoolName_Type()
)
cfprLsServerOperExtIPPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperExtIPPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperExtIPPoolName.setDescription("Cisco Firepower ls:Server:operExtIPPoolName managed object property")
_CfprLsServerOperHostFwPolicyName_Type = SnmpAdminString
_CfprLsServerOperHostFwPolicyName_Object = MibTableColumn
cfprLsServerOperHostFwPolicyName = _CfprLsServerOperHostFwPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 40),
    _CfprLsServerOperHostFwPolicyName_Type()
)
cfprLsServerOperHostFwPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperHostFwPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperHostFwPolicyName.setDescription("Cisco Firepower ls:Server:operHostFwPolicyName managed object property")
_CfprLsServerOperIdentPoolName_Type = SnmpAdminString
_CfprLsServerOperIdentPoolName_Object = MibTableColumn
cfprLsServerOperIdentPoolName = _CfprLsServerOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 41),
    _CfprLsServerOperIdentPoolName_Type()
)
cfprLsServerOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperIdentPoolName.setDescription("Cisco Firepower ls:Server:operIdentPoolName managed object property")
_CfprLsServerOperKvmMgmtPolicyName_Type = SnmpAdminString
_CfprLsServerOperKvmMgmtPolicyName_Object = MibTableColumn
cfprLsServerOperKvmMgmtPolicyName = _CfprLsServerOperKvmMgmtPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 42),
    _CfprLsServerOperKvmMgmtPolicyName_Type()
)
cfprLsServerOperKvmMgmtPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperKvmMgmtPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperKvmMgmtPolicyName.setDescription("Cisco Firepower ls:Server:operKvmMgmtPolicyName managed object property")
_CfprLsServerOperLocalDiskPolicyName_Type = SnmpAdminString
_CfprLsServerOperLocalDiskPolicyName_Object = MibTableColumn
cfprLsServerOperLocalDiskPolicyName = _CfprLsServerOperLocalDiskPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 43),
    _CfprLsServerOperLocalDiskPolicyName_Type()
)
cfprLsServerOperLocalDiskPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperLocalDiskPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperLocalDiskPolicyName.setDescription("Cisco Firepower ls:Server:operLocalDiskPolicyName managed object property")
_CfprLsServerOperMaintPolicyName_Type = SnmpAdminString
_CfprLsServerOperMaintPolicyName_Object = MibTableColumn
cfprLsServerOperMaintPolicyName = _CfprLsServerOperMaintPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 44),
    _CfprLsServerOperMaintPolicyName_Type()
)
cfprLsServerOperMaintPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperMaintPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperMaintPolicyName.setDescription("Cisco Firepower ls:Server:operMaintPolicyName managed object property")
_CfprLsServerOperMgmtAccessPolicyName_Type = SnmpAdminString
_CfprLsServerOperMgmtAccessPolicyName_Object = MibTableColumn
cfprLsServerOperMgmtAccessPolicyName = _CfprLsServerOperMgmtAccessPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 45),
    _CfprLsServerOperMgmtAccessPolicyName_Type()
)
cfprLsServerOperMgmtAccessPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperMgmtAccessPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperMgmtAccessPolicyName.setDescription("Cisco Firepower ls:Server:operMgmtAccessPolicyName managed object property")
_CfprLsServerOperMgmtFwPolicyName_Type = SnmpAdminString
_CfprLsServerOperMgmtFwPolicyName_Object = MibTableColumn
cfprLsServerOperMgmtFwPolicyName = _CfprLsServerOperMgmtFwPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 46),
    _CfprLsServerOperMgmtFwPolicyName_Type()
)
cfprLsServerOperMgmtFwPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperMgmtFwPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperMgmtFwPolicyName.setDescription("Cisco Firepower ls:Server:operMgmtFwPolicyName managed object property")
_CfprLsServerOperPowerPolicyName_Type = SnmpAdminString
_CfprLsServerOperPowerPolicyName_Object = MibTableColumn
cfprLsServerOperPowerPolicyName = _CfprLsServerOperPowerPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 47),
    _CfprLsServerOperPowerPolicyName_Type()
)
cfprLsServerOperPowerPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperPowerPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperPowerPolicyName.setDescription("Cisco Firepower ls:Server:operPowerPolicyName managed object property")
_CfprLsServerOperScrubPolicyName_Type = SnmpAdminString
_CfprLsServerOperScrubPolicyName_Object = MibTableColumn
cfprLsServerOperScrubPolicyName = _CfprLsServerOperScrubPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 48),
    _CfprLsServerOperScrubPolicyName_Type()
)
cfprLsServerOperScrubPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperScrubPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperScrubPolicyName.setDescription("Cisco Firepower ls:Server:operScrubPolicyName managed object property")
_CfprLsServerOperSolPolicyName_Type = SnmpAdminString
_CfprLsServerOperSolPolicyName_Object = MibTableColumn
cfprLsServerOperSolPolicyName = _CfprLsServerOperSolPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 49),
    _CfprLsServerOperSolPolicyName_Type()
)
cfprLsServerOperSolPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperSolPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperSolPolicyName.setDescription("Cisco Firepower ls:Server:operSolPolicyName managed object property")
_CfprLsServerOperSrcTemplName_Type = SnmpAdminString
_CfprLsServerOperSrcTemplName_Object = MibTableColumn
cfprLsServerOperSrcTemplName = _CfprLsServerOperSrcTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 50),
    _CfprLsServerOperSrcTemplName_Type()
)
cfprLsServerOperSrcTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperSrcTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperSrcTemplName.setDescription("Cisco Firepower ls:Server:operSrcTemplName managed object property")
_CfprLsServerOperState_Type = CfprLsOperState
_CfprLsServerOperState_Object = MibTableColumn
cfprLsServerOperState = _CfprLsServerOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 51),
    _CfprLsServerOperState_Type()
)
cfprLsServerOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperState.setDescription("Cisco Firepower ls:Server:operState managed object property")
_CfprLsServerOperStatsPolicyName_Type = SnmpAdminString
_CfprLsServerOperStatsPolicyName_Object = MibTableColumn
cfprLsServerOperStatsPolicyName = _CfprLsServerOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 52),
    _CfprLsServerOperStatsPolicyName_Type()
)
cfprLsServerOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperStatsPolicyName.setDescription("Cisco Firepower ls:Server:operStatsPolicyName managed object property")
_CfprLsServerOperVconProfileName_Type = SnmpAdminString
_CfprLsServerOperVconProfileName_Object = MibTableColumn
cfprLsServerOperVconProfileName = _CfprLsServerOperVconProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 53),
    _CfprLsServerOperVconProfileName_Type()
)
cfprLsServerOperVconProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperVconProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperVconProfileName.setDescription("Cisco Firepower ls:Server:operVconProfileName managed object property")
_CfprLsServerOperVmediaPolicyName_Type = SnmpAdminString
_CfprLsServerOperVmediaPolicyName_Object = MibTableColumn
cfprLsServerOperVmediaPolicyName = _CfprLsServerOperVmediaPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 54),
    _CfprLsServerOperVmediaPolicyName_Type()
)
cfprLsServerOperVmediaPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOperVmediaPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOperVmediaPolicyName.setDescription("Cisco Firepower ls:Server:operVmediaPolicyName managed object property")
_CfprLsServerOwner_Type = CfprLsOwner
_CfprLsServerOwner_Object = MibTableColumn
cfprLsServerOwner = _CfprLsServerOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 55),
    _CfprLsServerOwner_Type()
)
cfprLsServerOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerOwner.setDescription("Cisco Firepower ls:Server:owner managed object property")
_CfprLsServerPnDn_Type = SnmpAdminString
_CfprLsServerPnDn_Object = MibTableColumn
cfprLsServerPnDn = _CfprLsServerPnDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 56),
    _CfprLsServerPnDn_Type()
)
cfprLsServerPnDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerPnDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerPnDn.setDescription("Cisco Firepower ls:Server:pnDn managed object property")
_CfprLsServerPolicyLevel_Type = Gauge32
_CfprLsServerPolicyLevel_Object = MibTableColumn
cfprLsServerPolicyLevel = _CfprLsServerPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 57),
    _CfprLsServerPolicyLevel_Type()
)
cfprLsServerPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerPolicyLevel.setDescription("Cisco Firepower ls:Server:policyLevel managed object property")
_CfprLsServerPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprLsServerPolicyOwner_Object = MibTableColumn
cfprLsServerPolicyOwner = _CfprLsServerPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 58),
    _CfprLsServerPolicyOwner_Type()
)
cfprLsServerPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerPolicyOwner.setDescription("Cisco Firepower ls:Server:policyOwner managed object property")
_CfprLsServerPowerPolicyName_Type = SnmpAdminString
_CfprLsServerPowerPolicyName_Object = MibTableColumn
cfprLsServerPowerPolicyName = _CfprLsServerPowerPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 59),
    _CfprLsServerPowerPolicyName_Type()
)
cfprLsServerPowerPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerPowerPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerPowerPolicyName.setDescription("Cisco Firepower ls:Server:powerPolicyName managed object property")
_CfprLsServerResolveRemote_Type = CfprLsResolveFromRemoteServer
_CfprLsServerResolveRemote_Object = MibTableColumn
cfprLsServerResolveRemote = _CfprLsServerResolveRemote_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 60),
    _CfprLsServerResolveRemote_Type()
)
cfprLsServerResolveRemote.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerResolveRemote.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerResolveRemote.setDescription("Cisco Firepower ls:Server:resolveRemote managed object property")
_CfprLsServerScrubPolicyName_Type = SnmpAdminString
_CfprLsServerScrubPolicyName_Object = MibTableColumn
cfprLsServerScrubPolicyName = _CfprLsServerScrubPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 61),
    _CfprLsServerScrubPolicyName_Type()
)
cfprLsServerScrubPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerScrubPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerScrubPolicyName.setDescription("Cisco Firepower ls:Server:scrubPolicyName managed object property")
_CfprLsServerSolPolicyName_Type = SnmpAdminString
_CfprLsServerSolPolicyName_Object = MibTableColumn
cfprLsServerSolPolicyName = _CfprLsServerSolPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 62),
    _CfprLsServerSolPolicyName_Type()
)
cfprLsServerSolPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerSolPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerSolPolicyName.setDescription("Cisco Firepower ls:Server:solPolicyName managed object property")
_CfprLsServerSrcTemplName_Type = SnmpAdminString
_CfprLsServerSrcTemplName_Object = MibTableColumn
cfprLsServerSrcTemplName = _CfprLsServerSrcTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 63),
    _CfprLsServerSrcTemplName_Type()
)
cfprLsServerSrcTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerSrcTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerSrcTemplName.setDescription("Cisco Firepower ls:Server:srcTemplName managed object property")
_CfprLsServerStatsPolicyName_Type = SnmpAdminString
_CfprLsServerStatsPolicyName_Object = MibTableColumn
cfprLsServerStatsPolicyName = _CfprLsServerStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 64),
    _CfprLsServerStatsPolicyName_Type()
)
cfprLsServerStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerStatsPolicyName.setDescription("Cisco Firepower ls:Server:statsPolicyName managed object property")
_CfprLsServerSvnicConfig_Type = TruthValue
_CfprLsServerSvnicConfig_Object = MibTableColumn
cfprLsServerSvnicConfig = _CfprLsServerSvnicConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 65),
    _CfprLsServerSvnicConfig_Type()
)
cfprLsServerSvnicConfig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerSvnicConfig.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerSvnicConfig.setDescription("Cisco Firepower ls:Server:svnicConfig managed object property")
_CfprLsServerType_Type = CfprLsType
_CfprLsServerType_Object = MibTableColumn
cfprLsServerType = _CfprLsServerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 66),
    _CfprLsServerType_Type()
)
cfprLsServerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerType.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerType.setDescription("Cisco Firepower ls:Server:type managed object property")
_CfprLsServerUsrLbl_Type = SnmpAdminString
_CfprLsServerUsrLbl_Object = MibTableColumn
cfprLsServerUsrLbl = _CfprLsServerUsrLbl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 67),
    _CfprLsServerUsrLbl_Type()
)
cfprLsServerUsrLbl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerUsrLbl.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerUsrLbl.setDescription("Cisco Firepower ls:Server:usrLbl managed object property")
_CfprLsServerUuid_Type = SnmpAdminString
_CfprLsServerUuid_Object = MibTableColumn
cfprLsServerUuid = _CfprLsServerUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 68),
    _CfprLsServerUuid_Type()
)
cfprLsServerUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerUuid.setDescription("Cisco Firepower ls:Server:uuid managed object property")
_CfprLsServerUuidSuffix_Type = Unsigned64
_CfprLsServerUuidSuffix_Object = MibTableColumn
cfprLsServerUuidSuffix = _CfprLsServerUuidSuffix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 69),
    _CfprLsServerUuidSuffix_Type()
)
cfprLsServerUuidSuffix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerUuidSuffix.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerUuidSuffix.setDescription("Cisco Firepower ls:Server:uuidSuffix managed object property")
_CfprLsServerVconProfileName_Type = SnmpAdminString
_CfprLsServerVconProfileName_Object = MibTableColumn
cfprLsServerVconProfileName = _CfprLsServerVconProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 70),
    _CfprLsServerVconProfileName_Type()
)
cfprLsServerVconProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerVconProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerVconProfileName.setDescription("Cisco Firepower ls:Server:vconProfileName managed object property")
_CfprLsServerVmediaPolicyName_Type = SnmpAdminString
_CfprLsServerVmediaPolicyName_Object = MibTableColumn
cfprLsServerVmediaPolicyName = _CfprLsServerVmediaPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 71),
    _CfprLsServerVmediaPolicyName_Type()
)
cfprLsServerVmediaPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerVmediaPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerVmediaPolicyName.setDescription("Cisco Firepower ls:Server:vmediaPolicyName managed object property")
_CfprLsServerDeployType_Type = CfprSmDeployType
_CfprLsServerDeployType_Object = MibTableColumn
cfprLsServerDeployType = _CfprLsServerDeployType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 9, 1, 72),
    _CfprLsServerDeployType_Type()
)
cfprLsServerDeployType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerDeployType.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerDeployType.setDescription("Cisco Firepower ls:Server:deployType managed object property")
_CfprLsServerAssocCtxTable_Object = MibTable
cfprLsServerAssocCtxTable = _CfprLsServerAssocCtxTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 10)
)
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxTable.setDescription("Cisco Firepower ls:ServerAssocCtx managed object table")
_CfprLsServerAssocCtxEntry_Object = MibTableRow
cfprLsServerAssocCtxEntry = _CfprLsServerAssocCtxEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 10, 1)
)
cfprLsServerAssocCtxEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsServerAssocCtxInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxEntry.setDescription("Entry for the cfprLsServerAssocCtxTable table.")
_CfprLsServerAssocCtxInstanceId_Type = CfprManagedObjectId
_CfprLsServerAssocCtxInstanceId_Object = MibTableColumn
cfprLsServerAssocCtxInstanceId = _CfprLsServerAssocCtxInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 10, 1, 1),
    _CfprLsServerAssocCtxInstanceId_Type()
)
cfprLsServerAssocCtxInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsServerAssocCtxDn_Type = CfprManagedObjectDn
_CfprLsServerAssocCtxDn_Object = MibTableColumn
cfprLsServerAssocCtxDn = _CfprLsServerAssocCtxDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 10, 1, 2),
    _CfprLsServerAssocCtxDn_Type()
)
cfprLsServerAssocCtxDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxDn.setDescription("Cisco Firepower ls:ServerAssocCtx:dn managed object property")
_CfprLsServerAssocCtxRn_Type = SnmpAdminString
_CfprLsServerAssocCtxRn_Object = MibTableColumn
cfprLsServerAssocCtxRn = _CfprLsServerAssocCtxRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 10, 1, 3),
    _CfprLsServerAssocCtxRn_Type()
)
cfprLsServerAssocCtxRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerAssocCtxRn.setDescription("Cisco Firepower ls:ServerAssocCtx:rn managed object property")
_CfprLsServerExtensionTable_Object = MibTable
cfprLsServerExtensionTable = _CfprLsServerExtensionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 11)
)
if mibBuilder.loadTexts:
    cfprLsServerExtensionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtensionTable.setDescription("Cisco Firepower ls:ServerExtension managed object table")
_CfprLsServerExtensionEntry_Object = MibTableRow
cfprLsServerExtensionEntry = _CfprLsServerExtensionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 11, 1)
)
cfprLsServerExtensionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsServerExtensionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsServerExtensionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtensionEntry.setDescription("Entry for the cfprLsServerExtensionTable table.")
_CfprLsServerExtensionInstanceId_Type = CfprManagedObjectId
_CfprLsServerExtensionInstanceId_Object = MibTableColumn
cfprLsServerExtensionInstanceId = _CfprLsServerExtensionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 11, 1, 1),
    _CfprLsServerExtensionInstanceId_Type()
)
cfprLsServerExtensionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsServerExtensionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtensionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsServerExtensionDn_Type = CfprManagedObjectDn
_CfprLsServerExtensionDn_Object = MibTableColumn
cfprLsServerExtensionDn = _CfprLsServerExtensionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 11, 1, 2),
    _CfprLsServerExtensionDn_Type()
)
cfprLsServerExtensionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerExtensionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtensionDn.setDescription("Cisco Firepower ls:ServerExtension:dn managed object property")
_CfprLsServerExtensionRn_Type = SnmpAdminString
_CfprLsServerExtensionRn_Object = MibTableColumn
cfprLsServerExtensionRn = _CfprLsServerExtensionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 11, 1, 3),
    _CfprLsServerExtensionRn_Type()
)
cfprLsServerExtensionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerExtensionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtensionRn.setDescription("Cisco Firepower ls:ServerExtension:rn managed object property")
_CfprLsServerExtensionGuid_Type = SnmpAdminString
_CfprLsServerExtensionGuid_Object = MibTableColumn
cfprLsServerExtensionGuid = _CfprLsServerExtensionGuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 11, 1, 4),
    _CfprLsServerExtensionGuid_Type()
)
cfprLsServerExtensionGuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerExtensionGuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtensionGuid.setDescription("Cisco Firepower ls:ServerExtension:guid managed object property")
_CfprLsServerExtensionVersion_Type = Gauge32
_CfprLsServerExtensionVersion_Object = MibTableColumn
cfprLsServerExtensionVersion = _CfprLsServerExtensionVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 11, 1, 5),
    _CfprLsServerExtensionVersion_Type()
)
cfprLsServerExtensionVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerExtensionVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerExtensionVersion.setDescription("Cisco Firepower ls:ServerExtension:version managed object property")
_CfprLsServerFsmTable_Object = MibTable
cfprLsServerFsmTable = _CfprLsServerFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12)
)
if mibBuilder.loadTexts:
    cfprLsServerFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTable.setDescription("Cisco Firepower ls:ServerFsm managed object table")
_CfprLsServerFsmEntry_Object = MibTableRow
cfprLsServerFsmEntry = _CfprLsServerFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1)
)
cfprLsServerFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsServerFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsServerFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmEntry.setDescription("Entry for the cfprLsServerFsmTable table.")
_CfprLsServerFsmInstanceId_Type = CfprManagedObjectId
_CfprLsServerFsmInstanceId_Object = MibTableColumn
cfprLsServerFsmInstanceId = _CfprLsServerFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 1),
    _CfprLsServerFsmInstanceId_Type()
)
cfprLsServerFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsServerFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsServerFsmDn_Type = CfprManagedObjectDn
_CfprLsServerFsmDn_Object = MibTableColumn
cfprLsServerFsmDn = _CfprLsServerFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 2),
    _CfprLsServerFsmDn_Type()
)
cfprLsServerFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmDn.setDescription("Cisco Firepower ls:ServerFsm:dn managed object property")
_CfprLsServerFsmRn_Type = SnmpAdminString
_CfprLsServerFsmRn_Object = MibTableColumn
cfprLsServerFsmRn = _CfprLsServerFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 3),
    _CfprLsServerFsmRn_Type()
)
cfprLsServerFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmRn.setDescription("Cisco Firepower ls:ServerFsm:rn managed object property")
_CfprLsServerFsmCompletionTime_Type = DateAndTime
_CfprLsServerFsmCompletionTime_Object = MibTableColumn
cfprLsServerFsmCompletionTime = _CfprLsServerFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 4),
    _CfprLsServerFsmCompletionTime_Type()
)
cfprLsServerFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmCompletionTime.setDescription("Cisco Firepower ls:ServerFsm:completionTime managed object property")
_CfprLsServerFsmCurrentFsm_Type = CfprLsServerFsmCurrentFsm
_CfprLsServerFsmCurrentFsm_Object = MibTableColumn
cfprLsServerFsmCurrentFsm = _CfprLsServerFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 5),
    _CfprLsServerFsmCurrentFsm_Type()
)
cfprLsServerFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmCurrentFsm.setDescription("Cisco Firepower ls:ServerFsm:currentFsm managed object property")
_CfprLsServerFsmDescrData_Type = SnmpAdminString
_CfprLsServerFsmDescrData_Object = MibTableColumn
cfprLsServerFsmDescrData = _CfprLsServerFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 6),
    _CfprLsServerFsmDescrData_Type()
)
cfprLsServerFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmDescrData.setDescription("Cisco Firepower ls:ServerFsm:descr managed object property")
_CfprLsServerFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprLsServerFsmFsmStatus_Object = MibTableColumn
cfprLsServerFsmFsmStatus = _CfprLsServerFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 7),
    _CfprLsServerFsmFsmStatus_Type()
)
cfprLsServerFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmFsmStatus.setDescription("Cisco Firepower ls:ServerFsm:fsmStatus managed object property")
_CfprLsServerFsmProgress_Type = Gauge32
_CfprLsServerFsmProgress_Object = MibTableColumn
cfprLsServerFsmProgress = _CfprLsServerFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 8),
    _CfprLsServerFsmProgress_Type()
)
cfprLsServerFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmProgress.setDescription("Cisco Firepower ls:ServerFsm:progress managed object property")
_CfprLsServerFsmRmtErrCode_Type = Gauge32
_CfprLsServerFsmRmtErrCode_Object = MibTableColumn
cfprLsServerFsmRmtErrCode = _CfprLsServerFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 9),
    _CfprLsServerFsmRmtErrCode_Type()
)
cfprLsServerFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtErrCode.setDescription("Cisco Firepower ls:ServerFsm:rmtErrCode managed object property")
_CfprLsServerFsmRmtErrDescr_Type = SnmpAdminString
_CfprLsServerFsmRmtErrDescr_Object = MibTableColumn
cfprLsServerFsmRmtErrDescr = _CfprLsServerFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 10),
    _CfprLsServerFsmRmtErrDescr_Type()
)
cfprLsServerFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtErrDescr.setDescription("Cisco Firepower ls:ServerFsm:rmtErrDescr managed object property")
_CfprLsServerFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprLsServerFsmRmtRslt_Object = MibTableColumn
cfprLsServerFsmRmtRslt = _CfprLsServerFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 12, 1, 11),
    _CfprLsServerFsmRmtRslt_Type()
)
cfprLsServerFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmRmtRslt.setDescription("Cisco Firepower ls:ServerFsm:rmtRslt managed object property")
_CfprLsServerFsmStageTable_Object = MibTable
cfprLsServerFsmStageTable = _CfprLsServerFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13)
)
if mibBuilder.loadTexts:
    cfprLsServerFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageTable.setDescription("Cisco Firepower ls:ServerFsmStage managed object table")
_CfprLsServerFsmStageEntry_Object = MibTableRow
cfprLsServerFsmStageEntry = _CfprLsServerFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1)
)
cfprLsServerFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsServerFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsServerFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageEntry.setDescription("Entry for the cfprLsServerFsmStageTable table.")
_CfprLsServerFsmStageInstanceId_Type = CfprManagedObjectId
_CfprLsServerFsmStageInstanceId_Object = MibTableColumn
cfprLsServerFsmStageInstanceId = _CfprLsServerFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 1),
    _CfprLsServerFsmStageInstanceId_Type()
)
cfprLsServerFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsServerFsmStageDn_Type = CfprManagedObjectDn
_CfprLsServerFsmStageDn_Object = MibTableColumn
cfprLsServerFsmStageDn = _CfprLsServerFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 2),
    _CfprLsServerFsmStageDn_Type()
)
cfprLsServerFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageDn.setDescription("Cisco Firepower ls:ServerFsmStage:dn managed object property")
_CfprLsServerFsmStageRn_Type = SnmpAdminString
_CfprLsServerFsmStageRn_Object = MibTableColumn
cfprLsServerFsmStageRn = _CfprLsServerFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 3),
    _CfprLsServerFsmStageRn_Type()
)
cfprLsServerFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageRn.setDescription("Cisco Firepower ls:ServerFsmStage:rn managed object property")
_CfprLsServerFsmStageDescrData_Type = SnmpAdminString
_CfprLsServerFsmStageDescrData_Object = MibTableColumn
cfprLsServerFsmStageDescrData = _CfprLsServerFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 4),
    _CfprLsServerFsmStageDescrData_Type()
)
cfprLsServerFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageDescrData.setDescription("Cisco Firepower ls:ServerFsmStage:descr managed object property")
_CfprLsServerFsmStageLastUpdateTime_Type = DateAndTime
_CfprLsServerFsmStageLastUpdateTime_Object = MibTableColumn
cfprLsServerFsmStageLastUpdateTime = _CfprLsServerFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 5),
    _CfprLsServerFsmStageLastUpdateTime_Type()
)
cfprLsServerFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageLastUpdateTime.setDescription("Cisco Firepower ls:ServerFsmStage:lastUpdateTime managed object property")
_CfprLsServerFsmStageName_Type = CfprLsServerFsmStageName
_CfprLsServerFsmStageName_Object = MibTableColumn
cfprLsServerFsmStageName = _CfprLsServerFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 6),
    _CfprLsServerFsmStageName_Type()
)
cfprLsServerFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageName.setDescription("Cisco Firepower ls:ServerFsmStage:name managed object property")
_CfprLsServerFsmStageOrder_Type = Gauge32
_CfprLsServerFsmStageOrder_Object = MibTableColumn
cfprLsServerFsmStageOrder = _CfprLsServerFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 7),
    _CfprLsServerFsmStageOrder_Type()
)
cfprLsServerFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageOrder.setDescription("Cisco Firepower ls:ServerFsmStage:order managed object property")
_CfprLsServerFsmStageRetry_Type = Gauge32
_CfprLsServerFsmStageRetry_Object = MibTableColumn
cfprLsServerFsmStageRetry = _CfprLsServerFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 8),
    _CfprLsServerFsmStageRetry_Type()
)
cfprLsServerFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageRetry.setDescription("Cisco Firepower ls:ServerFsmStage:retry managed object property")
_CfprLsServerFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprLsServerFsmStageStageStatus_Object = MibTableColumn
cfprLsServerFsmStageStageStatus = _CfprLsServerFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 13, 1, 9),
    _CfprLsServerFsmStageStageStatus_Type()
)
cfprLsServerFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmStageStageStatus.setDescription("Cisco Firepower ls:ServerFsmStage:stageStatus managed object property")
_CfprLsServerFsmTaskTable_Object = MibTable
cfprLsServerFsmTaskTable = _CfprLsServerFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14)
)
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskTable.setDescription("Cisco Firepower ls:ServerFsmTask managed object table")
_CfprLsServerFsmTaskEntry_Object = MibTableRow
cfprLsServerFsmTaskEntry = _CfprLsServerFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1)
)
cfprLsServerFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsServerFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskEntry.setDescription("Entry for the cfprLsServerFsmTaskTable table.")
_CfprLsServerFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprLsServerFsmTaskInstanceId_Object = MibTableColumn
cfprLsServerFsmTaskInstanceId = _CfprLsServerFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1, 1),
    _CfprLsServerFsmTaskInstanceId_Type()
)
cfprLsServerFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsServerFsmTaskDn_Type = CfprManagedObjectDn
_CfprLsServerFsmTaskDn_Object = MibTableColumn
cfprLsServerFsmTaskDn = _CfprLsServerFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1, 2),
    _CfprLsServerFsmTaskDn_Type()
)
cfprLsServerFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskDn.setDescription("Cisco Firepower ls:ServerFsmTask:dn managed object property")
_CfprLsServerFsmTaskRn_Type = SnmpAdminString
_CfprLsServerFsmTaskRn_Object = MibTableColumn
cfprLsServerFsmTaskRn = _CfprLsServerFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1, 3),
    _CfprLsServerFsmTaskRn_Type()
)
cfprLsServerFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskRn.setDescription("Cisco Firepower ls:ServerFsmTask:rn managed object property")
_CfprLsServerFsmTaskCompletion_Type = CfprFsmCompletion
_CfprLsServerFsmTaskCompletion_Object = MibTableColumn
cfprLsServerFsmTaskCompletion = _CfprLsServerFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1, 4),
    _CfprLsServerFsmTaskCompletion_Type()
)
cfprLsServerFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskCompletion.setDescription("Cisco Firepower ls:ServerFsmTask:completion managed object property")
_CfprLsServerFsmTaskFlags_Type = CfprLsServerFsmTaskFlags
_CfprLsServerFsmTaskFlags_Object = MibTableColumn
cfprLsServerFsmTaskFlags = _CfprLsServerFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1, 5),
    _CfprLsServerFsmTaskFlags_Type()
)
cfprLsServerFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskFlags.setDescription("Cisco Firepower ls:ServerFsmTask:flags managed object property")
_CfprLsServerFsmTaskItem_Type = CfprLsServerFsmTaskItem
_CfprLsServerFsmTaskItem_Object = MibTableColumn
cfprLsServerFsmTaskItem = _CfprLsServerFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1, 6),
    _CfprLsServerFsmTaskItem_Type()
)
cfprLsServerFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskItem.setDescription("Cisco Firepower ls:ServerFsmTask:item managed object property")
_CfprLsServerFsmTaskSeqId_Type = Gauge32
_CfprLsServerFsmTaskSeqId_Object = MibTableColumn
cfprLsServerFsmTaskSeqId = _CfprLsServerFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 14, 1, 7),
    _CfprLsServerFsmTaskSeqId_Type()
)
cfprLsServerFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsServerFsmTaskSeqId.setDescription("Cisco Firepower ls:ServerFsmTask:seqId managed object property")
_CfprLsTierTable_Object = MibTable
cfprLsTierTable = _CfprLsTierTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15)
)
if mibBuilder.loadTexts:
    cfprLsTierTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierTable.setDescription("Cisco Firepower ls:Tier managed object table")
_CfprLsTierEntry_Object = MibTableRow
cfprLsTierEntry = _CfprLsTierEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1)
)
cfprLsTierEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsTierInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsTierEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierEntry.setDescription("Entry for the cfprLsTierTable table.")
_CfprLsTierInstanceId_Type = CfprManagedObjectId
_CfprLsTierInstanceId_Object = MibTableColumn
cfprLsTierInstanceId = _CfprLsTierInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 1),
    _CfprLsTierInstanceId_Type()
)
cfprLsTierInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsTierInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsTierDn_Type = CfprManagedObjectDn
_CfprLsTierDn_Object = MibTableColumn
cfprLsTierDn = _CfprLsTierDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 2),
    _CfprLsTierDn_Type()
)
cfprLsTierDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierDn.setDescription("Cisco Firepower ls:Tier:dn managed object property")
_CfprLsTierRn_Type = SnmpAdminString
_CfprLsTierRn_Object = MibTableColumn
cfprLsTierRn = _CfprLsTierRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 3),
    _CfprLsTierRn_Type()
)
cfprLsTierRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierRn.setDescription("Cisco Firepower ls:Tier:rn managed object property")
_CfprLsTierApply_Type = CfprLsApply
_CfprLsTierApply_Object = MibTableColumn
cfprLsTierApply = _CfprLsTierApply_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 4),
    _CfprLsTierApply_Type()
)
cfprLsTierApply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierApply.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierApply.setDescription("Cisco Firepower ls:Tier:apply managed object property")
_CfprLsTierDescr_Type = SnmpAdminString
_CfprLsTierDescr_Object = MibTableColumn
cfprLsTierDescr = _CfprLsTierDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 5),
    _CfprLsTierDescr_Type()
)
cfprLsTierDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierDescr.setDescription("Cisco Firepower ls:Tier:descr managed object property")
_CfprLsTierIntId_Type = SnmpAdminString
_CfprLsTierIntId_Object = MibTableColumn
cfprLsTierIntId = _CfprLsTierIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 6),
    _CfprLsTierIntId_Type()
)
cfprLsTierIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierIntId.setDescription("Cisco Firepower ls:Tier:intId managed object property")
_CfprLsTierName_Type = SnmpAdminString
_CfprLsTierName_Object = MibTableColumn
cfprLsTierName = _CfprLsTierName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 7),
    _CfprLsTierName_Type()
)
cfprLsTierName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierName.setDescription("Cisco Firepower ls:Tier:name managed object property")
_CfprLsTierPolicyLevel_Type = Gauge32
_CfprLsTierPolicyLevel_Object = MibTableColumn
cfprLsTierPolicyLevel = _CfprLsTierPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 8),
    _CfprLsTierPolicyLevel_Type()
)
cfprLsTierPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierPolicyLevel.setDescription("Cisco Firepower ls:Tier:policyLevel managed object property")
_CfprLsTierPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprLsTierPolicyOwner_Object = MibTableColumn
cfprLsTierPolicyOwner = _CfprLsTierPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 9),
    _CfprLsTierPolicyOwner_Type()
)
cfprLsTierPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierPolicyOwner.setDescription("Cisco Firepower ls:Tier:policyOwner managed object property")
_CfprLsTierSrcTemplName_Type = SnmpAdminString
_CfprLsTierSrcTemplName_Object = MibTableColumn
cfprLsTierSrcTemplName = _CfprLsTierSrcTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 15, 1, 10),
    _CfprLsTierSrcTemplName_Type()
)
cfprLsTierSrcTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsTierSrcTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsTierSrcTemplName.setDescription("Cisco Firepower ls:Tier:srcTemplName managed object property")
_CfprLsUuidHistoryTable_Object = MibTable
cfprLsUuidHistoryTable = _CfprLsUuidHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 16)
)
if mibBuilder.loadTexts:
    cfprLsUuidHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryTable.setDescription("Cisco Firepower ls:UuidHistory managed object table")
_CfprLsUuidHistoryEntry_Object = MibTableRow
cfprLsUuidHistoryEntry = _CfprLsUuidHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 16, 1)
)
cfprLsUuidHistoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsUuidHistoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsUuidHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryEntry.setDescription("Entry for the cfprLsUuidHistoryTable table.")
_CfprLsUuidHistoryInstanceId_Type = CfprManagedObjectId
_CfprLsUuidHistoryInstanceId_Object = MibTableColumn
cfprLsUuidHistoryInstanceId = _CfprLsUuidHistoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 16, 1, 1),
    _CfprLsUuidHistoryInstanceId_Type()
)
cfprLsUuidHistoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsUuidHistoryDn_Type = CfprManagedObjectDn
_CfprLsUuidHistoryDn_Object = MibTableColumn
cfprLsUuidHistoryDn = _CfprLsUuidHistoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 16, 1, 2),
    _CfprLsUuidHistoryDn_Type()
)
cfprLsUuidHistoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryDn.setDescription("Cisco Firepower ls:UuidHistory:dn managed object property")
_CfprLsUuidHistoryRn_Type = SnmpAdminString
_CfprLsUuidHistoryRn_Object = MibTableColumn
cfprLsUuidHistoryRn = _CfprLsUuidHistoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 16, 1, 3),
    _CfprLsUuidHistoryRn_Type()
)
cfprLsUuidHistoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryRn.setDescription("Cisco Firepower ls:UuidHistory:rn managed object property")
_CfprLsUuidHistoryOlduuid_Type = SnmpAdminString
_CfprLsUuidHistoryOlduuid_Object = MibTableColumn
cfprLsUuidHistoryOlduuid = _CfprLsUuidHistoryOlduuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 16, 1, 4),
    _CfprLsUuidHistoryOlduuid_Type()
)
cfprLsUuidHistoryOlduuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryOlduuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsUuidHistoryOlduuid.setDescription("Cisco Firepower ls:UuidHistory:olduuid managed object property")
_CfprLsVConAssignTable_Object = MibTable
cfprLsVConAssignTable = _CfprLsVConAssignTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17)
)
if mibBuilder.loadTexts:
    cfprLsVConAssignTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignTable.setDescription("Cisco Firepower ls:VConAssign managed object table")
_CfprLsVConAssignEntry_Object = MibTableRow
cfprLsVConAssignEntry = _CfprLsVConAssignEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1)
)
cfprLsVConAssignEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsVConAssignInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsVConAssignEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignEntry.setDescription("Entry for the cfprLsVConAssignTable table.")
_CfprLsVConAssignInstanceId_Type = CfprManagedObjectId
_CfprLsVConAssignInstanceId_Object = MibTableColumn
cfprLsVConAssignInstanceId = _CfprLsVConAssignInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1, 1),
    _CfprLsVConAssignInstanceId_Type()
)
cfprLsVConAssignInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsVConAssignInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsVConAssignDn_Type = CfprManagedObjectDn
_CfprLsVConAssignDn_Object = MibTableColumn
cfprLsVConAssignDn = _CfprLsVConAssignDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1, 2),
    _CfprLsVConAssignDn_Type()
)
cfprLsVConAssignDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVConAssignDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignDn.setDescription("Cisco Firepower ls:VConAssign:dn managed object property")
_CfprLsVConAssignRn_Type = SnmpAdminString
_CfprLsVConAssignRn_Object = MibTableColumn
cfprLsVConAssignRn = _CfprLsVConAssignRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1, 3),
    _CfprLsVConAssignRn_Type()
)
cfprLsVConAssignRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVConAssignRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignRn.setDescription("Cisco Firepower ls:VConAssign:rn managed object property")
_CfprLsVConAssignAdminVcon_Type = SnmpAdminString
_CfprLsVConAssignAdminVcon_Object = MibTableColumn
cfprLsVConAssignAdminVcon = _CfprLsVConAssignAdminVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1, 4),
    _CfprLsVConAssignAdminVcon_Type()
)
cfprLsVConAssignAdminVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVConAssignAdminVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignAdminVcon.setDescription("Cisco Firepower ls:VConAssign:adminVcon managed object property")
_CfprLsVConAssignOrder_Type = Gauge32
_CfprLsVConAssignOrder_Object = MibTableColumn
cfprLsVConAssignOrder = _CfprLsVConAssignOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1, 5),
    _CfprLsVConAssignOrder_Type()
)
cfprLsVConAssignOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVConAssignOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignOrder.setDescription("Cisco Firepower ls:VConAssign:order managed object property")
_CfprLsVConAssignTransport_Type = CfprFabricVConTransportPref
_CfprLsVConAssignTransport_Object = MibTableColumn
cfprLsVConAssignTransport = _CfprLsVConAssignTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1, 6),
    _CfprLsVConAssignTransport_Type()
)
cfprLsVConAssignTransport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVConAssignTransport.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignTransport.setDescription("Cisco Firepower ls:VConAssign:transport managed object property")
_CfprLsVConAssignVnicName_Type = SnmpAdminString
_CfprLsVConAssignVnicName_Object = MibTableColumn
cfprLsVConAssignVnicName = _CfprLsVConAssignVnicName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 17, 1, 7),
    _CfprLsVConAssignVnicName_Type()
)
cfprLsVConAssignVnicName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVConAssignVnicName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVConAssignVnicName.setDescription("Cisco Firepower ls:VConAssign:vnicName managed object property")
_CfprLsVersionBehTable_Object = MibTable
cfprLsVersionBehTable = _CfprLsVersionBehTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18)
)
if mibBuilder.loadTexts:
    cfprLsVersionBehTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehTable.setDescription("Cisco Firepower ls:VersionBeh managed object table")
_CfprLsVersionBehEntry_Object = MibTableRow
cfprLsVersionBehEntry = _CfprLsVersionBehEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1)
)
cfprLsVersionBehEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsVersionBehInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsVersionBehEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehEntry.setDescription("Entry for the cfprLsVersionBehTable table.")
_CfprLsVersionBehInstanceId_Type = CfprManagedObjectId
_CfprLsVersionBehInstanceId_Object = MibTableColumn
cfprLsVersionBehInstanceId = _CfprLsVersionBehInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1, 1),
    _CfprLsVersionBehInstanceId_Type()
)
cfprLsVersionBehInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsVersionBehInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsVersionBehDn_Type = CfprManagedObjectDn
_CfprLsVersionBehDn_Object = MibTableColumn
cfprLsVersionBehDn = _CfprLsVersionBehDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1, 2),
    _CfprLsVersionBehDn_Type()
)
cfprLsVersionBehDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVersionBehDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehDn.setDescription("Cisco Firepower ls:VersionBeh:dn managed object property")
_CfprLsVersionBehRn_Type = SnmpAdminString
_CfprLsVersionBehRn_Object = MibTableColumn
cfprLsVersionBehRn = _CfprLsVersionBehRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1, 3),
    _CfprLsVersionBehRn_Type()
)
cfprLsVersionBehRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVersionBehRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehRn.setDescription("Cisco Firepower ls:VersionBeh:rn managed object property")
_CfprLsVersionBehPciEnum_Type = CfprVnicOrderScheme
_CfprLsVersionBehPciEnum_Object = MibTableColumn
cfprLsVersionBehPciEnum = _CfprLsVersionBehPciEnum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1, 4),
    _CfprLsVersionBehPciEnum_Type()
)
cfprLsVersionBehPciEnum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVersionBehPciEnum.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehPciEnum.setDescription("Cisco Firepower ls:VersionBeh:pciEnum managed object property")
_CfprLsVersionBehVconMap_Type = CfprFabricVConMappingScheme
_CfprLsVersionBehVconMap_Object = MibTableColumn
cfprLsVersionBehVconMap = _CfprLsVersionBehVconMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1, 5),
    _CfprLsVersionBehVconMap_Type()
)
cfprLsVersionBehVconMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVersionBehVconMap.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehVconMap.setDescription("Cisco Firepower ls:VersionBeh:vconMap managed object property")
_CfprLsVersionBehVnicMap_Type = CfprVnicMezzMappingScheme
_CfprLsVersionBehVnicMap_Object = MibTableColumn
cfprLsVersionBehVnicMap = _CfprLsVersionBehVnicMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1, 6),
    _CfprLsVersionBehVnicMap_Type()
)
cfprLsVersionBehVnicMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVersionBehVnicMap.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehVnicMap.setDescription("Cisco Firepower ls:VersionBeh:vnicMap managed object property")
_CfprLsVersionBehVnicOrder_Type = CfprVnicPlacement
_CfprLsVersionBehVnicOrder_Object = MibTableColumn
cfprLsVersionBehVnicOrder = _CfprLsVersionBehVnicOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 18, 1, 7),
    _CfprLsVersionBehVnicOrder_Type()
)
cfprLsVersionBehVnicOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsVersionBehVnicOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsVersionBehVnicOrder.setDescription("Cisco Firepower ls:VersionBeh:vnicOrder managed object property")
_CfprLsZoneInitiatorMemberTable_Object = MibTable
cfprLsZoneInitiatorMemberTable = _CfprLsZoneInitiatorMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19)
)
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberTable.setDescription("Cisco Firepower ls:ZoneInitiatorMember managed object table")
_CfprLsZoneInitiatorMemberEntry_Object = MibTableRow
cfprLsZoneInitiatorMemberEntry = _CfprLsZoneInitiatorMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1)
)
cfprLsZoneInitiatorMemberEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsZoneInitiatorMemberInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberEntry.setDescription("Entry for the cfprLsZoneInitiatorMemberTable table.")
_CfprLsZoneInitiatorMemberInstanceId_Type = CfprManagedObjectId
_CfprLsZoneInitiatorMemberInstanceId_Object = MibTableColumn
cfprLsZoneInitiatorMemberInstanceId = _CfprLsZoneInitiatorMemberInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1, 1),
    _CfprLsZoneInitiatorMemberInstanceId_Type()
)
cfprLsZoneInitiatorMemberInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsZoneInitiatorMemberDn_Type = CfprManagedObjectDn
_CfprLsZoneInitiatorMemberDn_Object = MibTableColumn
cfprLsZoneInitiatorMemberDn = _CfprLsZoneInitiatorMemberDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1, 2),
    _CfprLsZoneInitiatorMemberDn_Type()
)
cfprLsZoneInitiatorMemberDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberDn.setDescription("Cisco Firepower ls:ZoneInitiatorMember:dn managed object property")
_CfprLsZoneInitiatorMemberRn_Type = SnmpAdminString
_CfprLsZoneInitiatorMemberRn_Object = MibTableColumn
cfprLsZoneInitiatorMemberRn = _CfprLsZoneInitiatorMemberRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1, 3),
    _CfprLsZoneInitiatorMemberRn_Type()
)
cfprLsZoneInitiatorMemberRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberRn.setDescription("Cisco Firepower ls:ZoneInitiatorMember:rn managed object property")
_CfprLsZoneInitiatorMemberEpDn_Type = SnmpAdminString
_CfprLsZoneInitiatorMemberEpDn_Object = MibTableColumn
cfprLsZoneInitiatorMemberEpDn = _CfprLsZoneInitiatorMemberEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1, 4),
    _CfprLsZoneInitiatorMemberEpDn_Type()
)
cfprLsZoneInitiatorMemberEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberEpDn.setDescription("Cisco Firepower ls:ZoneInitiatorMember:epDn managed object property")
_CfprLsZoneInitiatorMemberName_Type = SnmpAdminString
_CfprLsZoneInitiatorMemberName_Object = MibTableColumn
cfprLsZoneInitiatorMemberName = _CfprLsZoneInitiatorMemberName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1, 5),
    _CfprLsZoneInitiatorMemberName_Type()
)
cfprLsZoneInitiatorMemberName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberName.setDescription("Cisco Firepower ls:ZoneInitiatorMember:name managed object property")
_CfprLsZoneInitiatorMemberUsrLbl_Type = SnmpAdminString
_CfprLsZoneInitiatorMemberUsrLbl_Object = MibTableColumn
cfprLsZoneInitiatorMemberUsrLbl = _CfprLsZoneInitiatorMemberUsrLbl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1, 6),
    _CfprLsZoneInitiatorMemberUsrLbl_Type()
)
cfprLsZoneInitiatorMemberUsrLbl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberUsrLbl.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberUsrLbl.setDescription("Cisco Firepower ls:ZoneInitiatorMember:usrLbl managed object property")
_CfprLsZoneInitiatorMemberWwpn_Type = Unsigned64
_CfprLsZoneInitiatorMemberWwpn_Object = MibTableColumn
cfprLsZoneInitiatorMemberWwpn = _CfprLsZoneInitiatorMemberWwpn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 19, 1, 7),
    _CfprLsZoneInitiatorMemberWwpn_Type()
)
cfprLsZoneInitiatorMemberWwpn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberWwpn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneInitiatorMemberWwpn.setDescription("Cisco Firepower ls:ZoneInitiatorMember:wwpn managed object property")
_CfprLsZoneTargetMemberTable_Object = MibTable
cfprLsZoneTargetMemberTable = _CfprLsZoneTargetMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20)
)
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberTable.setDescription("Cisco Firepower ls:ZoneTargetMember managed object table")
_CfprLsZoneTargetMemberEntry_Object = MibTableRow
cfprLsZoneTargetMemberEntry = _CfprLsZoneTargetMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1)
)
cfprLsZoneTargetMemberEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-LS-MIB", "cfprLsZoneTargetMemberInstanceId"),
)
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberEntry.setDescription("Entry for the cfprLsZoneTargetMemberTable table.")
_CfprLsZoneTargetMemberInstanceId_Type = CfprManagedObjectId
_CfprLsZoneTargetMemberInstanceId_Object = MibTableColumn
cfprLsZoneTargetMemberInstanceId = _CfprLsZoneTargetMemberInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1, 1),
    _CfprLsZoneTargetMemberInstanceId_Type()
)
cfprLsZoneTargetMemberInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberInstanceId.setDescription("Instance identifier of the managed object.")
_CfprLsZoneTargetMemberDn_Type = CfprManagedObjectDn
_CfprLsZoneTargetMemberDn_Object = MibTableColumn
cfprLsZoneTargetMemberDn = _CfprLsZoneTargetMemberDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1, 2),
    _CfprLsZoneTargetMemberDn_Type()
)
cfprLsZoneTargetMemberDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberDn.setDescription("Cisco Firepower ls:ZoneTargetMember:dn managed object property")
_CfprLsZoneTargetMemberRn_Type = SnmpAdminString
_CfprLsZoneTargetMemberRn_Object = MibTableColumn
cfprLsZoneTargetMemberRn = _CfprLsZoneTargetMemberRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1, 3),
    _CfprLsZoneTargetMemberRn_Type()
)
cfprLsZoneTargetMemberRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberRn.setDescription("Cisco Firepower ls:ZoneTargetMember:rn managed object property")
_CfprLsZoneTargetMemberEpDn_Type = SnmpAdminString
_CfprLsZoneTargetMemberEpDn_Object = MibTableColumn
cfprLsZoneTargetMemberEpDn = _CfprLsZoneTargetMemberEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1, 4),
    _CfprLsZoneTargetMemberEpDn_Type()
)
cfprLsZoneTargetMemberEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberEpDn.setDescription("Cisco Firepower ls:ZoneTargetMember:epDn managed object property")
_CfprLsZoneTargetMemberName_Type = SnmpAdminString
_CfprLsZoneTargetMemberName_Object = MibTableColumn
cfprLsZoneTargetMemberName = _CfprLsZoneTargetMemberName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1, 5),
    _CfprLsZoneTargetMemberName_Type()
)
cfprLsZoneTargetMemberName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberName.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberName.setDescription("Cisco Firepower ls:ZoneTargetMember:name managed object property")
_CfprLsZoneTargetMemberUsrLbl_Type = SnmpAdminString
_CfprLsZoneTargetMemberUsrLbl_Object = MibTableColumn
cfprLsZoneTargetMemberUsrLbl = _CfprLsZoneTargetMemberUsrLbl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1, 6),
    _CfprLsZoneTargetMemberUsrLbl_Type()
)
cfprLsZoneTargetMemberUsrLbl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberUsrLbl.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberUsrLbl.setDescription("Cisco Firepower ls:ZoneTargetMember:usrLbl managed object property")
_CfprLsZoneTargetMemberWwpn_Type = Unsigned64
_CfprLsZoneTargetMemberWwpn_Object = MibTableColumn
cfprLsZoneTargetMemberWwpn = _CfprLsZoneTargetMemberWwpn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 46, 20, 1, 7),
    _CfprLsZoneTargetMemberWwpn_Type()
)
cfprLsZoneTargetMemberWwpn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberWwpn.setStatus("current")
if mibBuilder.loadTexts:
    cfprLsZoneTargetMemberWwpn.setDescription("Cisco Firepower ls:ZoneTargetMember:wwpn managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-LS-MIB",
    **{"cfprLsObjects": cfprLsObjects,
       "cfprLsAgentPolicyTable": cfprLsAgentPolicyTable,
       "cfprLsAgentPolicyEntry": cfprLsAgentPolicyEntry,
       "cfprLsAgentPolicyInstanceId": cfprLsAgentPolicyInstanceId,
       "cfprLsAgentPolicyDn": cfprLsAgentPolicyDn,
       "cfprLsAgentPolicyRn": cfprLsAgentPolicyRn,
       "cfprLsAgentPolicyCapability": cfprLsAgentPolicyCapability,
       "cfprLsAgentPolicyDescr": cfprLsAgentPolicyDescr,
       "cfprLsAgentPolicyIntId": cfprLsAgentPolicyIntId,
       "cfprLsAgentPolicyMode": cfprLsAgentPolicyMode,
       "cfprLsAgentPolicyName": cfprLsAgentPolicyName,
       "cfprLsAgentPolicyPolicyLevel": cfprLsAgentPolicyPolicyLevel,
       "cfprLsAgentPolicyPolicyOwner": cfprLsAgentPolicyPolicyOwner,
       "cfprLsBindingTable": cfprLsBindingTable,
       "cfprLsBindingEntry": cfprLsBindingEntry,
       "cfprLsBindingInstanceId": cfprLsBindingInstanceId,
       "cfprLsBindingDn": cfprLsBindingDn,
       "cfprLsBindingRn": cfprLsBindingRn,
       "cfprLsBindingAssignedToDn": cfprLsBindingAssignedToDn,
       "cfprLsBindingComputeEpDn": cfprLsBindingComputeEpDn,
       "cfprLsBindingIssues": cfprLsBindingIssues,
       "cfprLsBindingName": cfprLsBindingName,
       "cfprLsBindingOperState": cfprLsBindingOperState,
       "cfprLsBindingPnDn": cfprLsBindingPnDn,
       "cfprLsBindingRestrictMigration": cfprLsBindingRestrictMigration,
       "cfprLsFcLocaleTable": cfprLsFcLocaleTable,
       "cfprLsFcLocaleEntry": cfprLsFcLocaleEntry,
       "cfprLsFcLocaleInstanceId": cfprLsFcLocaleInstanceId,
       "cfprLsFcLocaleDn": cfprLsFcLocaleDn,
       "cfprLsFcLocaleRn": cfprLsFcLocaleRn,
       "cfprLsFcLocaleSwitchId": cfprLsFcLocaleSwitchId,
       "cfprLsFcZoneTable": cfprLsFcZoneTable,
       "cfprLsFcZoneEntry": cfprLsFcZoneEntry,
       "cfprLsFcZoneInstanceId": cfprLsFcZoneInstanceId,
       "cfprLsFcZoneDn": cfprLsFcZoneDn,
       "cfprLsFcZoneRn": cfprLsFcZoneRn,
       "cfprLsFcZoneAdminState": cfprLsFcZoneAdminState,
       "cfprLsFcZoneId": cfprLsFcZoneId,
       "cfprLsFcZoneIdentity": cfprLsFcZoneIdentity,
       "cfprLsFcZoneIniName": cfprLsFcZoneIniName,
       "cfprLsFcZoneName": cfprLsFcZoneName,
       "cfprLsFcZoneOperState": cfprLsFcZoneOperState,
       "cfprLsFcZonePeerDn": cfprLsFcZonePeerDn,
       "cfprLsFcZoneSwitchId": cfprLsFcZoneSwitchId,
       "cfprLsFcZoneUsrLbl": cfprLsFcZoneUsrLbl,
       "cfprLsFcZoneVnetId": cfprLsFcZoneVnetId,
       "cfprLsFcZoneZoningType": cfprLsFcZoneZoningType,
       "cfprLsFcZoneGroupTable": cfprLsFcZoneGroupTable,
       "cfprLsFcZoneGroupEntry": cfprLsFcZoneGroupEntry,
       "cfprLsFcZoneGroupInstanceId": cfprLsFcZoneGroupInstanceId,
       "cfprLsFcZoneGroupDn": cfprLsFcZoneGroupDn,
       "cfprLsFcZoneGroupRn": cfprLsFcZoneGroupRn,
       "cfprLsFcZoneGroupId": cfprLsFcZoneGroupId,
       "cfprLsFcZoneGroupName": cfprLsFcZoneGroupName,
       "cfprLsFcZoneGroupSwitchId": cfprLsFcZoneGroupSwitchId,
       "cfprLsIssuesTable": cfprLsIssuesTable,
       "cfprLsIssuesEntry": cfprLsIssuesEntry,
       "cfprLsIssuesInstanceId": cfprLsIssuesInstanceId,
       "cfprLsIssuesDn": cfprLsIssuesDn,
       "cfprLsIssuesRn": cfprLsIssuesRn,
       "cfprLsIssuesConfigWarnings": cfprLsIssuesConfigWarnings,
       "cfprLsIssuesIscsiConfigIssues": cfprLsIssuesIscsiConfigIssues,
       "cfprLsIssuesNetworkConfigIssues": cfprLsIssuesNetworkConfigIssues,
       "cfprLsIssuesServerConfigIssues": cfprLsIssuesServerConfigIssues,
       "cfprLsIssuesStorageConfigIssues": cfprLsIssuesStorageConfigIssues,
       "cfprLsIssuesVnicConfigIssues": cfprLsIssuesVnicConfigIssues,
       "cfprLsPowerTable": cfprLsPowerTable,
       "cfprLsPowerEntry": cfprLsPowerEntry,
       "cfprLsPowerInstanceId": cfprLsPowerInstanceId,
       "cfprLsPowerDn": cfprLsPowerDn,
       "cfprLsPowerRn": cfprLsPowerRn,
       "cfprLsPowerState": cfprLsPowerState,
       "cfprLsPowerAllocPolicyName": cfprLsPowerAllocPolicyName,
       "cfprLsRequirementTable": cfprLsRequirementTable,
       "cfprLsRequirementEntry": cfprLsRequirementEntry,
       "cfprLsRequirementInstanceId": cfprLsRequirementInstanceId,
       "cfprLsRequirementDn": cfprLsRequirementDn,
       "cfprLsRequirementRn": cfprLsRequirementRn,
       "cfprLsRequirementAssignedToDn": cfprLsRequirementAssignedToDn,
       "cfprLsRequirementComputeEpDn": cfprLsRequirementComputeEpDn,
       "cfprLsRequirementIssues": cfprLsRequirementIssues,
       "cfprLsRequirementName": cfprLsRequirementName,
       "cfprLsRequirementOperName": cfprLsRequirementOperName,
       "cfprLsRequirementOperState": cfprLsRequirementOperState,
       "cfprLsRequirementPnDn": cfprLsRequirementPnDn,
       "cfprLsRequirementPnPoolDn": cfprLsRequirementPnPoolDn,
       "cfprLsRequirementQualifier": cfprLsRequirementQualifier,
       "cfprLsRequirementRestrictMigration": cfprLsRequirementRestrictMigration,
       "cfprLsServerTable": cfprLsServerTable,
       "cfprLsServerEntry": cfprLsServerEntry,
       "cfprLsServerInstanceId": cfprLsServerInstanceId,
       "cfprLsServerDn": cfprLsServerDn,
       "cfprLsServerRn": cfprLsServerRn,
       "cfprLsServerAgentPolicyName": cfprLsServerAgentPolicyName,
       "cfprLsServerAssignState": cfprLsServerAssignState,
       "cfprLsServerAssocState": cfprLsServerAssocState,
       "cfprLsServerBiosProfileName": cfprLsServerBiosProfileName,
       "cfprLsServerBootPolicyName": cfprLsServerBootPolicyName,
       "cfprLsServerConfigQualifier": cfprLsServerConfigQualifier,
       "cfprLsServerConfigState": cfprLsServerConfigState,
       "cfprLsServerDescr": cfprLsServerDescr,
       "cfprLsServerDynamicConPolicyName": cfprLsServerDynamicConPolicyName,
       "cfprLsServerExtIPPoolName": cfprLsServerExtIPPoolName,
       "cfprLsServerExtIPState": cfprLsServerExtIPState,
       "cfprLsServerFltAggr": cfprLsServerFltAggr,
       "cfprLsServerFsmDescr": cfprLsServerFsmDescr,
       "cfprLsServerFsmFlags": cfprLsServerFsmFlags,
       "cfprLsServerFsmPrev": cfprLsServerFsmPrev,
       "cfprLsServerFsmProgr": cfprLsServerFsmProgr,
       "cfprLsServerFsmRmtInvErrCode": cfprLsServerFsmRmtInvErrCode,
       "cfprLsServerFsmRmtInvErrDescr": cfprLsServerFsmRmtInvErrDescr,
       "cfprLsServerFsmRmtInvRslt": cfprLsServerFsmRmtInvRslt,
       "cfprLsServerFsmStageDescr": cfprLsServerFsmStageDescr,
       "cfprLsServerFsmStamp": cfprLsServerFsmStamp,
       "cfprLsServerFsmStatus": cfprLsServerFsmStatus,
       "cfprLsServerFsmTry": cfprLsServerFsmTry,
       "cfprLsServerHostFwPolicyName": cfprLsServerHostFwPolicyName,
       "cfprLsServerIdentPoolName": cfprLsServerIdentPoolName,
       "cfprLsServerIntId": cfprLsServerIntId,
       "cfprLsServerKvmMgmtPolicyName": cfprLsServerKvmMgmtPolicyName,
       "cfprLsServerLocalDiskPolicyName": cfprLsServerLocalDiskPolicyName,
       "cfprLsServerMaintPolicyName": cfprLsServerMaintPolicyName,
       "cfprLsServerMgmtAccessPolicyName": cfprLsServerMgmtAccessPolicyName,
       "cfprLsServerMgmtFwPolicyName": cfprLsServerMgmtFwPolicyName,
       "cfprLsServerName": cfprLsServerName,
       "cfprLsServerOperBiosProfileName": cfprLsServerOperBiosProfileName,
       "cfprLsServerOperBootPolicyName": cfprLsServerOperBootPolicyName,
       "cfprLsServerOperDynamicConPolicyName": cfprLsServerOperDynamicConPolicyName,
       "cfprLsServerOperExtIPPoolName": cfprLsServerOperExtIPPoolName,
       "cfprLsServerOperHostFwPolicyName": cfprLsServerOperHostFwPolicyName,
       "cfprLsServerOperIdentPoolName": cfprLsServerOperIdentPoolName,
       "cfprLsServerOperKvmMgmtPolicyName": cfprLsServerOperKvmMgmtPolicyName,
       "cfprLsServerOperLocalDiskPolicyName": cfprLsServerOperLocalDiskPolicyName,
       "cfprLsServerOperMaintPolicyName": cfprLsServerOperMaintPolicyName,
       "cfprLsServerOperMgmtAccessPolicyName": cfprLsServerOperMgmtAccessPolicyName,
       "cfprLsServerOperMgmtFwPolicyName": cfprLsServerOperMgmtFwPolicyName,
       "cfprLsServerOperPowerPolicyName": cfprLsServerOperPowerPolicyName,
       "cfprLsServerOperScrubPolicyName": cfprLsServerOperScrubPolicyName,
       "cfprLsServerOperSolPolicyName": cfprLsServerOperSolPolicyName,
       "cfprLsServerOperSrcTemplName": cfprLsServerOperSrcTemplName,
       "cfprLsServerOperState": cfprLsServerOperState,
       "cfprLsServerOperStatsPolicyName": cfprLsServerOperStatsPolicyName,
       "cfprLsServerOperVconProfileName": cfprLsServerOperVconProfileName,
       "cfprLsServerOperVmediaPolicyName": cfprLsServerOperVmediaPolicyName,
       "cfprLsServerOwner": cfprLsServerOwner,
       "cfprLsServerPnDn": cfprLsServerPnDn,
       "cfprLsServerPolicyLevel": cfprLsServerPolicyLevel,
       "cfprLsServerPolicyOwner": cfprLsServerPolicyOwner,
       "cfprLsServerPowerPolicyName": cfprLsServerPowerPolicyName,
       "cfprLsServerResolveRemote": cfprLsServerResolveRemote,
       "cfprLsServerScrubPolicyName": cfprLsServerScrubPolicyName,
       "cfprLsServerSolPolicyName": cfprLsServerSolPolicyName,
       "cfprLsServerSrcTemplName": cfprLsServerSrcTemplName,
       "cfprLsServerStatsPolicyName": cfprLsServerStatsPolicyName,
       "cfprLsServerSvnicConfig": cfprLsServerSvnicConfig,
       "cfprLsServerType": cfprLsServerType,
       "cfprLsServerUsrLbl": cfprLsServerUsrLbl,
       "cfprLsServerUuid": cfprLsServerUuid,
       "cfprLsServerUuidSuffix": cfprLsServerUuidSuffix,
       "cfprLsServerVconProfileName": cfprLsServerVconProfileName,
       "cfprLsServerVmediaPolicyName": cfprLsServerVmediaPolicyName,
       "cfprLsServerDeployType": cfprLsServerDeployType,
       "cfprLsServerAssocCtxTable": cfprLsServerAssocCtxTable,
       "cfprLsServerAssocCtxEntry": cfprLsServerAssocCtxEntry,
       "cfprLsServerAssocCtxInstanceId": cfprLsServerAssocCtxInstanceId,
       "cfprLsServerAssocCtxDn": cfprLsServerAssocCtxDn,
       "cfprLsServerAssocCtxRn": cfprLsServerAssocCtxRn,
       "cfprLsServerExtensionTable": cfprLsServerExtensionTable,
       "cfprLsServerExtensionEntry": cfprLsServerExtensionEntry,
       "cfprLsServerExtensionInstanceId": cfprLsServerExtensionInstanceId,
       "cfprLsServerExtensionDn": cfprLsServerExtensionDn,
       "cfprLsServerExtensionRn": cfprLsServerExtensionRn,
       "cfprLsServerExtensionGuid": cfprLsServerExtensionGuid,
       "cfprLsServerExtensionVersion": cfprLsServerExtensionVersion,
       "cfprLsServerFsmTable": cfprLsServerFsmTable,
       "cfprLsServerFsmEntry": cfprLsServerFsmEntry,
       "cfprLsServerFsmInstanceId": cfprLsServerFsmInstanceId,
       "cfprLsServerFsmDn": cfprLsServerFsmDn,
       "cfprLsServerFsmRn": cfprLsServerFsmRn,
       "cfprLsServerFsmCompletionTime": cfprLsServerFsmCompletionTime,
       "cfprLsServerFsmCurrentFsm": cfprLsServerFsmCurrentFsm,
       "cfprLsServerFsmDescrData": cfprLsServerFsmDescrData,
       "cfprLsServerFsmFsmStatus": cfprLsServerFsmFsmStatus,
       "cfprLsServerFsmProgress": cfprLsServerFsmProgress,
       "cfprLsServerFsmRmtErrCode": cfprLsServerFsmRmtErrCode,
       "cfprLsServerFsmRmtErrDescr": cfprLsServerFsmRmtErrDescr,
       "cfprLsServerFsmRmtRslt": cfprLsServerFsmRmtRslt,
       "cfprLsServerFsmStageTable": cfprLsServerFsmStageTable,
       "cfprLsServerFsmStageEntry": cfprLsServerFsmStageEntry,
       "cfprLsServerFsmStageInstanceId": cfprLsServerFsmStageInstanceId,
       "cfprLsServerFsmStageDn": cfprLsServerFsmStageDn,
       "cfprLsServerFsmStageRn": cfprLsServerFsmStageRn,
       "cfprLsServerFsmStageDescrData": cfprLsServerFsmStageDescrData,
       "cfprLsServerFsmStageLastUpdateTime": cfprLsServerFsmStageLastUpdateTime,
       "cfprLsServerFsmStageName": cfprLsServerFsmStageName,
       "cfprLsServerFsmStageOrder": cfprLsServerFsmStageOrder,
       "cfprLsServerFsmStageRetry": cfprLsServerFsmStageRetry,
       "cfprLsServerFsmStageStageStatus": cfprLsServerFsmStageStageStatus,
       "cfprLsServerFsmTaskTable": cfprLsServerFsmTaskTable,
       "cfprLsServerFsmTaskEntry": cfprLsServerFsmTaskEntry,
       "cfprLsServerFsmTaskInstanceId": cfprLsServerFsmTaskInstanceId,
       "cfprLsServerFsmTaskDn": cfprLsServerFsmTaskDn,
       "cfprLsServerFsmTaskRn": cfprLsServerFsmTaskRn,
       "cfprLsServerFsmTaskCompletion": cfprLsServerFsmTaskCompletion,
       "cfprLsServerFsmTaskFlags": cfprLsServerFsmTaskFlags,
       "cfprLsServerFsmTaskItem": cfprLsServerFsmTaskItem,
       "cfprLsServerFsmTaskSeqId": cfprLsServerFsmTaskSeqId,
       "cfprLsTierTable": cfprLsTierTable,
       "cfprLsTierEntry": cfprLsTierEntry,
       "cfprLsTierInstanceId": cfprLsTierInstanceId,
       "cfprLsTierDn": cfprLsTierDn,
       "cfprLsTierRn": cfprLsTierRn,
       "cfprLsTierApply": cfprLsTierApply,
       "cfprLsTierDescr": cfprLsTierDescr,
       "cfprLsTierIntId": cfprLsTierIntId,
       "cfprLsTierName": cfprLsTierName,
       "cfprLsTierPolicyLevel": cfprLsTierPolicyLevel,
       "cfprLsTierPolicyOwner": cfprLsTierPolicyOwner,
       "cfprLsTierSrcTemplName": cfprLsTierSrcTemplName,
       "cfprLsUuidHistoryTable": cfprLsUuidHistoryTable,
       "cfprLsUuidHistoryEntry": cfprLsUuidHistoryEntry,
       "cfprLsUuidHistoryInstanceId": cfprLsUuidHistoryInstanceId,
       "cfprLsUuidHistoryDn": cfprLsUuidHistoryDn,
       "cfprLsUuidHistoryRn": cfprLsUuidHistoryRn,
       "cfprLsUuidHistoryOlduuid": cfprLsUuidHistoryOlduuid,
       "cfprLsVConAssignTable": cfprLsVConAssignTable,
       "cfprLsVConAssignEntry": cfprLsVConAssignEntry,
       "cfprLsVConAssignInstanceId": cfprLsVConAssignInstanceId,
       "cfprLsVConAssignDn": cfprLsVConAssignDn,
       "cfprLsVConAssignRn": cfprLsVConAssignRn,
       "cfprLsVConAssignAdminVcon": cfprLsVConAssignAdminVcon,
       "cfprLsVConAssignOrder": cfprLsVConAssignOrder,
       "cfprLsVConAssignTransport": cfprLsVConAssignTransport,
       "cfprLsVConAssignVnicName": cfprLsVConAssignVnicName,
       "cfprLsVersionBehTable": cfprLsVersionBehTable,
       "cfprLsVersionBehEntry": cfprLsVersionBehEntry,
       "cfprLsVersionBehInstanceId": cfprLsVersionBehInstanceId,
       "cfprLsVersionBehDn": cfprLsVersionBehDn,
       "cfprLsVersionBehRn": cfprLsVersionBehRn,
       "cfprLsVersionBehPciEnum": cfprLsVersionBehPciEnum,
       "cfprLsVersionBehVconMap": cfprLsVersionBehVconMap,
       "cfprLsVersionBehVnicMap": cfprLsVersionBehVnicMap,
       "cfprLsVersionBehVnicOrder": cfprLsVersionBehVnicOrder,
       "cfprLsZoneInitiatorMemberTable": cfprLsZoneInitiatorMemberTable,
       "cfprLsZoneInitiatorMemberEntry": cfprLsZoneInitiatorMemberEntry,
       "cfprLsZoneInitiatorMemberInstanceId": cfprLsZoneInitiatorMemberInstanceId,
       "cfprLsZoneInitiatorMemberDn": cfprLsZoneInitiatorMemberDn,
       "cfprLsZoneInitiatorMemberRn": cfprLsZoneInitiatorMemberRn,
       "cfprLsZoneInitiatorMemberEpDn": cfprLsZoneInitiatorMemberEpDn,
       "cfprLsZoneInitiatorMemberName": cfprLsZoneInitiatorMemberName,
       "cfprLsZoneInitiatorMemberUsrLbl": cfprLsZoneInitiatorMemberUsrLbl,
       "cfprLsZoneInitiatorMemberWwpn": cfprLsZoneInitiatorMemberWwpn,
       "cfprLsZoneTargetMemberTable": cfprLsZoneTargetMemberTable,
       "cfprLsZoneTargetMemberEntry": cfprLsZoneTargetMemberEntry,
       "cfprLsZoneTargetMemberInstanceId": cfprLsZoneTargetMemberInstanceId,
       "cfprLsZoneTargetMemberDn": cfprLsZoneTargetMemberDn,
       "cfprLsZoneTargetMemberRn": cfprLsZoneTargetMemberRn,
       "cfprLsZoneTargetMemberEpDn": cfprLsZoneTargetMemberEpDn,
       "cfprLsZoneTargetMemberName": cfprLsZoneTargetMemberName,
       "cfprLsZoneTargetMemberUsrLbl": cfprLsZoneTargetMemberUsrLbl,
       "cfprLsZoneTargetMemberWwpn": cfprLsZoneTargetMemberWwpn}
)
