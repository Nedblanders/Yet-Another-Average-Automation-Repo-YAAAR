# SNMP MIB module (CISCO-FIREPOWER-AP-COMPUTE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-COMPUTE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:19:41 2026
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

(CfprApManagedObjectDn,
 CfprApManagedObjectId,
 ciscoFirepowerApMIBObjects) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-MIB",
    "CfprApManagedObjectDn",
    "CfprApManagedObjectId",
    "ciscoFirepowerApMIBObjects")

(CfprApComputeABoardPower,
 CfprApComputeAdminLinkAggregation,
 CfprApComputeAdminMemoryState,
 CfprApComputeAdminPowerState,
 CfprApComputeAdminState,
 CfprApComputeAdminTrigger,
 CfprApComputeAlarmSeverity,
 CfprApComputeAssociation,
 CfprApComputeAvailability,
 CfprApComputeBlackListing,
 CfprApComputeBladeFsmCurrentFsm,
 CfprApComputeBladeFsmStageName,
 CfprApComputeBladeFsmTaskFlags,
 CfprApComputeBladeFsmTaskItem,
 CfprApComputeBladeSlotId,
 CfprApComputeChassisConnPolicyChassisId,
 CfprApComputeChassisDiscAction,
 CfprApComputeChassisQualMaxId,
 CfprApComputeChassisQualMinId,
 CfprApComputeCheckPoint,
 CfprApComputeConnectivityRebalancing,
 CfprApComputeDiscovery,
 CfprApComputeIOHubEnvStatsHistThresholded,
 CfprApComputeIOHubEnvStatsThresholded,
 CfprApComputeIssues,
 CfprApComputeLinkAggregation,
 CfprApComputeMbPowerStatsHistThresholded,
 CfprApComputeMbPowerStatsThresholded,
 CfprApComputeMbTempStatsHistThresholded,
 CfprApComputeMbTempStatsThresholded,
 CfprApComputeMemoryUnitConstraintType,
 CfprApComputeMode,
 CfprApComputeOwner,
 CfprApComputePCIeFatalCompletionStatsThresholded,
 CfprApComputePCIeFatalProtocolStatsThresholded,
 CfprApComputePCIeFatalReceiveStatsThresholded,
 CfprApComputePCIeFatalStatsThresholded,
 CfprApComputePciCapOrder,
 CfprApComputePhysicalFsmCurrentFsm,
 CfprApComputePhysicalFsmStageName,
 CfprApComputePhysicalFsmTaskItem,
 CfprApComputePhysicalLowVoltageMemory,
 CfprApComputePooledRackUnitId,
 CfprApComputePooledSlotSlotId,
 CfprApComputePsuClusterState,
 CfprApComputePsuControlRedundancy,
 CfprApComputePsuRedundancy,
 CfprApComputePsuRedundancyOperQualifier,
 CfprApComputePsuRedundancyOperState,
 CfprApComputeRackQualMaxId,
 CfprApComputeRackQualMinId,
 CfprApComputeRackUnitFsmCurrentFsm,
 CfprApComputeRackUnitFsmStageName,
 CfprApComputeRackUnitId,
 CfprApComputeRackUnitMbTempStatsHistThresholded,
 CfprApComputeRackUnitMbTempStatsThresholded,
 CfprApComputeScrubAction,
 CfprApComputeServerDiscPolicyFsmCurrentFsm,
 CfprApComputeServerDiscPolicyFsmStageName,
 CfprApComputeServerDiscPolicyFsmTaskItem,
 CfprApComputeServerMgmtDiscAction,
 CfprApComputeSlotQualMaxId,
 CfprApComputeSlotQualMinId,
 CfprApComputeUpgradeStatus,
 CfprApConditionRemoteInvRslt,
 CfprApEquipmentBoardAggregationRole,
 CfprApEquipmentBoardConnectorType,
 CfprApEquipmentConnectionStatus,
 CfprApEquipmentCpuType,
 CfprApEquipmentOperability,
 CfprApEquipmentPowerState,
 CfprApEquipmentPresence,
 CfprApEquipmentSensorThresholdStatus,
 CfprApEquipmentSlotStatus,
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus,
 CfprApLsOperState,
 CfprApNetworkSwitchId,
 CfprApPolicyPolicyOwner,
 CfprApPoolPoolAssignmentOrder,
 CfprApTrigAckChangeDetails,
 CfprApTrigAckChanges,
 CfprApTrigAckDisr,
 CfprApTrigAckOperState,
 CfprApTrigAckPrevOperState,
 CfprApTrigAdminState) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApComputeABoardPower",
    "CfprApComputeAdminLinkAggregation",
    "CfprApComputeAdminMemoryState",
    "CfprApComputeAdminPowerState",
    "CfprApComputeAdminState",
    "CfprApComputeAdminTrigger",
    "CfprApComputeAlarmSeverity",
    "CfprApComputeAssociation",
    "CfprApComputeAvailability",
    "CfprApComputeBlackListing",
    "CfprApComputeBladeFsmCurrentFsm",
    "CfprApComputeBladeFsmStageName",
    "CfprApComputeBladeFsmTaskFlags",
    "CfprApComputeBladeFsmTaskItem",
    "CfprApComputeBladeSlotId",
    "CfprApComputeChassisConnPolicyChassisId",
    "CfprApComputeChassisDiscAction",
    "CfprApComputeChassisQualMaxId",
    "CfprApComputeChassisQualMinId",
    "CfprApComputeCheckPoint",
    "CfprApComputeConnectivityRebalancing",
    "CfprApComputeDiscovery",
    "CfprApComputeIOHubEnvStatsHistThresholded",
    "CfprApComputeIOHubEnvStatsThresholded",
    "CfprApComputeIssues",
    "CfprApComputeLinkAggregation",
    "CfprApComputeMbPowerStatsHistThresholded",
    "CfprApComputeMbPowerStatsThresholded",
    "CfprApComputeMbTempStatsHistThresholded",
    "CfprApComputeMbTempStatsThresholded",
    "CfprApComputeMemoryUnitConstraintType",
    "CfprApComputeMode",
    "CfprApComputeOwner",
    "CfprApComputePCIeFatalCompletionStatsThresholded",
    "CfprApComputePCIeFatalProtocolStatsThresholded",
    "CfprApComputePCIeFatalReceiveStatsThresholded",
    "CfprApComputePCIeFatalStatsThresholded",
    "CfprApComputePciCapOrder",
    "CfprApComputePhysicalFsmCurrentFsm",
    "CfprApComputePhysicalFsmStageName",
    "CfprApComputePhysicalFsmTaskItem",
    "CfprApComputePhysicalLowVoltageMemory",
    "CfprApComputePooledRackUnitId",
    "CfprApComputePooledSlotSlotId",
    "CfprApComputePsuClusterState",
    "CfprApComputePsuControlRedundancy",
    "CfprApComputePsuRedundancy",
    "CfprApComputePsuRedundancyOperQualifier",
    "CfprApComputePsuRedundancyOperState",
    "CfprApComputeRackQualMaxId",
    "CfprApComputeRackQualMinId",
    "CfprApComputeRackUnitFsmCurrentFsm",
    "CfprApComputeRackUnitFsmStageName",
    "CfprApComputeRackUnitId",
    "CfprApComputeRackUnitMbTempStatsHistThresholded",
    "CfprApComputeRackUnitMbTempStatsThresholded",
    "CfprApComputeScrubAction",
    "CfprApComputeServerDiscPolicyFsmCurrentFsm",
    "CfprApComputeServerDiscPolicyFsmStageName",
    "CfprApComputeServerDiscPolicyFsmTaskItem",
    "CfprApComputeServerMgmtDiscAction",
    "CfprApComputeSlotQualMaxId",
    "CfprApComputeSlotQualMinId",
    "CfprApComputeUpgradeStatus",
    "CfprApConditionRemoteInvRslt",
    "CfprApEquipmentBoardAggregationRole",
    "CfprApEquipmentBoardConnectorType",
    "CfprApEquipmentConnectionStatus",
    "CfprApEquipmentCpuType",
    "CfprApEquipmentOperability",
    "CfprApEquipmentPowerState",
    "CfprApEquipmentPresence",
    "CfprApEquipmentSensorThresholdStatus",
    "CfprApEquipmentSlotStatus",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApLsOperState",
    "CfprApNetworkSwitchId",
    "CfprApPolicyPolicyOwner",
    "CfprApPoolPoolAssignmentOrder",
    "CfprApTrigAckChangeDetails",
    "CfprApTrigAckChanges",
    "CfprApTrigAckDisr",
    "CfprApTrigAckOperState",
    "CfprApTrigAckPrevOperState",
    "CfprApTrigAdminState")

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

cfprApComputeObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12)
)
if mibBuilder.loadTexts:
    cfprApComputeObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApComputeObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApComputeObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApComputeObjects.setDescription("MIB representation of the Cisco Firepower COMPUTE management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApComputeAutoconfigPolicyTable_Object = MibTable
cfprApComputeAutoconfigPolicyTable = _CfprApComputeAutoconfigPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1)
)
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyTable.setDescription("Cisco Firepower compute:AutoconfigPolicy managed object table")
_CfprApComputeAutoconfigPolicyEntry_Object = MibTableRow
cfprApComputeAutoconfigPolicyEntry = _CfprApComputeAutoconfigPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1)
)
cfprApComputeAutoconfigPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeAutoconfigPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyEntry.setDescription("Entry for the cfprApComputeAutoconfigPolicyTable table.")
_CfprApComputeAutoconfigPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeAutoconfigPolicyInstanceId_Object = MibTableColumn
cfprApComputeAutoconfigPolicyInstanceId = _CfprApComputeAutoconfigPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 1),
    _CfprApComputeAutoconfigPolicyInstanceId_Type()
)
cfprApComputeAutoconfigPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeAutoconfigPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeAutoconfigPolicyDn_Object = MibTableColumn
cfprApComputeAutoconfigPolicyDn = _CfprApComputeAutoconfigPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 2),
    _CfprApComputeAutoconfigPolicyDn_Type()
)
cfprApComputeAutoconfigPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyDn.setDescription("Cisco Firepower compute:AutoconfigPolicy:dn managed object property")
_CfprApComputeAutoconfigPolicyRn_Type = SnmpAdminString
_CfprApComputeAutoconfigPolicyRn_Object = MibTableColumn
cfprApComputeAutoconfigPolicyRn = _CfprApComputeAutoconfigPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 3),
    _CfprApComputeAutoconfigPolicyRn_Type()
)
cfprApComputeAutoconfigPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyRn.setDescription("Cisco Firepower compute:AutoconfigPolicy:rn managed object property")
_CfprApComputeAutoconfigPolicyDescr_Type = SnmpAdminString
_CfprApComputeAutoconfigPolicyDescr_Object = MibTableColumn
cfprApComputeAutoconfigPolicyDescr = _CfprApComputeAutoconfigPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 4),
    _CfprApComputeAutoconfigPolicyDescr_Type()
)
cfprApComputeAutoconfigPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyDescr.setDescription("Cisco Firepower compute:AutoconfigPolicy:descr managed object property")
_CfprApComputeAutoconfigPolicyDstDn_Type = SnmpAdminString
_CfprApComputeAutoconfigPolicyDstDn_Object = MibTableColumn
cfprApComputeAutoconfigPolicyDstDn = _CfprApComputeAutoconfigPolicyDstDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 5),
    _CfprApComputeAutoconfigPolicyDstDn_Type()
)
cfprApComputeAutoconfigPolicyDstDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyDstDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyDstDn.setDescription("Cisco Firepower compute:AutoconfigPolicy:dstDn managed object property")
_CfprApComputeAutoconfigPolicyIntId_Type = SnmpAdminString
_CfprApComputeAutoconfigPolicyIntId_Object = MibTableColumn
cfprApComputeAutoconfigPolicyIntId = _CfprApComputeAutoconfigPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 6),
    _CfprApComputeAutoconfigPolicyIntId_Type()
)
cfprApComputeAutoconfigPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyIntId.setDescription("Cisco Firepower compute:AutoconfigPolicy:intId managed object property")
_CfprApComputeAutoconfigPolicyName_Type = SnmpAdminString
_CfprApComputeAutoconfigPolicyName_Object = MibTableColumn
cfprApComputeAutoconfigPolicyName = _CfprApComputeAutoconfigPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 7),
    _CfprApComputeAutoconfigPolicyName_Type()
)
cfprApComputeAutoconfigPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyName.setDescription("Cisco Firepower compute:AutoconfigPolicy:name managed object property")
_CfprApComputeAutoconfigPolicyPolicyLevel_Type = Gauge32
_CfprApComputeAutoconfigPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeAutoconfigPolicyPolicyLevel = _CfprApComputeAutoconfigPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 8),
    _CfprApComputeAutoconfigPolicyPolicyLevel_Type()
)
cfprApComputeAutoconfigPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyPolicyLevel.setDescription("Cisco Firepower compute:AutoconfigPolicy:policyLevel managed object property")
_CfprApComputeAutoconfigPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeAutoconfigPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeAutoconfigPolicyPolicyOwner = _CfprApComputeAutoconfigPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 9),
    _CfprApComputeAutoconfigPolicyPolicyOwner_Type()
)
cfprApComputeAutoconfigPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyPolicyOwner.setDescription("Cisco Firepower compute:AutoconfigPolicy:policyOwner managed object property")
_CfprApComputeAutoconfigPolicyQualifier_Type = SnmpAdminString
_CfprApComputeAutoconfigPolicyQualifier_Object = MibTableColumn
cfprApComputeAutoconfigPolicyQualifier = _CfprApComputeAutoconfigPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 10),
    _CfprApComputeAutoconfigPolicyQualifier_Type()
)
cfprApComputeAutoconfigPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicyQualifier.setDescription("Cisco Firepower compute:AutoconfigPolicy:qualifier managed object property")
_CfprApComputeAutoconfigPolicySrcTemplName_Type = SnmpAdminString
_CfprApComputeAutoconfigPolicySrcTemplName_Object = MibTableColumn
cfprApComputeAutoconfigPolicySrcTemplName = _CfprApComputeAutoconfigPolicySrcTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 1, 1, 11),
    _CfprApComputeAutoconfigPolicySrcTemplName_Type()
)
cfprApComputeAutoconfigPolicySrcTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicySrcTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeAutoconfigPolicySrcTemplName.setDescription("Cisco Firepower compute:AutoconfigPolicy:srcTemplName managed object property")
_CfprApComputeBladeTable_Object = MibTable
cfprApComputeBladeTable = _CfprApComputeBladeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2)
)
if mibBuilder.loadTexts:
    cfprApComputeBladeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeTable.setDescription("Cisco Firepower compute:Blade managed object table")
_CfprApComputeBladeEntry_Object = MibTableRow
cfprApComputeBladeEntry = _CfprApComputeBladeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1)
)
cfprApComputeBladeEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBladeInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBladeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeEntry.setDescription("Entry for the cfprApComputeBladeTable table.")
_CfprApComputeBladeInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBladeInstanceId_Object = MibTableColumn
cfprApComputeBladeInstanceId = _CfprApComputeBladeInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 1),
    _CfprApComputeBladeInstanceId_Type()
)
cfprApComputeBladeInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBladeInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBladeDn_Type = CfprApManagedObjectDn
_CfprApComputeBladeDn_Object = MibTableColumn
cfprApComputeBladeDn = _CfprApComputeBladeDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 2),
    _CfprApComputeBladeDn_Type()
)
cfprApComputeBladeDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDn.setDescription("Cisco Firepower compute:Blade:dn managed object property")
_CfprApComputeBladeRn_Type = SnmpAdminString
_CfprApComputeBladeRn_Object = MibTableColumn
cfprApComputeBladeRn = _CfprApComputeBladeRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 3),
    _CfprApComputeBladeRn_Type()
)
cfprApComputeBladeRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeRn.setDescription("Cisco Firepower compute:Blade:rn managed object property")
_CfprApComputeBladeAdminPower_Type = CfprApComputeAdminPowerState
_CfprApComputeBladeAdminPower_Object = MibTableColumn
cfprApComputeBladeAdminPower = _CfprApComputeBladeAdminPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 4),
    _CfprApComputeBladeAdminPower_Type()
)
cfprApComputeBladeAdminPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeAdminPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeAdminPower.setDescription("Cisco Firepower compute:Blade:adminPower managed object property")
_CfprApComputeBladeAdminState_Type = CfprApComputeAdminState
_CfprApComputeBladeAdminState_Object = MibTableColumn
cfprApComputeBladeAdminState = _CfprApComputeBladeAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 5),
    _CfprApComputeBladeAdminState_Type()
)
cfprApComputeBladeAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeAdminState.setDescription("Cisco Firepower compute:Blade:adminState managed object property")
_CfprApComputeBladeAssignedToDn_Type = SnmpAdminString
_CfprApComputeBladeAssignedToDn_Object = MibTableColumn
cfprApComputeBladeAssignedToDn = _CfprApComputeBladeAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 6),
    _CfprApComputeBladeAssignedToDn_Type()
)
cfprApComputeBladeAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeAssignedToDn.setDescription("Cisco Firepower compute:Blade:assignedToDn managed object property")
_CfprApComputeBladeAssociation_Type = CfprApComputeAssociation
_CfprApComputeBladeAssociation_Object = MibTableColumn
cfprApComputeBladeAssociation = _CfprApComputeBladeAssociation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 7),
    _CfprApComputeBladeAssociation_Type()
)
cfprApComputeBladeAssociation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeAssociation.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeAssociation.setDescription("Cisco Firepower compute:Blade:association managed object property")
_CfprApComputeBladeAvailability_Type = CfprApComputeAvailability
_CfprApComputeBladeAvailability_Object = MibTableColumn
cfprApComputeBladeAvailability = _CfprApComputeBladeAvailability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 8),
    _CfprApComputeBladeAvailability_Type()
)
cfprApComputeBladeAvailability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeAvailability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeAvailability.setDescription("Cisco Firepower compute:Blade:availability managed object property")
_CfprApComputeBladeAvailableMemory_Type = Gauge32
_CfprApComputeBladeAvailableMemory_Object = MibTableColumn
cfprApComputeBladeAvailableMemory = _CfprApComputeBladeAvailableMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 9),
    _CfprApComputeBladeAvailableMemory_Type()
)
cfprApComputeBladeAvailableMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeAvailableMemory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeAvailableMemory.setDescription("Cisco Firepower compute:Blade:availableMemory managed object property")
_CfprApComputeBladeChassisId_Type = Gauge32
_CfprApComputeBladeChassisId_Object = MibTableColumn
cfprApComputeBladeChassisId = _CfprApComputeBladeChassisId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 10),
    _CfprApComputeBladeChassisId_Type()
)
cfprApComputeBladeChassisId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeChassisId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeChassisId.setDescription("Cisco Firepower compute:Blade:chassisId managed object property")
_CfprApComputeBladeCheckPoint_Type = CfprApComputeCheckPoint
_CfprApComputeBladeCheckPoint_Object = MibTableColumn
cfprApComputeBladeCheckPoint = _CfprApComputeBladeCheckPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 11),
    _CfprApComputeBladeCheckPoint_Type()
)
cfprApComputeBladeCheckPoint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeCheckPoint.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeCheckPoint.setDescription("Cisco Firepower compute:Blade:checkPoint managed object property")
_CfprApComputeBladeConnPath_Type = CfprApEquipmentConnectionStatus
_CfprApComputeBladeConnPath_Object = MibTableColumn
cfprApComputeBladeConnPath = _CfprApComputeBladeConnPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 12),
    _CfprApComputeBladeConnPath_Type()
)
cfprApComputeBladeConnPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeConnPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeConnPath.setDescription("Cisco Firepower compute:Blade:connPath managed object property")
_CfprApComputeBladeConnStatus_Type = CfprApEquipmentConnectionStatus
_CfprApComputeBladeConnStatus_Object = MibTableColumn
cfprApComputeBladeConnStatus = _CfprApComputeBladeConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 13),
    _CfprApComputeBladeConnStatus_Type()
)
cfprApComputeBladeConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeConnStatus.setDescription("Cisco Firepower compute:Blade:connStatus managed object property")
_CfprApComputeBladeDescr_Type = SnmpAdminString
_CfprApComputeBladeDescr_Object = MibTableColumn
cfprApComputeBladeDescr = _CfprApComputeBladeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 14),
    _CfprApComputeBladeDescr_Type()
)
cfprApComputeBladeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDescr.setDescription("Cisco Firepower compute:Blade:descr managed object property")
_CfprApComputeBladeDiscovery_Type = CfprApComputeDiscovery
_CfprApComputeBladeDiscovery_Object = MibTableColumn
cfprApComputeBladeDiscovery = _CfprApComputeBladeDiscovery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 15),
    _CfprApComputeBladeDiscovery_Type()
)
cfprApComputeBladeDiscovery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscovery.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscovery.setDescription("Cisco Firepower compute:Blade:discovery managed object property")
_CfprApComputeBladeFltAggr_Type = Unsigned64
_CfprApComputeBladeFltAggr_Object = MibTableColumn
cfprApComputeBladeFltAggr = _CfprApComputeBladeFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 16),
    _CfprApComputeBladeFltAggr_Type()
)
cfprApComputeBladeFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFltAggr.setDescription("Cisco Firepower compute:Blade:fltAggr managed object property")
_CfprApComputeBladeFsmDescr_Type = SnmpAdminString
_CfprApComputeBladeFsmDescr_Object = MibTableColumn
cfprApComputeBladeFsmDescr = _CfprApComputeBladeFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 17),
    _CfprApComputeBladeFsmDescr_Type()
)
cfprApComputeBladeFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmDescr.setDescription("Cisco Firepower compute:Blade:fsmDescr managed object property")
_CfprApComputeBladeFsmFlags_Type = SnmpAdminString
_CfprApComputeBladeFsmFlags_Object = MibTableColumn
cfprApComputeBladeFsmFlags = _CfprApComputeBladeFsmFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 18),
    _CfprApComputeBladeFsmFlags_Type()
)
cfprApComputeBladeFsmFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmFlags.setDescription("Cisco Firepower compute:Blade:fsmFlags managed object property")
_CfprApComputeBladeFsmPrev_Type = SnmpAdminString
_CfprApComputeBladeFsmPrev_Object = MibTableColumn
cfprApComputeBladeFsmPrev = _CfprApComputeBladeFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 19),
    _CfprApComputeBladeFsmPrev_Type()
)
cfprApComputeBladeFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmPrev.setDescription("Cisco Firepower compute:Blade:fsmPrev managed object property")
_CfprApComputeBladeFsmProgr_Type = Gauge32
_CfprApComputeBladeFsmProgr_Object = MibTableColumn
cfprApComputeBladeFsmProgr = _CfprApComputeBladeFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 20),
    _CfprApComputeBladeFsmProgr_Type()
)
cfprApComputeBladeFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmProgr.setDescription("Cisco Firepower compute:Blade:fsmProgr managed object property")
_CfprApComputeBladeFsmRmtInvErrCode_Type = Gauge32
_CfprApComputeBladeFsmRmtInvErrCode_Object = MibTableColumn
cfprApComputeBladeFsmRmtInvErrCode = _CfprApComputeBladeFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 21),
    _CfprApComputeBladeFsmRmtInvErrCode_Type()
)
cfprApComputeBladeFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtInvErrCode.setDescription("Cisco Firepower compute:Blade:fsmRmtInvErrCode managed object property")
_CfprApComputeBladeFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApComputeBladeFsmRmtInvErrDescr_Object = MibTableColumn
cfprApComputeBladeFsmRmtInvErrDescr = _CfprApComputeBladeFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 22),
    _CfprApComputeBladeFsmRmtInvErrDescr_Type()
)
cfprApComputeBladeFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtInvErrDescr.setDescription("Cisco Firepower compute:Blade:fsmRmtInvErrDescr managed object property")
_CfprApComputeBladeFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApComputeBladeFsmRmtInvRslt_Object = MibTableColumn
cfprApComputeBladeFsmRmtInvRslt = _CfprApComputeBladeFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 23),
    _CfprApComputeBladeFsmRmtInvRslt_Type()
)
cfprApComputeBladeFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtInvRslt.setDescription("Cisco Firepower compute:Blade:fsmRmtInvRslt managed object property")
_CfprApComputeBladeFsmStageDescr_Type = SnmpAdminString
_CfprApComputeBladeFsmStageDescr_Object = MibTableColumn
cfprApComputeBladeFsmStageDescr = _CfprApComputeBladeFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 24),
    _CfprApComputeBladeFsmStageDescr_Type()
)
cfprApComputeBladeFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageDescr.setDescription("Cisco Firepower compute:Blade:fsmStageDescr managed object property")
_CfprApComputeBladeFsmStamp_Type = DateAndTime
_CfprApComputeBladeFsmStamp_Object = MibTableColumn
cfprApComputeBladeFsmStamp = _CfprApComputeBladeFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 25),
    _CfprApComputeBladeFsmStamp_Type()
)
cfprApComputeBladeFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStamp.setDescription("Cisco Firepower compute:Blade:fsmStamp managed object property")
_CfprApComputeBladeFsmStatus_Type = SnmpAdminString
_CfprApComputeBladeFsmStatus_Object = MibTableColumn
cfprApComputeBladeFsmStatus = _CfprApComputeBladeFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 26),
    _CfprApComputeBladeFsmStatus_Type()
)
cfprApComputeBladeFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStatus.setDescription("Cisco Firepower compute:Blade:fsmStatus managed object property")
_CfprApComputeBladeFsmTry_Type = Gauge32
_CfprApComputeBladeFsmTry_Object = MibTableColumn
cfprApComputeBladeFsmTry = _CfprApComputeBladeFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 27),
    _CfprApComputeBladeFsmTry_Type()
)
cfprApComputeBladeFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTry.setDescription("Cisco Firepower compute:Blade:fsmTry managed object property")
_CfprApComputeBladeIntId_Type = SnmpAdminString
_CfprApComputeBladeIntId_Object = MibTableColumn
cfprApComputeBladeIntId = _CfprApComputeBladeIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 28),
    _CfprApComputeBladeIntId_Type()
)
cfprApComputeBladeIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeIntId.setDescription("Cisco Firepower compute:Blade:intId managed object property")
_CfprApComputeBladeLc_Type = CfprApComputeAdminTrigger
_CfprApComputeBladeLc_Object = MibTableColumn
cfprApComputeBladeLc = _CfprApComputeBladeLc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 29),
    _CfprApComputeBladeLc_Type()
)
cfprApComputeBladeLc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeLc.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeLc.setDescription("Cisco Firepower compute:Blade:lc managed object property")
_CfprApComputeBladeLcTs_Type = DateAndTime
_CfprApComputeBladeLcTs_Object = MibTableColumn
cfprApComputeBladeLcTs = _CfprApComputeBladeLcTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 30),
    _CfprApComputeBladeLcTs_Type()
)
cfprApComputeBladeLcTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeLcTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeLcTs.setDescription("Cisco Firepower compute:Blade:lcTs managed object property")
_CfprApComputeBladeLocalId_Type = SnmpAdminString
_CfprApComputeBladeLocalId_Object = MibTableColumn
cfprApComputeBladeLocalId = _CfprApComputeBladeLocalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 31),
    _CfprApComputeBladeLocalId_Type()
)
cfprApComputeBladeLocalId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeLocalId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeLocalId.setDescription("Cisco Firepower compute:Blade:localId managed object property")
_CfprApComputeBladeLowVoltageMemory_Type = CfprApComputePhysicalLowVoltageMemory
_CfprApComputeBladeLowVoltageMemory_Object = MibTableColumn
cfprApComputeBladeLowVoltageMemory = _CfprApComputeBladeLowVoltageMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 32),
    _CfprApComputeBladeLowVoltageMemory_Type()
)
cfprApComputeBladeLowVoltageMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeLowVoltageMemory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeLowVoltageMemory.setDescription("Cisco Firepower compute:Blade:lowVoltageMemory managed object property")
_CfprApComputeBladeManagingInst_Type = CfprApNetworkSwitchId
_CfprApComputeBladeManagingInst_Object = MibTableColumn
cfprApComputeBladeManagingInst = _CfprApComputeBladeManagingInst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 33),
    _CfprApComputeBladeManagingInst_Type()
)
cfprApComputeBladeManagingInst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeManagingInst.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeManagingInst.setDescription("Cisco Firepower compute:Blade:managingInst managed object property")
_CfprApComputeBladeMemorySpeed_Type = Gauge32
_CfprApComputeBladeMemorySpeed_Object = MibTableColumn
cfprApComputeBladeMemorySpeed = _CfprApComputeBladeMemorySpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 34),
    _CfprApComputeBladeMemorySpeed_Type()
)
cfprApComputeBladeMemorySpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeMemorySpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeMemorySpeed.setDescription("Cisco Firepower compute:Blade:memorySpeed managed object property")
_CfprApComputeBladeMfgTime_Type = DateAndTime
_CfprApComputeBladeMfgTime_Object = MibTableColumn
cfprApComputeBladeMfgTime = _CfprApComputeBladeMfgTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 35),
    _CfprApComputeBladeMfgTime_Type()
)
cfprApComputeBladeMfgTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeMfgTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeMfgTime.setDescription("Cisco Firepower compute:Blade:mfgTime managed object property")
_CfprApComputeBladeModel_Type = SnmpAdminString
_CfprApComputeBladeModel_Object = MibTableColumn
cfprApComputeBladeModel = _CfprApComputeBladeModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 36),
    _CfprApComputeBladeModel_Type()
)
cfprApComputeBladeModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeModel.setDescription("Cisco Firepower compute:Blade:model managed object property")
_CfprApComputeBladeName_Type = SnmpAdminString
_CfprApComputeBladeName_Object = MibTableColumn
cfprApComputeBladeName = _CfprApComputeBladeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 37),
    _CfprApComputeBladeName_Type()
)
cfprApComputeBladeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeName.setDescription("Cisco Firepower compute:Blade:name managed object property")
_CfprApComputeBladeNumOfAdaptors_Type = Gauge32
_CfprApComputeBladeNumOfAdaptors_Object = MibTableColumn
cfprApComputeBladeNumOfAdaptors = _CfprApComputeBladeNumOfAdaptors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 38),
    _CfprApComputeBladeNumOfAdaptors_Type()
)
cfprApComputeBladeNumOfAdaptors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfAdaptors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfAdaptors.setDescription("Cisco Firepower compute:Blade:numOfAdaptors managed object property")
_CfprApComputeBladeNumOfCores_Type = Gauge32
_CfprApComputeBladeNumOfCores_Object = MibTableColumn
cfprApComputeBladeNumOfCores = _CfprApComputeBladeNumOfCores_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 39),
    _CfprApComputeBladeNumOfCores_Type()
)
cfprApComputeBladeNumOfCores.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfCores.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfCores.setDescription("Cisco Firepower compute:Blade:numOfCores managed object property")
_CfprApComputeBladeNumOfCoresEnabled_Type = Gauge32
_CfprApComputeBladeNumOfCoresEnabled_Object = MibTableColumn
cfprApComputeBladeNumOfCoresEnabled = _CfprApComputeBladeNumOfCoresEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 40),
    _CfprApComputeBladeNumOfCoresEnabled_Type()
)
cfprApComputeBladeNumOfCoresEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfCoresEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfCoresEnabled.setDescription("Cisco Firepower compute:Blade:numOfCoresEnabled managed object property")
_CfprApComputeBladeNumOfCpus_Type = Gauge32
_CfprApComputeBladeNumOfCpus_Object = MibTableColumn
cfprApComputeBladeNumOfCpus = _CfprApComputeBladeNumOfCpus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 41),
    _CfprApComputeBladeNumOfCpus_Type()
)
cfprApComputeBladeNumOfCpus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfCpus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfCpus.setDescription("Cisco Firepower compute:Blade:numOfCpus managed object property")
_CfprApComputeBladeNumOfEthHostIfs_Type = Gauge32
_CfprApComputeBladeNumOfEthHostIfs_Object = MibTableColumn
cfprApComputeBladeNumOfEthHostIfs = _CfprApComputeBladeNumOfEthHostIfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 42),
    _CfprApComputeBladeNumOfEthHostIfs_Type()
)
cfprApComputeBladeNumOfEthHostIfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfEthHostIfs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfEthHostIfs.setDescription("Cisco Firepower compute:Blade:numOfEthHostIfs managed object property")
_CfprApComputeBladeNumOfFcHostIfs_Type = Gauge32
_CfprApComputeBladeNumOfFcHostIfs_Object = MibTableColumn
cfprApComputeBladeNumOfFcHostIfs = _CfprApComputeBladeNumOfFcHostIfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 43),
    _CfprApComputeBladeNumOfFcHostIfs_Type()
)
cfprApComputeBladeNumOfFcHostIfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfFcHostIfs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfFcHostIfs.setDescription("Cisco Firepower compute:Blade:numOfFcHostIfs managed object property")
_CfprApComputeBladeNumOfThreads_Type = Gauge32
_CfprApComputeBladeNumOfThreads_Object = MibTableColumn
cfprApComputeBladeNumOfThreads = _CfprApComputeBladeNumOfThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 44),
    _CfprApComputeBladeNumOfThreads_Type()
)
cfprApComputeBladeNumOfThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfThreads.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeNumOfThreads.setDescription("Cisco Firepower compute:Blade:numOfThreads managed object property")
_CfprApComputeBladeOperPower_Type = CfprApEquipmentPowerState
_CfprApComputeBladeOperPower_Object = MibTableColumn
cfprApComputeBladeOperPower = _CfprApComputeBladeOperPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 45),
    _CfprApComputeBladeOperPower_Type()
)
cfprApComputeBladeOperPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperPower.setDescription("Cisco Firepower compute:Blade:operPower managed object property")
_CfprApComputeBladeOperQualifier_Type = CfprApComputeIssues
_CfprApComputeBladeOperQualifier_Object = MibTableColumn
cfprApComputeBladeOperQualifier = _CfprApComputeBladeOperQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 46),
    _CfprApComputeBladeOperQualifier_Type()
)
cfprApComputeBladeOperQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperQualifier.setDescription("Cisco Firepower compute:Blade:operQualifier managed object property")
_CfprApComputeBladeOperState_Type = CfprApLsOperState
_CfprApComputeBladeOperState_Object = MibTableColumn
cfprApComputeBladeOperState = _CfprApComputeBladeOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 47),
    _CfprApComputeBladeOperState_Type()
)
cfprApComputeBladeOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperState.setDescription("Cisco Firepower compute:Blade:operState managed object property")
_CfprApComputeBladeOperability_Type = CfprApEquipmentOperability
_CfprApComputeBladeOperability_Object = MibTableColumn
cfprApComputeBladeOperability = _CfprApComputeBladeOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 48),
    _CfprApComputeBladeOperability_Type()
)
cfprApComputeBladeOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeOperability.setDescription("Cisco Firepower compute:Blade:operability managed object property")
_CfprApComputeBladeOriginalUuid_Type = SnmpAdminString
_CfprApComputeBladeOriginalUuid_Object = MibTableColumn
cfprApComputeBladeOriginalUuid = _CfprApComputeBladeOriginalUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 49),
    _CfprApComputeBladeOriginalUuid_Type()
)
cfprApComputeBladeOriginalUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeOriginalUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeOriginalUuid.setDescription("Cisco Firepower compute:Blade:originalUuid managed object property")
_CfprApComputeBladePartNumber_Type = SnmpAdminString
_CfprApComputeBladePartNumber_Object = MibTableColumn
cfprApComputeBladePartNumber = _CfprApComputeBladePartNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 50),
    _CfprApComputeBladePartNumber_Type()
)
cfprApComputeBladePartNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladePartNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladePartNumber.setDescription("Cisco Firepower compute:Blade:partNumber managed object property")
_CfprApComputeBladePolicyLevel_Type = Gauge32
_CfprApComputeBladePolicyLevel_Object = MibTableColumn
cfprApComputeBladePolicyLevel = _CfprApComputeBladePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 51),
    _CfprApComputeBladePolicyLevel_Type()
)
cfprApComputeBladePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladePolicyLevel.setDescription("Cisco Firepower compute:Blade:policyLevel managed object property")
_CfprApComputeBladePolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeBladePolicyOwner_Object = MibTableColumn
cfprApComputeBladePolicyOwner = _CfprApComputeBladePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 52),
    _CfprApComputeBladePolicyOwner_Type()
)
cfprApComputeBladePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladePolicyOwner.setDescription("Cisco Firepower compute:Blade:policyOwner managed object property")
_CfprApComputeBladePresence_Type = CfprApEquipmentSlotStatus
_CfprApComputeBladePresence_Object = MibTableColumn
cfprApComputeBladePresence = _CfprApComputeBladePresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 53),
    _CfprApComputeBladePresence_Type()
)
cfprApComputeBladePresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladePresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladePresence.setDescription("Cisco Firepower compute:Blade:presence managed object property")
_CfprApComputeBladeRevision_Type = SnmpAdminString
_CfprApComputeBladeRevision_Object = MibTableColumn
cfprApComputeBladeRevision = _CfprApComputeBladeRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 54),
    _CfprApComputeBladeRevision_Type()
)
cfprApComputeBladeRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeRevision.setDescription("Cisco Firepower compute:Blade:revision managed object property")
_CfprApComputeBladeScaledMode_Type = CfprApComputeMode
_CfprApComputeBladeScaledMode_Object = MibTableColumn
cfprApComputeBladeScaledMode = _CfprApComputeBladeScaledMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 55),
    _CfprApComputeBladeScaledMode_Type()
)
cfprApComputeBladeScaledMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeScaledMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeScaledMode.setDescription("Cisco Firepower compute:Blade:scaledMode managed object property")
_CfprApComputeBladeSerial_Type = SnmpAdminString
_CfprApComputeBladeSerial_Object = MibTableColumn
cfprApComputeBladeSerial = _CfprApComputeBladeSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 56),
    _CfprApComputeBladeSerial_Type()
)
cfprApComputeBladeSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeSerial.setDescription("Cisco Firepower compute:Blade:serial managed object property")
_CfprApComputeBladeServerId_Type = SnmpAdminString
_CfprApComputeBladeServerId_Object = MibTableColumn
cfprApComputeBladeServerId = _CfprApComputeBladeServerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 57),
    _CfprApComputeBladeServerId_Type()
)
cfprApComputeBladeServerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeServerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeServerId.setDescription("Cisco Firepower compute:Blade:serverId managed object property")
_CfprApComputeBladeSlotId_Type = CfprApComputeBladeSlotId
_CfprApComputeBladeSlotId_Object = MibTableColumn
cfprApComputeBladeSlotId = _CfprApComputeBladeSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 58),
    _CfprApComputeBladeSlotId_Type()
)
cfprApComputeBladeSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeSlotId.setDescription("Cisco Firepower compute:Blade:slotId managed object property")
_CfprApComputeBladeTotalMemory_Type = Gauge32
_CfprApComputeBladeTotalMemory_Object = MibTableColumn
cfprApComputeBladeTotalMemory = _CfprApComputeBladeTotalMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 59),
    _CfprApComputeBladeTotalMemory_Type()
)
cfprApComputeBladeTotalMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeTotalMemory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeTotalMemory.setDescription("Cisco Firepower compute:Blade:totalMemory managed object property")
_CfprApComputeBladeUpgradeScenario_Type = CfprApComputeUpgradeStatus
_CfprApComputeBladeUpgradeScenario_Object = MibTableColumn
cfprApComputeBladeUpgradeScenario = _CfprApComputeBladeUpgradeScenario_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 60),
    _CfprApComputeBladeUpgradeScenario_Type()
)
cfprApComputeBladeUpgradeScenario.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeUpgradeScenario.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeUpgradeScenario.setDescription("Cisco Firepower compute:Blade:upgradeScenario managed object property")
_CfprApComputeBladeUsrLbl_Type = SnmpAdminString
_CfprApComputeBladeUsrLbl_Object = MibTableColumn
cfprApComputeBladeUsrLbl = _CfprApComputeBladeUsrLbl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 61),
    _CfprApComputeBladeUsrLbl_Type()
)
cfprApComputeBladeUsrLbl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeUsrLbl.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeUsrLbl.setDescription("Cisco Firepower compute:Blade:usrLbl managed object property")
_CfprApComputeBladeUuid_Type = SnmpAdminString
_CfprApComputeBladeUuid_Object = MibTableColumn
cfprApComputeBladeUuid = _CfprApComputeBladeUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 62),
    _CfprApComputeBladeUuid_Type()
)
cfprApComputeBladeUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeUuid.setDescription("Cisco Firepower compute:Blade:uuid managed object property")
_CfprApComputeBladeVendor_Type = SnmpAdminString
_CfprApComputeBladeVendor_Object = MibTableColumn
cfprApComputeBladeVendor = _CfprApComputeBladeVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 63),
    _CfprApComputeBladeVendor_Type()
)
cfprApComputeBladeVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeVendor.setDescription("Cisco Firepower compute:Blade:vendor managed object property")
_CfprApComputeBladeVid_Type = SnmpAdminString
_CfprApComputeBladeVid_Object = MibTableColumn
cfprApComputeBladeVid = _CfprApComputeBladeVid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 2, 1, 64),
    _CfprApComputeBladeVid_Type()
)
cfprApComputeBladeVid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeVid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeVid.setDescription("Cisco Firepower compute:Blade:vid managed object property")
_CfprApComputeBladeDiscPolicyTable_Object = MibTable
cfprApComputeBladeDiscPolicyTable = _CfprApComputeBladeDiscPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3)
)
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyTable.setDescription("Cisco Firepower compute:BladeDiscPolicy managed object table")
_CfprApComputeBladeDiscPolicyEntry_Object = MibTableRow
cfprApComputeBladeDiscPolicyEntry = _CfprApComputeBladeDiscPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1)
)
cfprApComputeBladeDiscPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBladeDiscPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyEntry.setDescription("Entry for the cfprApComputeBladeDiscPolicyTable table.")
_CfprApComputeBladeDiscPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBladeDiscPolicyInstanceId_Object = MibTableColumn
cfprApComputeBladeDiscPolicyInstanceId = _CfprApComputeBladeDiscPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 1),
    _CfprApComputeBladeDiscPolicyInstanceId_Type()
)
cfprApComputeBladeDiscPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBladeDiscPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeBladeDiscPolicyDn_Object = MibTableColumn
cfprApComputeBladeDiscPolicyDn = _CfprApComputeBladeDiscPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 2),
    _CfprApComputeBladeDiscPolicyDn_Type()
)
cfprApComputeBladeDiscPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyDn.setDescription("Cisco Firepower compute:BladeDiscPolicy:dn managed object property")
_CfprApComputeBladeDiscPolicyRn_Type = SnmpAdminString
_CfprApComputeBladeDiscPolicyRn_Object = MibTableColumn
cfprApComputeBladeDiscPolicyRn = _CfprApComputeBladeDiscPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 3),
    _CfprApComputeBladeDiscPolicyRn_Type()
)
cfprApComputeBladeDiscPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyRn.setDescription("Cisco Firepower compute:BladeDiscPolicy:rn managed object property")
_CfprApComputeBladeDiscPolicyAction_Type = SnmpAdminString
_CfprApComputeBladeDiscPolicyAction_Object = MibTableColumn
cfprApComputeBladeDiscPolicyAction = _CfprApComputeBladeDiscPolicyAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 4),
    _CfprApComputeBladeDiscPolicyAction_Type()
)
cfprApComputeBladeDiscPolicyAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyAction.setDescription("Cisco Firepower compute:BladeDiscPolicy:action managed object property")
_CfprApComputeBladeDiscPolicyDescr_Type = SnmpAdminString
_CfprApComputeBladeDiscPolicyDescr_Object = MibTableColumn
cfprApComputeBladeDiscPolicyDescr = _CfprApComputeBladeDiscPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 5),
    _CfprApComputeBladeDiscPolicyDescr_Type()
)
cfprApComputeBladeDiscPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyDescr.setDescription("Cisco Firepower compute:BladeDiscPolicy:descr managed object property")
_CfprApComputeBladeDiscPolicyIntId_Type = SnmpAdminString
_CfprApComputeBladeDiscPolicyIntId_Object = MibTableColumn
cfprApComputeBladeDiscPolicyIntId = _CfprApComputeBladeDiscPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 6),
    _CfprApComputeBladeDiscPolicyIntId_Type()
)
cfprApComputeBladeDiscPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyIntId.setDescription("Cisco Firepower compute:BladeDiscPolicy:intId managed object property")
_CfprApComputeBladeDiscPolicyName_Type = SnmpAdminString
_CfprApComputeBladeDiscPolicyName_Object = MibTableColumn
cfprApComputeBladeDiscPolicyName = _CfprApComputeBladeDiscPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 7),
    _CfprApComputeBladeDiscPolicyName_Type()
)
cfprApComputeBladeDiscPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyName.setDescription("Cisco Firepower compute:BladeDiscPolicy:name managed object property")
_CfprApComputeBladeDiscPolicyPolicyLevel_Type = Gauge32
_CfprApComputeBladeDiscPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeBladeDiscPolicyPolicyLevel = _CfprApComputeBladeDiscPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 8),
    _CfprApComputeBladeDiscPolicyPolicyLevel_Type()
)
cfprApComputeBladeDiscPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyPolicyLevel.setDescription("Cisco Firepower compute:BladeDiscPolicy:policyLevel managed object property")
_CfprApComputeBladeDiscPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeBladeDiscPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeBladeDiscPolicyPolicyOwner = _CfprApComputeBladeDiscPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 9),
    _CfprApComputeBladeDiscPolicyPolicyOwner_Type()
)
cfprApComputeBladeDiscPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyPolicyOwner.setDescription("Cisco Firepower compute:BladeDiscPolicy:policyOwner managed object property")
_CfprApComputeBladeDiscPolicyQualifier_Type = SnmpAdminString
_CfprApComputeBladeDiscPolicyQualifier_Object = MibTableColumn
cfprApComputeBladeDiscPolicyQualifier = _CfprApComputeBladeDiscPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 10),
    _CfprApComputeBladeDiscPolicyQualifier_Type()
)
cfprApComputeBladeDiscPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyQualifier.setDescription("Cisco Firepower compute:BladeDiscPolicy:qualifier managed object property")
_CfprApComputeBladeDiscPolicyScrubPolicyName_Type = SnmpAdminString
_CfprApComputeBladeDiscPolicyScrubPolicyName_Object = MibTableColumn
cfprApComputeBladeDiscPolicyScrubPolicyName = _CfprApComputeBladeDiscPolicyScrubPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 3, 1, 11),
    _CfprApComputeBladeDiscPolicyScrubPolicyName_Type()
)
cfprApComputeBladeDiscPolicyScrubPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyScrubPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeDiscPolicyScrubPolicyName.setDescription("Cisco Firepower compute:BladeDiscPolicy:scrubPolicyName managed object property")
_CfprApComputeBladeFsmTable_Object = MibTable
cfprApComputeBladeFsmTable = _CfprApComputeBladeFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4)
)
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTable.setDescription("Cisco Firepower compute:BladeFsm managed object table")
_CfprApComputeBladeFsmEntry_Object = MibTableRow
cfprApComputeBladeFsmEntry = _CfprApComputeBladeFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1)
)
cfprApComputeBladeFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBladeFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmEntry.setDescription("Entry for the cfprApComputeBladeFsmTable table.")
_CfprApComputeBladeFsmInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBladeFsmInstanceId_Object = MibTableColumn
cfprApComputeBladeFsmInstanceId = _CfprApComputeBladeFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 1),
    _CfprApComputeBladeFsmInstanceId_Type()
)
cfprApComputeBladeFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBladeFsmDn_Type = CfprApManagedObjectDn
_CfprApComputeBladeFsmDn_Object = MibTableColumn
cfprApComputeBladeFsmDn = _CfprApComputeBladeFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 2),
    _CfprApComputeBladeFsmDn_Type()
)
cfprApComputeBladeFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmDn.setDescription("Cisco Firepower compute:BladeFsm:dn managed object property")
_CfprApComputeBladeFsmRn_Type = SnmpAdminString
_CfprApComputeBladeFsmRn_Object = MibTableColumn
cfprApComputeBladeFsmRn = _CfprApComputeBladeFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 3),
    _CfprApComputeBladeFsmRn_Type()
)
cfprApComputeBladeFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRn.setDescription("Cisco Firepower compute:BladeFsm:rn managed object property")
_CfprApComputeBladeFsmCompletionTime_Type = DateAndTime
_CfprApComputeBladeFsmCompletionTime_Object = MibTableColumn
cfprApComputeBladeFsmCompletionTime = _CfprApComputeBladeFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 4),
    _CfprApComputeBladeFsmCompletionTime_Type()
)
cfprApComputeBladeFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmCompletionTime.setDescription("Cisco Firepower compute:BladeFsm:completionTime managed object property")
_CfprApComputeBladeFsmCurrentFsm_Type = CfprApComputeBladeFsmCurrentFsm
_CfprApComputeBladeFsmCurrentFsm_Object = MibTableColumn
cfprApComputeBladeFsmCurrentFsm = _CfprApComputeBladeFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 5),
    _CfprApComputeBladeFsmCurrentFsm_Type()
)
cfprApComputeBladeFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmCurrentFsm.setDescription("Cisco Firepower compute:BladeFsm:currentFsm managed object property")
_CfprApComputeBladeFsmDescrData_Type = SnmpAdminString
_CfprApComputeBladeFsmDescrData_Object = MibTableColumn
cfprApComputeBladeFsmDescrData = _CfprApComputeBladeFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 6),
    _CfprApComputeBladeFsmDescrData_Type()
)
cfprApComputeBladeFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmDescrData.setDescription("Cisco Firepower compute:BladeFsm:descr managed object property")
_CfprApComputeBladeFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputeBladeFsmFsmStatus_Object = MibTableColumn
cfprApComputeBladeFsmFsmStatus = _CfprApComputeBladeFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 7),
    _CfprApComputeBladeFsmFsmStatus_Type()
)
cfprApComputeBladeFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmFsmStatus.setDescription("Cisco Firepower compute:BladeFsm:fsmStatus managed object property")
_CfprApComputeBladeFsmProgress_Type = Gauge32
_CfprApComputeBladeFsmProgress_Object = MibTableColumn
cfprApComputeBladeFsmProgress = _CfprApComputeBladeFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 8),
    _CfprApComputeBladeFsmProgress_Type()
)
cfprApComputeBladeFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmProgress.setDescription("Cisco Firepower compute:BladeFsm:progress managed object property")
_CfprApComputeBladeFsmRmtErrCode_Type = Gauge32
_CfprApComputeBladeFsmRmtErrCode_Object = MibTableColumn
cfprApComputeBladeFsmRmtErrCode = _CfprApComputeBladeFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 9),
    _CfprApComputeBladeFsmRmtErrCode_Type()
)
cfprApComputeBladeFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtErrCode.setDescription("Cisco Firepower compute:BladeFsm:rmtErrCode managed object property")
_CfprApComputeBladeFsmRmtErrDescr_Type = SnmpAdminString
_CfprApComputeBladeFsmRmtErrDescr_Object = MibTableColumn
cfprApComputeBladeFsmRmtErrDescr = _CfprApComputeBladeFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 10),
    _CfprApComputeBladeFsmRmtErrDescr_Type()
)
cfprApComputeBladeFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtErrDescr.setDescription("Cisco Firepower compute:BladeFsm:rmtErrDescr managed object property")
_CfprApComputeBladeFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApComputeBladeFsmRmtRslt_Object = MibTableColumn
cfprApComputeBladeFsmRmtRslt = _CfprApComputeBladeFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 4, 1, 11),
    _CfprApComputeBladeFsmRmtRslt_Type()
)
cfprApComputeBladeFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmRmtRslt.setDescription("Cisco Firepower compute:BladeFsm:rmtRslt managed object property")
_CfprApComputeBladeFsmStageTable_Object = MibTable
cfprApComputeBladeFsmStageTable = _CfprApComputeBladeFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5)
)
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageTable.setDescription("Cisco Firepower compute:BladeFsmStage managed object table")
_CfprApComputeBladeFsmStageEntry_Object = MibTableRow
cfprApComputeBladeFsmStageEntry = _CfprApComputeBladeFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1)
)
cfprApComputeBladeFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBladeFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageEntry.setDescription("Entry for the cfprApComputeBladeFsmStageTable table.")
_CfprApComputeBladeFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBladeFsmStageInstanceId_Object = MibTableColumn
cfprApComputeBladeFsmStageInstanceId = _CfprApComputeBladeFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 1),
    _CfprApComputeBladeFsmStageInstanceId_Type()
)
cfprApComputeBladeFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBladeFsmStageDn_Type = CfprApManagedObjectDn
_CfprApComputeBladeFsmStageDn_Object = MibTableColumn
cfprApComputeBladeFsmStageDn = _CfprApComputeBladeFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 2),
    _CfprApComputeBladeFsmStageDn_Type()
)
cfprApComputeBladeFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageDn.setDescription("Cisco Firepower compute:BladeFsmStage:dn managed object property")
_CfprApComputeBladeFsmStageRn_Type = SnmpAdminString
_CfprApComputeBladeFsmStageRn_Object = MibTableColumn
cfprApComputeBladeFsmStageRn = _CfprApComputeBladeFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 3),
    _CfprApComputeBladeFsmStageRn_Type()
)
cfprApComputeBladeFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageRn.setDescription("Cisco Firepower compute:BladeFsmStage:rn managed object property")
_CfprApComputeBladeFsmStageDescrData_Type = SnmpAdminString
_CfprApComputeBladeFsmStageDescrData_Object = MibTableColumn
cfprApComputeBladeFsmStageDescrData = _CfprApComputeBladeFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 4),
    _CfprApComputeBladeFsmStageDescrData_Type()
)
cfprApComputeBladeFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageDescrData.setDescription("Cisco Firepower compute:BladeFsmStage:descr managed object property")
_CfprApComputeBladeFsmStageLastUpdateTime_Type = DateAndTime
_CfprApComputeBladeFsmStageLastUpdateTime_Object = MibTableColumn
cfprApComputeBladeFsmStageLastUpdateTime = _CfprApComputeBladeFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 5),
    _CfprApComputeBladeFsmStageLastUpdateTime_Type()
)
cfprApComputeBladeFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageLastUpdateTime.setDescription("Cisco Firepower compute:BladeFsmStage:lastUpdateTime managed object property")
_CfprApComputeBladeFsmStageName_Type = CfprApComputeBladeFsmStageName
_CfprApComputeBladeFsmStageName_Object = MibTableColumn
cfprApComputeBladeFsmStageName = _CfprApComputeBladeFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 6),
    _CfprApComputeBladeFsmStageName_Type()
)
cfprApComputeBladeFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageName.setDescription("Cisco Firepower compute:BladeFsmStage:name managed object property")
_CfprApComputeBladeFsmStageOrder_Type = Gauge32
_CfprApComputeBladeFsmStageOrder_Object = MibTableColumn
cfprApComputeBladeFsmStageOrder = _CfprApComputeBladeFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 7),
    _CfprApComputeBladeFsmStageOrder_Type()
)
cfprApComputeBladeFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageOrder.setDescription("Cisco Firepower compute:BladeFsmStage:order managed object property")
_CfprApComputeBladeFsmStageRetry_Type = Gauge32
_CfprApComputeBladeFsmStageRetry_Object = MibTableColumn
cfprApComputeBladeFsmStageRetry = _CfprApComputeBladeFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 8),
    _CfprApComputeBladeFsmStageRetry_Type()
)
cfprApComputeBladeFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageRetry.setDescription("Cisco Firepower compute:BladeFsmStage:retry managed object property")
_CfprApComputeBladeFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputeBladeFsmStageStageStatus_Object = MibTableColumn
cfprApComputeBladeFsmStageStageStatus = _CfprApComputeBladeFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 5, 1, 9),
    _CfprApComputeBladeFsmStageStageStatus_Type()
)
cfprApComputeBladeFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmStageStageStatus.setDescription("Cisco Firepower compute:BladeFsmStage:stageStatus managed object property")
_CfprApComputeBladeFsmTaskTable_Object = MibTable
cfprApComputeBladeFsmTaskTable = _CfprApComputeBladeFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6)
)
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskTable.setDescription("Cisco Firepower compute:BladeFsmTask managed object table")
_CfprApComputeBladeFsmTaskEntry_Object = MibTableRow
cfprApComputeBladeFsmTaskEntry = _CfprApComputeBladeFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1)
)
cfprApComputeBladeFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBladeFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskEntry.setDescription("Entry for the cfprApComputeBladeFsmTaskTable table.")
_CfprApComputeBladeFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBladeFsmTaskInstanceId_Object = MibTableColumn
cfprApComputeBladeFsmTaskInstanceId = _CfprApComputeBladeFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1, 1),
    _CfprApComputeBladeFsmTaskInstanceId_Type()
)
cfprApComputeBladeFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBladeFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApComputeBladeFsmTaskDn_Object = MibTableColumn
cfprApComputeBladeFsmTaskDn = _CfprApComputeBladeFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1, 2),
    _CfprApComputeBladeFsmTaskDn_Type()
)
cfprApComputeBladeFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskDn.setDescription("Cisco Firepower compute:BladeFsmTask:dn managed object property")
_CfprApComputeBladeFsmTaskRn_Type = SnmpAdminString
_CfprApComputeBladeFsmTaskRn_Object = MibTableColumn
cfprApComputeBladeFsmTaskRn = _CfprApComputeBladeFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1, 3),
    _CfprApComputeBladeFsmTaskRn_Type()
)
cfprApComputeBladeFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskRn.setDescription("Cisco Firepower compute:BladeFsmTask:rn managed object property")
_CfprApComputeBladeFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApComputeBladeFsmTaskCompletion_Object = MibTableColumn
cfprApComputeBladeFsmTaskCompletion = _CfprApComputeBladeFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1, 4),
    _CfprApComputeBladeFsmTaskCompletion_Type()
)
cfprApComputeBladeFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskCompletion.setDescription("Cisco Firepower compute:BladeFsmTask:completion managed object property")
_CfprApComputeBladeFsmTaskFlags_Type = CfprApComputeBladeFsmTaskFlags
_CfprApComputeBladeFsmTaskFlags_Object = MibTableColumn
cfprApComputeBladeFsmTaskFlags = _CfprApComputeBladeFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1, 5),
    _CfprApComputeBladeFsmTaskFlags_Type()
)
cfprApComputeBladeFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskFlags.setDescription("Cisco Firepower compute:BladeFsmTask:flags managed object property")
_CfprApComputeBladeFsmTaskItem_Type = CfprApComputeBladeFsmTaskItem
_CfprApComputeBladeFsmTaskItem_Object = MibTableColumn
cfprApComputeBladeFsmTaskItem = _CfprApComputeBladeFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1, 6),
    _CfprApComputeBladeFsmTaskItem_Type()
)
cfprApComputeBladeFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskItem.setDescription("Cisco Firepower compute:BladeFsmTask:item managed object property")
_CfprApComputeBladeFsmTaskSeqId_Type = Gauge32
_CfprApComputeBladeFsmTaskSeqId_Object = MibTableColumn
cfprApComputeBladeFsmTaskSeqId = _CfprApComputeBladeFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 6, 1, 7),
    _CfprApComputeBladeFsmTaskSeqId_Type()
)
cfprApComputeBladeFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeFsmTaskSeqId.setDescription("Cisco Firepower compute:BladeFsmTask:seqId managed object property")
_CfprApComputeBladeInheritPolicyTable_Object = MibTable
cfprApComputeBladeInheritPolicyTable = _CfprApComputeBladeInheritPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7)
)
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyTable.setDescription("Cisco Firepower compute:BladeInheritPolicy managed object table")
_CfprApComputeBladeInheritPolicyEntry_Object = MibTableRow
cfprApComputeBladeInheritPolicyEntry = _CfprApComputeBladeInheritPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1)
)
cfprApComputeBladeInheritPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBladeInheritPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyEntry.setDescription("Entry for the cfprApComputeBladeInheritPolicyTable table.")
_CfprApComputeBladeInheritPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBladeInheritPolicyInstanceId_Object = MibTableColumn
cfprApComputeBladeInheritPolicyInstanceId = _CfprApComputeBladeInheritPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 1),
    _CfprApComputeBladeInheritPolicyInstanceId_Type()
)
cfprApComputeBladeInheritPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBladeInheritPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeBladeInheritPolicyDn_Object = MibTableColumn
cfprApComputeBladeInheritPolicyDn = _CfprApComputeBladeInheritPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 2),
    _CfprApComputeBladeInheritPolicyDn_Type()
)
cfprApComputeBladeInheritPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyDn.setDescription("Cisco Firepower compute:BladeInheritPolicy:dn managed object property")
_CfprApComputeBladeInheritPolicyRn_Type = SnmpAdminString
_CfprApComputeBladeInheritPolicyRn_Object = MibTableColumn
cfprApComputeBladeInheritPolicyRn = _CfprApComputeBladeInheritPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 3),
    _CfprApComputeBladeInheritPolicyRn_Type()
)
cfprApComputeBladeInheritPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyRn.setDescription("Cisco Firepower compute:BladeInheritPolicy:rn managed object property")
_CfprApComputeBladeInheritPolicyDescr_Type = SnmpAdminString
_CfprApComputeBladeInheritPolicyDescr_Object = MibTableColumn
cfprApComputeBladeInheritPolicyDescr = _CfprApComputeBladeInheritPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 4),
    _CfprApComputeBladeInheritPolicyDescr_Type()
)
cfprApComputeBladeInheritPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyDescr.setDescription("Cisco Firepower compute:BladeInheritPolicy:descr managed object property")
_CfprApComputeBladeInheritPolicyDstDn_Type = SnmpAdminString
_CfprApComputeBladeInheritPolicyDstDn_Object = MibTableColumn
cfprApComputeBladeInheritPolicyDstDn = _CfprApComputeBladeInheritPolicyDstDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 5),
    _CfprApComputeBladeInheritPolicyDstDn_Type()
)
cfprApComputeBladeInheritPolicyDstDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyDstDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyDstDn.setDescription("Cisco Firepower compute:BladeInheritPolicy:dstDn managed object property")
_CfprApComputeBladeInheritPolicyIntId_Type = SnmpAdminString
_CfprApComputeBladeInheritPolicyIntId_Object = MibTableColumn
cfprApComputeBladeInheritPolicyIntId = _CfprApComputeBladeInheritPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 6),
    _CfprApComputeBladeInheritPolicyIntId_Type()
)
cfprApComputeBladeInheritPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyIntId.setDescription("Cisco Firepower compute:BladeInheritPolicy:intId managed object property")
_CfprApComputeBladeInheritPolicyName_Type = SnmpAdminString
_CfprApComputeBladeInheritPolicyName_Object = MibTableColumn
cfprApComputeBladeInheritPolicyName = _CfprApComputeBladeInheritPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 7),
    _CfprApComputeBladeInheritPolicyName_Type()
)
cfprApComputeBladeInheritPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyName.setDescription("Cisco Firepower compute:BladeInheritPolicy:name managed object property")
_CfprApComputeBladeInheritPolicyPolicyLevel_Type = Gauge32
_CfprApComputeBladeInheritPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeBladeInheritPolicyPolicyLevel = _CfprApComputeBladeInheritPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 8),
    _CfprApComputeBladeInheritPolicyPolicyLevel_Type()
)
cfprApComputeBladeInheritPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyPolicyLevel.setDescription("Cisco Firepower compute:BladeInheritPolicy:policyLevel managed object property")
_CfprApComputeBladeInheritPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeBladeInheritPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeBladeInheritPolicyPolicyOwner = _CfprApComputeBladeInheritPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 9),
    _CfprApComputeBladeInheritPolicyPolicyOwner_Type()
)
cfprApComputeBladeInheritPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyPolicyOwner.setDescription("Cisco Firepower compute:BladeInheritPolicy:policyOwner managed object property")
_CfprApComputeBladeInheritPolicyQualifier_Type = SnmpAdminString
_CfprApComputeBladeInheritPolicyQualifier_Object = MibTableColumn
cfprApComputeBladeInheritPolicyQualifier = _CfprApComputeBladeInheritPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 7, 1, 10),
    _CfprApComputeBladeInheritPolicyQualifier_Type()
)
cfprApComputeBladeInheritPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBladeInheritPolicyQualifier.setDescription("Cisco Firepower compute:BladeInheritPolicy:qualifier managed object property")
_CfprApComputeBoardTable_Object = MibTable
cfprApComputeBoardTable = _CfprApComputeBoardTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8)
)
if mibBuilder.loadTexts:
    cfprApComputeBoardTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardTable.setDescription("Cisco Firepower compute:Board managed object table")
_CfprApComputeBoardEntry_Object = MibTableRow
cfprApComputeBoardEntry = _CfprApComputeBoardEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1)
)
cfprApComputeBoardEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBoardInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBoardEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardEntry.setDescription("Entry for the cfprApComputeBoardTable table.")
_CfprApComputeBoardInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBoardInstanceId_Object = MibTableColumn
cfprApComputeBoardInstanceId = _CfprApComputeBoardInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 1),
    _CfprApComputeBoardInstanceId_Type()
)
cfprApComputeBoardInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBoardInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBoardDn_Type = CfprApManagedObjectDn
_CfprApComputeBoardDn_Object = MibTableColumn
cfprApComputeBoardDn = _CfprApComputeBoardDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 2),
    _CfprApComputeBoardDn_Type()
)
cfprApComputeBoardDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardDn.setDescription("Cisco Firepower compute:Board:dn managed object property")
_CfprApComputeBoardRn_Type = SnmpAdminString
_CfprApComputeBoardRn_Object = MibTableColumn
cfprApComputeBoardRn = _CfprApComputeBoardRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 3),
    _CfprApComputeBoardRn_Type()
)
cfprApComputeBoardRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardRn.setDescription("Cisco Firepower compute:Board:rn managed object property")
_CfprApComputeBoardCmosVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardCmosVoltage_Object = MibTableColumn
cfprApComputeBoardCmosVoltage = _CfprApComputeBoardCmosVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 4),
    _CfprApComputeBoardCmosVoltage_Type()
)
cfprApComputeBoardCmosVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardCmosVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardCmosVoltage.setDescription("Cisco Firepower compute:Board:cmosVoltage managed object property")
_CfprApComputeBoardCpuType_Type = CfprApEquipmentCpuType
_CfprApComputeBoardCpuType_Object = MibTableColumn
cfprApComputeBoardCpuType = _CfprApComputeBoardCpuType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 5),
    _CfprApComputeBoardCpuType_Type()
)
cfprApComputeBoardCpuType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardCpuType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardCpuType.setDescription("Cisco Firepower compute:Board:cpuType managed object property")
_CfprApComputeBoardFaultQualifier_Type = SnmpAdminString
_CfprApComputeBoardFaultQualifier_Object = MibTableColumn
cfprApComputeBoardFaultQualifier = _CfprApComputeBoardFaultQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 6),
    _CfprApComputeBoardFaultQualifier_Type()
)
cfprApComputeBoardFaultQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardFaultQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardFaultQualifier.setDescription("Cisco Firepower compute:Board:faultQualifier managed object property")
_CfprApComputeBoardId_Type = Gauge32
_CfprApComputeBoardId_Object = MibTableColumn
cfprApComputeBoardId = _CfprApComputeBoardId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 7),
    _CfprApComputeBoardId_Type()
)
cfprApComputeBoardId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardId.setDescription("Cisco Firepower compute:Board:id managed object property")
_CfprApComputeBoardLocationDn_Type = SnmpAdminString
_CfprApComputeBoardLocationDn_Object = MibTableColumn
cfprApComputeBoardLocationDn = _CfprApComputeBoardLocationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 8),
    _CfprApComputeBoardLocationDn_Type()
)
cfprApComputeBoardLocationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardLocationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardLocationDn.setDescription("Cisco Firepower compute:Board:locationDn managed object property")
_CfprApComputeBoardModel_Type = SnmpAdminString
_CfprApComputeBoardModel_Object = MibTableColumn
cfprApComputeBoardModel = _CfprApComputeBoardModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 9),
    _CfprApComputeBoardModel_Type()
)
cfprApComputeBoardModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardModel.setDescription("Cisco Firepower compute:Board:model managed object property")
_CfprApComputeBoardOperPower_Type = CfprApEquipmentPowerState
_CfprApComputeBoardOperPower_Object = MibTableColumn
cfprApComputeBoardOperPower = _CfprApComputeBoardOperPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 10),
    _CfprApComputeBoardOperPower_Type()
)
cfprApComputeBoardOperPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperPower.setDescription("Cisco Firepower compute:Board:operPower managed object property")
_CfprApComputeBoardOperQualifierReason_Type = SnmpAdminString
_CfprApComputeBoardOperQualifierReason_Object = MibTableColumn
cfprApComputeBoardOperQualifierReason = _CfprApComputeBoardOperQualifierReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 11),
    _CfprApComputeBoardOperQualifierReason_Type()
)
cfprApComputeBoardOperQualifierReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperQualifierReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperQualifierReason.setDescription("Cisco Firepower compute:Board:operQualifierReason managed object property")
_CfprApComputeBoardOperState_Type = CfprApEquipmentOperability
_CfprApComputeBoardOperState_Object = MibTableColumn
cfprApComputeBoardOperState = _CfprApComputeBoardOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 12),
    _CfprApComputeBoardOperState_Type()
)
cfprApComputeBoardOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperState.setDescription("Cisco Firepower compute:Board:operState managed object property")
_CfprApComputeBoardOperability_Type = CfprApEquipmentOperability
_CfprApComputeBoardOperability_Object = MibTableColumn
cfprApComputeBoardOperability = _CfprApComputeBoardOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 13),
    _CfprApComputeBoardOperability_Type()
)
cfprApComputeBoardOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardOperability.setDescription("Cisco Firepower compute:Board:operability managed object property")
_CfprApComputeBoardPerf_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardPerf_Object = MibTableColumn
cfprApComputeBoardPerf = _CfprApComputeBoardPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 14),
    _CfprApComputeBoardPerf_Type()
)
cfprApComputeBoardPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardPerf.setDescription("Cisco Firepower compute:Board:perf managed object property")
_CfprApComputeBoardPower_Type = CfprApComputeABoardPower
_CfprApComputeBoardPower_Object = MibTableColumn
cfprApComputeBoardPower = _CfprApComputeBoardPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 15),
    _CfprApComputeBoardPower_Type()
)
cfprApComputeBoardPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardPower.setDescription("Cisco Firepower compute:Board:power managed object property")
_CfprApComputeBoardPowerUsage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardPowerUsage_Object = MibTableColumn
cfprApComputeBoardPowerUsage = _CfprApComputeBoardPowerUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 16),
    _CfprApComputeBoardPowerUsage_Type()
)
cfprApComputeBoardPowerUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardPowerUsage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardPowerUsage.setDescription("Cisco Firepower compute:Board:powerUsage managed object property")
_CfprApComputeBoardPresence_Type = CfprApEquipmentPresence
_CfprApComputeBoardPresence_Object = MibTableColumn
cfprApComputeBoardPresence = _CfprApComputeBoardPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 17),
    _CfprApComputeBoardPresence_Type()
)
cfprApComputeBoardPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardPresence.setDescription("Cisco Firepower compute:Board:presence managed object property")
_CfprApComputeBoardRevision_Type = SnmpAdminString
_CfprApComputeBoardRevision_Object = MibTableColumn
cfprApComputeBoardRevision = _CfprApComputeBoardRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 18),
    _CfprApComputeBoardRevision_Type()
)
cfprApComputeBoardRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardRevision.setDescription("Cisco Firepower compute:Board:revision managed object property")
_CfprApComputeBoardSerial_Type = SnmpAdminString
_CfprApComputeBoardSerial_Object = MibTableColumn
cfprApComputeBoardSerial = _CfprApComputeBoardSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 19),
    _CfprApComputeBoardSerial_Type()
)
cfprApComputeBoardSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardSerial.setDescription("Cisco Firepower compute:Board:serial managed object property")
_CfprApComputeBoardThermal_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardThermal_Object = MibTableColumn
cfprApComputeBoardThermal = _CfprApComputeBoardThermal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 20),
    _CfprApComputeBoardThermal_Type()
)
cfprApComputeBoardThermal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardThermal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardThermal.setDescription("Cisco Firepower compute:Board:thermal managed object property")
_CfprApComputeBoardVendor_Type = SnmpAdminString
_CfprApComputeBoardVendor_Object = MibTableColumn
cfprApComputeBoardVendor = _CfprApComputeBoardVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 21),
    _CfprApComputeBoardVendor_Type()
)
cfprApComputeBoardVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardVendor.setDescription("Cisco Firepower compute:Board:vendor managed object property")
_CfprApComputeBoardVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardVoltage_Object = MibTableColumn
cfprApComputeBoardVoltage = _CfprApComputeBoardVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 8, 1, 22),
    _CfprApComputeBoardVoltage_Type()
)
cfprApComputeBoardVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardVoltage.setDescription("Cisco Firepower compute:Board:voltage managed object property")
_CfprApComputeBoardConnectorTable_Object = MibTable
cfprApComputeBoardConnectorTable = _CfprApComputeBoardConnectorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9)
)
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorTable.setDescription("Cisco Firepower compute:BoardConnector managed object table")
_CfprApComputeBoardConnectorEntry_Object = MibTableRow
cfprApComputeBoardConnectorEntry = _CfprApComputeBoardConnectorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9, 1)
)
cfprApComputeBoardConnectorEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBoardConnectorInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorEntry.setDescription("Entry for the cfprApComputeBoardConnectorTable table.")
_CfprApComputeBoardConnectorInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBoardConnectorInstanceId_Object = MibTableColumn
cfprApComputeBoardConnectorInstanceId = _CfprApComputeBoardConnectorInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9, 1, 1),
    _CfprApComputeBoardConnectorInstanceId_Type()
)
cfprApComputeBoardConnectorInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBoardConnectorDn_Type = CfprApManagedObjectDn
_CfprApComputeBoardConnectorDn_Object = MibTableColumn
cfprApComputeBoardConnectorDn = _CfprApComputeBoardConnectorDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9, 1, 2),
    _CfprApComputeBoardConnectorDn_Type()
)
cfprApComputeBoardConnectorDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorDn.setDescription("Cisco Firepower compute:BoardConnector:dn managed object property")
_CfprApComputeBoardConnectorRn_Type = SnmpAdminString
_CfprApComputeBoardConnectorRn_Object = MibTableColumn
cfprApComputeBoardConnectorRn = _CfprApComputeBoardConnectorRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9, 1, 3),
    _CfprApComputeBoardConnectorRn_Type()
)
cfprApComputeBoardConnectorRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorRn.setDescription("Cisco Firepower compute:BoardConnector:rn managed object property")
_CfprApComputeBoardConnectorBoardConnectorType_Type = CfprApEquipmentBoardConnectorType
_CfprApComputeBoardConnectorBoardConnectorType_Object = MibTableColumn
cfprApComputeBoardConnectorBoardConnectorType = _CfprApComputeBoardConnectorBoardConnectorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9, 1, 4),
    _CfprApComputeBoardConnectorBoardConnectorType_Type()
)
cfprApComputeBoardConnectorBoardConnectorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorBoardConnectorType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorBoardConnectorType.setDescription("Cisco Firepower compute:BoardConnector:boardConnectorType managed object property")
_CfprApComputeBoardConnectorMasterSlotId_Type = Gauge32
_CfprApComputeBoardConnectorMasterSlotId_Object = MibTableColumn
cfprApComputeBoardConnectorMasterSlotId = _CfprApComputeBoardConnectorMasterSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9, 1, 5),
    _CfprApComputeBoardConnectorMasterSlotId_Type()
)
cfprApComputeBoardConnectorMasterSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorMasterSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorMasterSlotId.setDescription("Cisco Firepower compute:BoardConnector:masterSlotId managed object property")
_CfprApComputeBoardConnectorSlaveSlotId_Type = Gauge32
_CfprApComputeBoardConnectorSlaveSlotId_Object = MibTableColumn
cfprApComputeBoardConnectorSlaveSlotId = _CfprApComputeBoardConnectorSlaveSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 9, 1, 6),
    _CfprApComputeBoardConnectorSlaveSlotId_Type()
)
cfprApComputeBoardConnectorSlaveSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorSlaveSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardConnectorSlaveSlotId.setDescription("Cisco Firepower compute:BoardConnector:slaveSlotId managed object property")
_CfprApComputeBoardControllerTable_Object = MibTable
cfprApComputeBoardControllerTable = _CfprApComputeBoardControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10)
)
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerTable.setDescription("Cisco Firepower compute:BoardController managed object table")
_CfprApComputeBoardControllerEntry_Object = MibTableRow
cfprApComputeBoardControllerEntry = _CfprApComputeBoardControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1)
)
cfprApComputeBoardControllerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeBoardControllerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerEntry.setDescription("Entry for the cfprApComputeBoardControllerTable table.")
_CfprApComputeBoardControllerInstanceId_Type = CfprApManagedObjectId
_CfprApComputeBoardControllerInstanceId_Object = MibTableColumn
cfprApComputeBoardControllerInstanceId = _CfprApComputeBoardControllerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 1),
    _CfprApComputeBoardControllerInstanceId_Type()
)
cfprApComputeBoardControllerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeBoardControllerDn_Type = CfprApManagedObjectDn
_CfprApComputeBoardControllerDn_Object = MibTableColumn
cfprApComputeBoardControllerDn = _CfprApComputeBoardControllerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 2),
    _CfprApComputeBoardControllerDn_Type()
)
cfprApComputeBoardControllerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerDn.setDescription("Cisco Firepower compute:BoardController:dn managed object property")
_CfprApComputeBoardControllerRn_Type = SnmpAdminString
_CfprApComputeBoardControllerRn_Object = MibTableColumn
cfprApComputeBoardControllerRn = _CfprApComputeBoardControllerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 3),
    _CfprApComputeBoardControllerRn_Type()
)
cfprApComputeBoardControllerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerRn.setDescription("Cisco Firepower compute:BoardController:rn managed object property")
_CfprApComputeBoardControllerId_Type = Gauge32
_CfprApComputeBoardControllerId_Object = MibTableColumn
cfprApComputeBoardControllerId = _CfprApComputeBoardControllerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 4),
    _CfprApComputeBoardControllerId_Type()
)
cfprApComputeBoardControllerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerId.setDescription("Cisco Firepower compute:BoardController:id managed object property")
_CfprApComputeBoardControllerLocationDn_Type = SnmpAdminString
_CfprApComputeBoardControllerLocationDn_Object = MibTableColumn
cfprApComputeBoardControllerLocationDn = _CfprApComputeBoardControllerLocationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 5),
    _CfprApComputeBoardControllerLocationDn_Type()
)
cfprApComputeBoardControllerLocationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerLocationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerLocationDn.setDescription("Cisco Firepower compute:BoardController:locationDn managed object property")
_CfprApComputeBoardControllerModel_Type = SnmpAdminString
_CfprApComputeBoardControllerModel_Object = MibTableColumn
cfprApComputeBoardControllerModel = _CfprApComputeBoardControllerModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 6),
    _CfprApComputeBoardControllerModel_Type()
)
cfprApComputeBoardControllerModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerModel.setDescription("Cisco Firepower compute:BoardController:model managed object property")
_CfprApComputeBoardControllerOperQualifierReason_Type = SnmpAdminString
_CfprApComputeBoardControllerOperQualifierReason_Object = MibTableColumn
cfprApComputeBoardControllerOperQualifierReason = _CfprApComputeBoardControllerOperQualifierReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 7),
    _CfprApComputeBoardControllerOperQualifierReason_Type()
)
cfprApComputeBoardControllerOperQualifierReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerOperQualifierReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerOperQualifierReason.setDescription("Cisco Firepower compute:BoardController:operQualifierReason managed object property")
_CfprApComputeBoardControllerOperState_Type = CfprApEquipmentOperability
_CfprApComputeBoardControllerOperState_Object = MibTableColumn
cfprApComputeBoardControllerOperState = _CfprApComputeBoardControllerOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 8),
    _CfprApComputeBoardControllerOperState_Type()
)
cfprApComputeBoardControllerOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerOperState.setDescription("Cisco Firepower compute:BoardController:operState managed object property")
_CfprApComputeBoardControllerOperability_Type = CfprApEquipmentOperability
_CfprApComputeBoardControllerOperability_Object = MibTableColumn
cfprApComputeBoardControllerOperability = _CfprApComputeBoardControllerOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 9),
    _CfprApComputeBoardControllerOperability_Type()
)
cfprApComputeBoardControllerOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerOperability.setDescription("Cisco Firepower compute:BoardController:operability managed object property")
_CfprApComputeBoardControllerPerf_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardControllerPerf_Object = MibTableColumn
cfprApComputeBoardControllerPerf = _CfprApComputeBoardControllerPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 10),
    _CfprApComputeBoardControllerPerf_Type()
)
cfprApComputeBoardControllerPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerPerf.setDescription("Cisco Firepower compute:BoardController:perf managed object property")
_CfprApComputeBoardControllerPower_Type = CfprApEquipmentPowerState
_CfprApComputeBoardControllerPower_Object = MibTableColumn
cfprApComputeBoardControllerPower = _CfprApComputeBoardControllerPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 11),
    _CfprApComputeBoardControllerPower_Type()
)
cfprApComputeBoardControllerPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerPower.setDescription("Cisco Firepower compute:BoardController:power managed object property")
_CfprApComputeBoardControllerPresence_Type = CfprApEquipmentPresence
_CfprApComputeBoardControllerPresence_Object = MibTableColumn
cfprApComputeBoardControllerPresence = _CfprApComputeBoardControllerPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 12),
    _CfprApComputeBoardControllerPresence_Type()
)
cfprApComputeBoardControllerPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerPresence.setDescription("Cisco Firepower compute:BoardController:presence managed object property")
_CfprApComputeBoardControllerRevision_Type = SnmpAdminString
_CfprApComputeBoardControllerRevision_Object = MibTableColumn
cfprApComputeBoardControllerRevision = _CfprApComputeBoardControllerRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 13),
    _CfprApComputeBoardControllerRevision_Type()
)
cfprApComputeBoardControllerRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerRevision.setDescription("Cisco Firepower compute:BoardController:revision managed object property")
_CfprApComputeBoardControllerSerial_Type = SnmpAdminString
_CfprApComputeBoardControllerSerial_Object = MibTableColumn
cfprApComputeBoardControllerSerial = _CfprApComputeBoardControllerSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 14),
    _CfprApComputeBoardControllerSerial_Type()
)
cfprApComputeBoardControllerSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerSerial.setDescription("Cisco Firepower compute:BoardController:serial managed object property")
_CfprApComputeBoardControllerThermal_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardControllerThermal_Object = MibTableColumn
cfprApComputeBoardControllerThermal = _CfprApComputeBoardControllerThermal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 15),
    _CfprApComputeBoardControllerThermal_Type()
)
cfprApComputeBoardControllerThermal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerThermal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerThermal.setDescription("Cisco Firepower compute:BoardController:thermal managed object property")
_CfprApComputeBoardControllerVendor_Type = SnmpAdminString
_CfprApComputeBoardControllerVendor_Object = MibTableColumn
cfprApComputeBoardControllerVendor = _CfprApComputeBoardControllerVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 16),
    _CfprApComputeBoardControllerVendor_Type()
)
cfprApComputeBoardControllerVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerVendor.setDescription("Cisco Firepower compute:BoardController:vendor managed object property")
_CfprApComputeBoardControllerVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeBoardControllerVoltage_Object = MibTableColumn
cfprApComputeBoardControllerVoltage = _CfprApComputeBoardControllerVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 10, 1, 17),
    _CfprApComputeBoardControllerVoltage_Type()
)
cfprApComputeBoardControllerVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeBoardControllerVoltage.setDescription("Cisco Firepower compute:BoardController:voltage managed object property")
_CfprApComputeChassisConnPolicyTable_Object = MibTable
cfprApComputeChassisConnPolicyTable = _CfprApComputeChassisConnPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11)
)
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyTable.setDescription("Cisco Firepower compute:ChassisConnPolicy managed object table")
_CfprApComputeChassisConnPolicyEntry_Object = MibTableRow
cfprApComputeChassisConnPolicyEntry = _CfprApComputeChassisConnPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1)
)
cfprApComputeChassisConnPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeChassisConnPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyEntry.setDescription("Entry for the cfprApComputeChassisConnPolicyTable table.")
_CfprApComputeChassisConnPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeChassisConnPolicyInstanceId_Object = MibTableColumn
cfprApComputeChassisConnPolicyInstanceId = _CfprApComputeChassisConnPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 1),
    _CfprApComputeChassisConnPolicyInstanceId_Type()
)
cfprApComputeChassisConnPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeChassisConnPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeChassisConnPolicyDn_Object = MibTableColumn
cfprApComputeChassisConnPolicyDn = _CfprApComputeChassisConnPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 2),
    _CfprApComputeChassisConnPolicyDn_Type()
)
cfprApComputeChassisConnPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyDn.setDescription("Cisco Firepower compute:ChassisConnPolicy:dn managed object property")
_CfprApComputeChassisConnPolicyRn_Type = SnmpAdminString
_CfprApComputeChassisConnPolicyRn_Object = MibTableColumn
cfprApComputeChassisConnPolicyRn = _CfprApComputeChassisConnPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 3),
    _CfprApComputeChassisConnPolicyRn_Type()
)
cfprApComputeChassisConnPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyRn.setDescription("Cisco Firepower compute:ChassisConnPolicy:rn managed object property")
_CfprApComputeChassisConnPolicyAdminState_Type = CfprApComputeAdminLinkAggregation
_CfprApComputeChassisConnPolicyAdminState_Object = MibTableColumn
cfprApComputeChassisConnPolicyAdminState = _CfprApComputeChassisConnPolicyAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 4),
    _CfprApComputeChassisConnPolicyAdminState_Type()
)
cfprApComputeChassisConnPolicyAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyAdminState.setDescription("Cisco Firepower compute:ChassisConnPolicy:adminState managed object property")
_CfprApComputeChassisConnPolicyChassisId_Type = CfprApComputeChassisConnPolicyChassisId
_CfprApComputeChassisConnPolicyChassisId_Object = MibTableColumn
cfprApComputeChassisConnPolicyChassisId = _CfprApComputeChassisConnPolicyChassisId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 5),
    _CfprApComputeChassisConnPolicyChassisId_Type()
)
cfprApComputeChassisConnPolicyChassisId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyChassisId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyChassisId.setDescription("Cisco Firepower compute:ChassisConnPolicy:chassisId managed object property")
_CfprApComputeChassisConnPolicyDescr_Type = SnmpAdminString
_CfprApComputeChassisConnPolicyDescr_Object = MibTableColumn
cfprApComputeChassisConnPolicyDescr = _CfprApComputeChassisConnPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 6),
    _CfprApComputeChassisConnPolicyDescr_Type()
)
cfprApComputeChassisConnPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyDescr.setDescription("Cisco Firepower compute:ChassisConnPolicy:descr managed object property")
_CfprApComputeChassisConnPolicyIntId_Type = SnmpAdminString
_CfprApComputeChassisConnPolicyIntId_Object = MibTableColumn
cfprApComputeChassisConnPolicyIntId = _CfprApComputeChassisConnPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 7),
    _CfprApComputeChassisConnPolicyIntId_Type()
)
cfprApComputeChassisConnPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyIntId.setDescription("Cisco Firepower compute:ChassisConnPolicy:intId managed object property")
_CfprApComputeChassisConnPolicyName_Type = SnmpAdminString
_CfprApComputeChassisConnPolicyName_Object = MibTableColumn
cfprApComputeChassisConnPolicyName = _CfprApComputeChassisConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 8),
    _CfprApComputeChassisConnPolicyName_Type()
)
cfprApComputeChassisConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyName.setDescription("Cisco Firepower compute:ChassisConnPolicy:name managed object property")
_CfprApComputeChassisConnPolicyPolicyLevel_Type = Gauge32
_CfprApComputeChassisConnPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeChassisConnPolicyPolicyLevel = _CfprApComputeChassisConnPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 9),
    _CfprApComputeChassisConnPolicyPolicyLevel_Type()
)
cfprApComputeChassisConnPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyPolicyLevel.setDescription("Cisco Firepower compute:ChassisConnPolicy:policyLevel managed object property")
_CfprApComputeChassisConnPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeChassisConnPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeChassisConnPolicyPolicyOwner = _CfprApComputeChassisConnPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 10),
    _CfprApComputeChassisConnPolicyPolicyOwner_Type()
)
cfprApComputeChassisConnPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyPolicyOwner.setDescription("Cisco Firepower compute:ChassisConnPolicy:policyOwner managed object property")
_CfprApComputeChassisConnPolicyQualifier_Type = SnmpAdminString
_CfprApComputeChassisConnPolicyQualifier_Object = MibTableColumn
cfprApComputeChassisConnPolicyQualifier = _CfprApComputeChassisConnPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 11),
    _CfprApComputeChassisConnPolicyQualifier_Type()
)
cfprApComputeChassisConnPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicyQualifier.setDescription("Cisco Firepower compute:ChassisConnPolicy:qualifier managed object property")
_CfprApComputeChassisConnPolicySwitchId_Type = CfprApNetworkSwitchId
_CfprApComputeChassisConnPolicySwitchId_Object = MibTableColumn
cfprApComputeChassisConnPolicySwitchId = _CfprApComputeChassisConnPolicySwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 11, 1, 12),
    _CfprApComputeChassisConnPolicySwitchId_Type()
)
cfprApComputeChassisConnPolicySwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicySwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisConnPolicySwitchId.setDescription("Cisco Firepower compute:ChassisConnPolicy:switchId managed object property")
_CfprApComputeChassisDiscPolicyTable_Object = MibTable
cfprApComputeChassisDiscPolicyTable = _CfprApComputeChassisDiscPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12)
)
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyTable.setDescription("Cisco Firepower compute:ChassisDiscPolicy managed object table")
_CfprApComputeChassisDiscPolicyEntry_Object = MibTableRow
cfprApComputeChassisDiscPolicyEntry = _CfprApComputeChassisDiscPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1)
)
cfprApComputeChassisDiscPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeChassisDiscPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyEntry.setDescription("Entry for the cfprApComputeChassisDiscPolicyTable table.")
_CfprApComputeChassisDiscPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeChassisDiscPolicyInstanceId_Object = MibTableColumn
cfprApComputeChassisDiscPolicyInstanceId = _CfprApComputeChassisDiscPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 1),
    _CfprApComputeChassisDiscPolicyInstanceId_Type()
)
cfprApComputeChassisDiscPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeChassisDiscPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeChassisDiscPolicyDn_Object = MibTableColumn
cfprApComputeChassisDiscPolicyDn = _CfprApComputeChassisDiscPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 2),
    _CfprApComputeChassisDiscPolicyDn_Type()
)
cfprApComputeChassisDiscPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyDn.setDescription("Cisco Firepower compute:ChassisDiscPolicy:dn managed object property")
_CfprApComputeChassisDiscPolicyRn_Type = SnmpAdminString
_CfprApComputeChassisDiscPolicyRn_Object = MibTableColumn
cfprApComputeChassisDiscPolicyRn = _CfprApComputeChassisDiscPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 3),
    _CfprApComputeChassisDiscPolicyRn_Type()
)
cfprApComputeChassisDiscPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyRn.setDescription("Cisco Firepower compute:ChassisDiscPolicy:rn managed object property")
_CfprApComputeChassisDiscPolicyAction_Type = CfprApComputeChassisDiscAction
_CfprApComputeChassisDiscPolicyAction_Object = MibTableColumn
cfprApComputeChassisDiscPolicyAction = _CfprApComputeChassisDiscPolicyAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 4),
    _CfprApComputeChassisDiscPolicyAction_Type()
)
cfprApComputeChassisDiscPolicyAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyAction.setDescription("Cisco Firepower compute:ChassisDiscPolicy:action managed object property")
_CfprApComputeChassisDiscPolicyDescr_Type = SnmpAdminString
_CfprApComputeChassisDiscPolicyDescr_Object = MibTableColumn
cfprApComputeChassisDiscPolicyDescr = _CfprApComputeChassisDiscPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 5),
    _CfprApComputeChassisDiscPolicyDescr_Type()
)
cfprApComputeChassisDiscPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyDescr.setDescription("Cisco Firepower compute:ChassisDiscPolicy:descr managed object property")
_CfprApComputeChassisDiscPolicyIntId_Type = SnmpAdminString
_CfprApComputeChassisDiscPolicyIntId_Object = MibTableColumn
cfprApComputeChassisDiscPolicyIntId = _CfprApComputeChassisDiscPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 6),
    _CfprApComputeChassisDiscPolicyIntId_Type()
)
cfprApComputeChassisDiscPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyIntId.setDescription("Cisco Firepower compute:ChassisDiscPolicy:intId managed object property")
_CfprApComputeChassisDiscPolicyLinkAggregationPref_Type = CfprApComputeLinkAggregation
_CfprApComputeChassisDiscPolicyLinkAggregationPref_Object = MibTableColumn
cfprApComputeChassisDiscPolicyLinkAggregationPref = _CfprApComputeChassisDiscPolicyLinkAggregationPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 7),
    _CfprApComputeChassisDiscPolicyLinkAggregationPref_Type()
)
cfprApComputeChassisDiscPolicyLinkAggregationPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyLinkAggregationPref.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyLinkAggregationPref.setDescription("Cisco Firepower compute:ChassisDiscPolicy:linkAggregationPref managed object property")
_CfprApComputeChassisDiscPolicyName_Type = SnmpAdminString
_CfprApComputeChassisDiscPolicyName_Object = MibTableColumn
cfprApComputeChassisDiscPolicyName = _CfprApComputeChassisDiscPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 8),
    _CfprApComputeChassisDiscPolicyName_Type()
)
cfprApComputeChassisDiscPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyName.setDescription("Cisco Firepower compute:ChassisDiscPolicy:name managed object property")
_CfprApComputeChassisDiscPolicyPolicyLevel_Type = Gauge32
_CfprApComputeChassisDiscPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeChassisDiscPolicyPolicyLevel = _CfprApComputeChassisDiscPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 9),
    _CfprApComputeChassisDiscPolicyPolicyLevel_Type()
)
cfprApComputeChassisDiscPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyPolicyLevel.setDescription("Cisco Firepower compute:ChassisDiscPolicy:policyLevel managed object property")
_CfprApComputeChassisDiscPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeChassisDiscPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeChassisDiscPolicyPolicyOwner = _CfprApComputeChassisDiscPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 10),
    _CfprApComputeChassisDiscPolicyPolicyOwner_Type()
)
cfprApComputeChassisDiscPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyPolicyOwner.setDescription("Cisco Firepower compute:ChassisDiscPolicy:policyOwner managed object property")
_CfprApComputeChassisDiscPolicyQualifier_Type = SnmpAdminString
_CfprApComputeChassisDiscPolicyQualifier_Object = MibTableColumn
cfprApComputeChassisDiscPolicyQualifier = _CfprApComputeChassisDiscPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 11),
    _CfprApComputeChassisDiscPolicyQualifier_Type()
)
cfprApComputeChassisDiscPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyQualifier.setDescription("Cisco Firepower compute:ChassisDiscPolicy:qualifier managed object property")
_CfprApComputeChassisDiscPolicyRebalance_Type = CfprApComputeConnectivityRebalancing
_CfprApComputeChassisDiscPolicyRebalance_Object = MibTableColumn
cfprApComputeChassisDiscPolicyRebalance = _CfprApComputeChassisDiscPolicyRebalance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 12, 1, 12),
    _CfprApComputeChassisDiscPolicyRebalance_Type()
)
cfprApComputeChassisDiscPolicyRebalance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyRebalance.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisDiscPolicyRebalance.setDescription("Cisco Firepower compute:ChassisDiscPolicy:rebalance managed object property")
_CfprApComputeChassisQualTable_Object = MibTable
cfprApComputeChassisQualTable = _CfprApComputeChassisQualTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 13)
)
if mibBuilder.loadTexts:
    cfprApComputeChassisQualTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualTable.setDescription("Cisco Firepower compute:ChassisQual managed object table")
_CfprApComputeChassisQualEntry_Object = MibTableRow
cfprApComputeChassisQualEntry = _CfprApComputeChassisQualEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 13, 1)
)
cfprApComputeChassisQualEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeChassisQualInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeChassisQualEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualEntry.setDescription("Entry for the cfprApComputeChassisQualTable table.")
_CfprApComputeChassisQualInstanceId_Type = CfprApManagedObjectId
_CfprApComputeChassisQualInstanceId_Object = MibTableColumn
cfprApComputeChassisQualInstanceId = _CfprApComputeChassisQualInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 13, 1, 1),
    _CfprApComputeChassisQualInstanceId_Type()
)
cfprApComputeChassisQualInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeChassisQualDn_Type = CfprApManagedObjectDn
_CfprApComputeChassisQualDn_Object = MibTableColumn
cfprApComputeChassisQualDn = _CfprApComputeChassisQualDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 13, 1, 2),
    _CfprApComputeChassisQualDn_Type()
)
cfprApComputeChassisQualDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualDn.setDescription("Cisco Firepower compute:ChassisQual:dn managed object property")
_CfprApComputeChassisQualRn_Type = SnmpAdminString
_CfprApComputeChassisQualRn_Object = MibTableColumn
cfprApComputeChassisQualRn = _CfprApComputeChassisQualRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 13, 1, 3),
    _CfprApComputeChassisQualRn_Type()
)
cfprApComputeChassisQualRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualRn.setDescription("Cisco Firepower compute:ChassisQual:rn managed object property")
_CfprApComputeChassisQualMaxId_Type = CfprApComputeChassisQualMaxId
_CfprApComputeChassisQualMaxId_Object = MibTableColumn
cfprApComputeChassisQualMaxId = _CfprApComputeChassisQualMaxId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 13, 1, 4),
    _CfprApComputeChassisQualMaxId_Type()
)
cfprApComputeChassisQualMaxId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualMaxId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualMaxId.setDescription("Cisco Firepower compute:ChassisQual:maxId managed object property")
_CfprApComputeChassisQualMinId_Type = CfprApComputeChassisQualMinId
_CfprApComputeChassisQualMinId_Object = MibTableColumn
cfprApComputeChassisQualMinId = _CfprApComputeChassisQualMinId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 13, 1, 5),
    _CfprApComputeChassisQualMinId_Type()
)
cfprApComputeChassisQualMinId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualMinId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeChassisQualMinId.setDescription("Cisco Firepower compute:ChassisQual:minId managed object property")
_CfprApComputeDefaultsTable_Object = MibTable
cfprApComputeDefaultsTable = _CfprApComputeDefaultsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 14)
)
if mibBuilder.loadTexts:
    cfprApComputeDefaultsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsTable.setDescription("Cisco Firepower compute:Defaults managed object table")
_CfprApComputeDefaultsEntry_Object = MibTableRow
cfprApComputeDefaultsEntry = _CfprApComputeDefaultsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 14, 1)
)
cfprApComputeDefaultsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeDefaultsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeDefaultsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsEntry.setDescription("Entry for the cfprApComputeDefaultsTable table.")
_CfprApComputeDefaultsInstanceId_Type = CfprApManagedObjectId
_CfprApComputeDefaultsInstanceId_Object = MibTableColumn
cfprApComputeDefaultsInstanceId = _CfprApComputeDefaultsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 14, 1, 1),
    _CfprApComputeDefaultsInstanceId_Type()
)
cfprApComputeDefaultsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeDefaultsDn_Type = CfprApManagedObjectDn
_CfprApComputeDefaultsDn_Object = MibTableColumn
cfprApComputeDefaultsDn = _CfprApComputeDefaultsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 14, 1, 2),
    _CfprApComputeDefaultsDn_Type()
)
cfprApComputeDefaultsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsDn.setDescription("Cisco Firepower compute:Defaults:dn managed object property")
_CfprApComputeDefaultsRn_Type = SnmpAdminString
_CfprApComputeDefaultsRn_Object = MibTableColumn
cfprApComputeDefaultsRn = _CfprApComputeDefaultsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 14, 1, 3),
    _CfprApComputeDefaultsRn_Type()
)
cfprApComputeDefaultsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeDefaultsRn.setDescription("Cisco Firepower compute:Defaults:rn managed object property")
_CfprApComputeExtBoardTable_Object = MibTable
cfprApComputeExtBoardTable = _CfprApComputeExtBoardTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15)
)
if mibBuilder.loadTexts:
    cfprApComputeExtBoardTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardTable.setDescription("Cisco Firepower compute:ExtBoard managed object table")
_CfprApComputeExtBoardEntry_Object = MibTableRow
cfprApComputeExtBoardEntry = _CfprApComputeExtBoardEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1)
)
cfprApComputeExtBoardEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeExtBoardInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeExtBoardEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardEntry.setDescription("Entry for the cfprApComputeExtBoardTable table.")
_CfprApComputeExtBoardInstanceId_Type = CfprApManagedObjectId
_CfprApComputeExtBoardInstanceId_Object = MibTableColumn
cfprApComputeExtBoardInstanceId = _CfprApComputeExtBoardInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 1),
    _CfprApComputeExtBoardInstanceId_Type()
)
cfprApComputeExtBoardInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeExtBoardDn_Type = CfprApManagedObjectDn
_CfprApComputeExtBoardDn_Object = MibTableColumn
cfprApComputeExtBoardDn = _CfprApComputeExtBoardDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 2),
    _CfprApComputeExtBoardDn_Type()
)
cfprApComputeExtBoardDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardDn.setDescription("Cisco Firepower compute:ExtBoard:dn managed object property")
_CfprApComputeExtBoardRn_Type = SnmpAdminString
_CfprApComputeExtBoardRn_Object = MibTableColumn
cfprApComputeExtBoardRn = _CfprApComputeExtBoardRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 3),
    _CfprApComputeExtBoardRn_Type()
)
cfprApComputeExtBoardRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardRn.setDescription("Cisco Firepower compute:ExtBoard:rn managed object property")
_CfprApComputeExtBoardBoardAggregationRole_Type = CfprApEquipmentBoardAggregationRole
_CfprApComputeExtBoardBoardAggregationRole_Object = MibTableColumn
cfprApComputeExtBoardBoardAggregationRole = _CfprApComputeExtBoardBoardAggregationRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 4),
    _CfprApComputeExtBoardBoardAggregationRole_Type()
)
cfprApComputeExtBoardBoardAggregationRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardBoardAggregationRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardBoardAggregationRole.setDescription("Cisco Firepower compute:ExtBoard:boardAggregationRole managed object property")
_CfprApComputeExtBoardChassisId_Type = Gauge32
_CfprApComputeExtBoardChassisId_Object = MibTableColumn
cfprApComputeExtBoardChassisId = _CfprApComputeExtBoardChassisId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 5),
    _CfprApComputeExtBoardChassisId_Type()
)
cfprApComputeExtBoardChassisId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardChassisId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardChassisId.setDescription("Cisco Firepower compute:ExtBoard:chassisId managed object property")
_CfprApComputeExtBoardCmosVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeExtBoardCmosVoltage_Object = MibTableColumn
cfprApComputeExtBoardCmosVoltage = _CfprApComputeExtBoardCmosVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 6),
    _CfprApComputeExtBoardCmosVoltage_Type()
)
cfprApComputeExtBoardCmosVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardCmosVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardCmosVoltage.setDescription("Cisco Firepower compute:ExtBoard:cmosVoltage managed object property")
_CfprApComputeExtBoardConnPath_Type = CfprApEquipmentConnectionStatus
_CfprApComputeExtBoardConnPath_Object = MibTableColumn
cfprApComputeExtBoardConnPath = _CfprApComputeExtBoardConnPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 7),
    _CfprApComputeExtBoardConnPath_Type()
)
cfprApComputeExtBoardConnPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardConnPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardConnPath.setDescription("Cisco Firepower compute:ExtBoard:connPath managed object property")
_CfprApComputeExtBoardConnStatus_Type = CfprApEquipmentConnectionStatus
_CfprApComputeExtBoardConnStatus_Object = MibTableColumn
cfprApComputeExtBoardConnStatus = _CfprApComputeExtBoardConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 8),
    _CfprApComputeExtBoardConnStatus_Type()
)
cfprApComputeExtBoardConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardConnStatus.setDescription("Cisco Firepower compute:ExtBoard:connStatus managed object property")
_CfprApComputeExtBoardFaultQualifier_Type = SnmpAdminString
_CfprApComputeExtBoardFaultQualifier_Object = MibTableColumn
cfprApComputeExtBoardFaultQualifier = _CfprApComputeExtBoardFaultQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 9),
    _CfprApComputeExtBoardFaultQualifier_Type()
)
cfprApComputeExtBoardFaultQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardFaultQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardFaultQualifier.setDescription("Cisco Firepower compute:ExtBoard:faultQualifier managed object property")
_CfprApComputeExtBoardId_Type = Gauge32
_CfprApComputeExtBoardId_Object = MibTableColumn
cfprApComputeExtBoardId = _CfprApComputeExtBoardId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 10),
    _CfprApComputeExtBoardId_Type()
)
cfprApComputeExtBoardId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardId.setDescription("Cisco Firepower compute:ExtBoard:id managed object property")
_CfprApComputeExtBoardLocationDn_Type = SnmpAdminString
_CfprApComputeExtBoardLocationDn_Object = MibTableColumn
cfprApComputeExtBoardLocationDn = _CfprApComputeExtBoardLocationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 11),
    _CfprApComputeExtBoardLocationDn_Type()
)
cfprApComputeExtBoardLocationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardLocationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardLocationDn.setDescription("Cisco Firepower compute:ExtBoard:locationDn managed object property")
_CfprApComputeExtBoardManagingInst_Type = CfprApNetworkSwitchId
_CfprApComputeExtBoardManagingInst_Object = MibTableColumn
cfprApComputeExtBoardManagingInst = _CfprApComputeExtBoardManagingInst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 12),
    _CfprApComputeExtBoardManagingInst_Type()
)
cfprApComputeExtBoardManagingInst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardManagingInst.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardManagingInst.setDescription("Cisco Firepower compute:ExtBoard:managingInst managed object property")
_CfprApComputeExtBoardModel_Type = SnmpAdminString
_CfprApComputeExtBoardModel_Object = MibTableColumn
cfprApComputeExtBoardModel = _CfprApComputeExtBoardModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 13),
    _CfprApComputeExtBoardModel_Type()
)
cfprApComputeExtBoardModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardModel.setDescription("Cisco Firepower compute:ExtBoard:model managed object property")
_CfprApComputeExtBoardOperPower_Type = CfprApEquipmentPowerState
_CfprApComputeExtBoardOperPower_Object = MibTableColumn
cfprApComputeExtBoardOperPower = _CfprApComputeExtBoardOperPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 14),
    _CfprApComputeExtBoardOperPower_Type()
)
cfprApComputeExtBoardOperPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperPower.setDescription("Cisco Firepower compute:ExtBoard:operPower managed object property")
_CfprApComputeExtBoardOperQualifierReason_Type = SnmpAdminString
_CfprApComputeExtBoardOperQualifierReason_Object = MibTableColumn
cfprApComputeExtBoardOperQualifierReason = _CfprApComputeExtBoardOperQualifierReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 15),
    _CfprApComputeExtBoardOperQualifierReason_Type()
)
cfprApComputeExtBoardOperQualifierReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperQualifierReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperQualifierReason.setDescription("Cisco Firepower compute:ExtBoard:operQualifierReason managed object property")
_CfprApComputeExtBoardOperState_Type = CfprApEquipmentOperability
_CfprApComputeExtBoardOperState_Object = MibTableColumn
cfprApComputeExtBoardOperState = _CfprApComputeExtBoardOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 16),
    _CfprApComputeExtBoardOperState_Type()
)
cfprApComputeExtBoardOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperState.setDescription("Cisco Firepower compute:ExtBoard:operState managed object property")
_CfprApComputeExtBoardOperability_Type = CfprApEquipmentOperability
_CfprApComputeExtBoardOperability_Object = MibTableColumn
cfprApComputeExtBoardOperability = _CfprApComputeExtBoardOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 17),
    _CfprApComputeExtBoardOperability_Type()
)
cfprApComputeExtBoardOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardOperability.setDescription("Cisco Firepower compute:ExtBoard:operability managed object property")
_CfprApComputeExtBoardPerf_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeExtBoardPerf_Object = MibTableColumn
cfprApComputeExtBoardPerf = _CfprApComputeExtBoardPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 18),
    _CfprApComputeExtBoardPerf_Type()
)
cfprApComputeExtBoardPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPerf.setDescription("Cisco Firepower compute:ExtBoard:perf managed object property")
_CfprApComputeExtBoardPower_Type = CfprApComputeABoardPower
_CfprApComputeExtBoardPower_Object = MibTableColumn
cfprApComputeExtBoardPower = _CfprApComputeExtBoardPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 19),
    _CfprApComputeExtBoardPower_Type()
)
cfprApComputeExtBoardPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPower.setDescription("Cisco Firepower compute:ExtBoard:power managed object property")
_CfprApComputeExtBoardPowerUsage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeExtBoardPowerUsage_Object = MibTableColumn
cfprApComputeExtBoardPowerUsage = _CfprApComputeExtBoardPowerUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 20),
    _CfprApComputeExtBoardPowerUsage_Type()
)
cfprApComputeExtBoardPowerUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPowerUsage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPowerUsage.setDescription("Cisco Firepower compute:ExtBoard:powerUsage managed object property")
_CfprApComputeExtBoardPresence_Type = CfprApEquipmentPresence
_CfprApComputeExtBoardPresence_Object = MibTableColumn
cfprApComputeExtBoardPresence = _CfprApComputeExtBoardPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 21),
    _CfprApComputeExtBoardPresence_Type()
)
cfprApComputeExtBoardPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardPresence.setDescription("Cisco Firepower compute:ExtBoard:presence managed object property")
_CfprApComputeExtBoardRevision_Type = SnmpAdminString
_CfprApComputeExtBoardRevision_Object = MibTableColumn
cfprApComputeExtBoardRevision = _CfprApComputeExtBoardRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 22),
    _CfprApComputeExtBoardRevision_Type()
)
cfprApComputeExtBoardRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardRevision.setDescription("Cisco Firepower compute:ExtBoard:revision managed object property")
_CfprApComputeExtBoardSerial_Type = SnmpAdminString
_CfprApComputeExtBoardSerial_Object = MibTableColumn
cfprApComputeExtBoardSerial = _CfprApComputeExtBoardSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 23),
    _CfprApComputeExtBoardSerial_Type()
)
cfprApComputeExtBoardSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardSerial.setDescription("Cisco Firepower compute:ExtBoard:serial managed object property")
_CfprApComputeExtBoardSlotId_Type = Gauge32
_CfprApComputeExtBoardSlotId_Object = MibTableColumn
cfprApComputeExtBoardSlotId = _CfprApComputeExtBoardSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 24),
    _CfprApComputeExtBoardSlotId_Type()
)
cfprApComputeExtBoardSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardSlotId.setDescription("Cisco Firepower compute:ExtBoard:slotId managed object property")
_CfprApComputeExtBoardThermal_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeExtBoardThermal_Object = MibTableColumn
cfprApComputeExtBoardThermal = _CfprApComputeExtBoardThermal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 25),
    _CfprApComputeExtBoardThermal_Type()
)
cfprApComputeExtBoardThermal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardThermal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardThermal.setDescription("Cisco Firepower compute:ExtBoard:thermal managed object property")
_CfprApComputeExtBoardVendor_Type = SnmpAdminString
_CfprApComputeExtBoardVendor_Object = MibTableColumn
cfprApComputeExtBoardVendor = _CfprApComputeExtBoardVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 26),
    _CfprApComputeExtBoardVendor_Type()
)
cfprApComputeExtBoardVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardVendor.setDescription("Cisco Firepower compute:ExtBoard:vendor managed object property")
_CfprApComputeExtBoardVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeExtBoardVoltage_Object = MibTableColumn
cfprApComputeExtBoardVoltage = _CfprApComputeExtBoardVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 15, 1, 27),
    _CfprApComputeExtBoardVoltage_Type()
)
cfprApComputeExtBoardVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeExtBoardVoltage.setDescription("Cisco Firepower compute:ExtBoard:voltage managed object property")
_CfprApComputeFwSyncAckTable_Object = MibTable
cfprApComputeFwSyncAckTable = _CfprApComputeFwSyncAckTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16)
)
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckTable.setDescription("Cisco Firepower compute:FwSyncAck managed object table")
_CfprApComputeFwSyncAckEntry_Object = MibTableRow
cfprApComputeFwSyncAckEntry = _CfprApComputeFwSyncAckEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1)
)
cfprApComputeFwSyncAckEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeFwSyncAckInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckEntry.setDescription("Entry for the cfprApComputeFwSyncAckTable table.")
_CfprApComputeFwSyncAckInstanceId_Type = CfprApManagedObjectId
_CfprApComputeFwSyncAckInstanceId_Object = MibTableColumn
cfprApComputeFwSyncAckInstanceId = _CfprApComputeFwSyncAckInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 1),
    _CfprApComputeFwSyncAckInstanceId_Type()
)
cfprApComputeFwSyncAckInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeFwSyncAckDn_Type = CfprApManagedObjectDn
_CfprApComputeFwSyncAckDn_Object = MibTableColumn
cfprApComputeFwSyncAckDn = _CfprApComputeFwSyncAckDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 2),
    _CfprApComputeFwSyncAckDn_Type()
)
cfprApComputeFwSyncAckDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckDn.setDescription("Cisco Firepower compute:FwSyncAck:dn managed object property")
_CfprApComputeFwSyncAckRn_Type = SnmpAdminString
_CfprApComputeFwSyncAckRn_Object = MibTableColumn
cfprApComputeFwSyncAckRn = _CfprApComputeFwSyncAckRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 3),
    _CfprApComputeFwSyncAckRn_Type()
)
cfprApComputeFwSyncAckRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckRn.setDescription("Cisco Firepower compute:FwSyncAck:rn managed object property")
_CfprApComputeFwSyncAckAcked_Type = DateAndTime
_CfprApComputeFwSyncAckAcked_Object = MibTableColumn
cfprApComputeFwSyncAckAcked = _CfprApComputeFwSyncAckAcked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 4),
    _CfprApComputeFwSyncAckAcked_Type()
)
cfprApComputeFwSyncAckAcked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAcked.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAcked.setDescription("Cisco Firepower compute:FwSyncAck:acked managed object property")
_CfprApComputeFwSyncAckAckedBy_Type = SnmpAdminString
_CfprApComputeFwSyncAckAckedBy_Object = MibTableColumn
cfprApComputeFwSyncAckAckedBy = _CfprApComputeFwSyncAckAckedBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 5),
    _CfprApComputeFwSyncAckAckedBy_Type()
)
cfprApComputeFwSyncAckAckedBy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAckedBy.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAckedBy.setDescription("Cisco Firepower compute:FwSyncAck:ackedBy managed object property")
_CfprApComputeFwSyncAckAdminState_Type = CfprApTrigAdminState
_CfprApComputeFwSyncAckAdminState_Object = MibTableColumn
cfprApComputeFwSyncAckAdminState = _CfprApComputeFwSyncAckAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 6),
    _CfprApComputeFwSyncAckAdminState_Type()
)
cfprApComputeFwSyncAckAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAdminState.setDescription("Cisco Firepower compute:FwSyncAck:adminState managed object property")
_CfprApComputeFwSyncAckAutoDelete_Type = TruthValue
_CfprApComputeFwSyncAckAutoDelete_Object = MibTableColumn
cfprApComputeFwSyncAckAutoDelete = _CfprApComputeFwSyncAckAutoDelete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 7),
    _CfprApComputeFwSyncAckAutoDelete_Type()
)
cfprApComputeFwSyncAckAutoDelete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAutoDelete.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckAutoDelete.setDescription("Cisco Firepower compute:FwSyncAck:autoDelete managed object property")
_CfprApComputeFwSyncAckChangeBy_Type = SnmpAdminString
_CfprApComputeFwSyncAckChangeBy_Object = MibTableColumn
cfprApComputeFwSyncAckChangeBy = _CfprApComputeFwSyncAckChangeBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 8),
    _CfprApComputeFwSyncAckChangeBy_Type()
)
cfprApComputeFwSyncAckChangeBy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckChangeBy.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckChangeBy.setDescription("Cisco Firepower compute:FwSyncAck:changeBy managed object property")
_CfprApComputeFwSyncAckChangeDetails_Type = CfprApTrigAckChangeDetails
_CfprApComputeFwSyncAckChangeDetails_Object = MibTableColumn
cfprApComputeFwSyncAckChangeDetails = _CfprApComputeFwSyncAckChangeDetails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 9),
    _CfprApComputeFwSyncAckChangeDetails_Type()
)
cfprApComputeFwSyncAckChangeDetails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckChangeDetails.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckChangeDetails.setDescription("Cisco Firepower compute:FwSyncAck:changeDetails managed object property")
_CfprApComputeFwSyncAckChanges_Type = CfprApTrigAckChanges
_CfprApComputeFwSyncAckChanges_Object = MibTableColumn
cfprApComputeFwSyncAckChanges = _CfprApComputeFwSyncAckChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 10),
    _CfprApComputeFwSyncAckChanges_Type()
)
cfprApComputeFwSyncAckChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckChanges.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckChanges.setDescription("Cisco Firepower compute:FwSyncAck:changes managed object property")
_CfprApComputeFwSyncAckDescr_Type = SnmpAdminString
_CfprApComputeFwSyncAckDescr_Object = MibTableColumn
cfprApComputeFwSyncAckDescr = _CfprApComputeFwSyncAckDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 11),
    _CfprApComputeFwSyncAckDescr_Type()
)
cfprApComputeFwSyncAckDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckDescr.setDescription("Cisco Firepower compute:FwSyncAck:descr managed object property")
_CfprApComputeFwSyncAckDisr_Type = CfprApTrigAckDisr
_CfprApComputeFwSyncAckDisr_Object = MibTableColumn
cfprApComputeFwSyncAckDisr = _CfprApComputeFwSyncAckDisr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 12),
    _CfprApComputeFwSyncAckDisr_Type()
)
cfprApComputeFwSyncAckDisr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckDisr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckDisr.setDescription("Cisco Firepower compute:FwSyncAck:disr managed object property")
_CfprApComputeFwSyncAckIgnoreCap_Type = TruthValue
_CfprApComputeFwSyncAckIgnoreCap_Object = MibTableColumn
cfprApComputeFwSyncAckIgnoreCap = _CfprApComputeFwSyncAckIgnoreCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 13),
    _CfprApComputeFwSyncAckIgnoreCap_Type()
)
cfprApComputeFwSyncAckIgnoreCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckIgnoreCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckIgnoreCap.setDescription("Cisco Firepower compute:FwSyncAck:ignoreCap managed object property")
_CfprApComputeFwSyncAckIntId_Type = SnmpAdminString
_CfprApComputeFwSyncAckIntId_Object = MibTableColumn
cfprApComputeFwSyncAckIntId = _CfprApComputeFwSyncAckIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 14),
    _CfprApComputeFwSyncAckIntId_Type()
)
cfprApComputeFwSyncAckIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckIntId.setDescription("Cisco Firepower compute:FwSyncAck:intId managed object property")
_CfprApComputeFwSyncAckModified_Type = DateAndTime
_CfprApComputeFwSyncAckModified_Object = MibTableColumn
cfprApComputeFwSyncAckModified = _CfprApComputeFwSyncAckModified_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 15),
    _CfprApComputeFwSyncAckModified_Type()
)
cfprApComputeFwSyncAckModified.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckModified.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckModified.setDescription("Cisco Firepower compute:FwSyncAck:modified managed object property")
_CfprApComputeFwSyncAckName_Type = SnmpAdminString
_CfprApComputeFwSyncAckName_Object = MibTableColumn
cfprApComputeFwSyncAckName = _CfprApComputeFwSyncAckName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 16),
    _CfprApComputeFwSyncAckName_Type()
)
cfprApComputeFwSyncAckName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckName.setDescription("Cisco Firepower compute:FwSyncAck:name managed object property")
_CfprApComputeFwSyncAckOperScheduler_Type = SnmpAdminString
_CfprApComputeFwSyncAckOperScheduler_Object = MibTableColumn
cfprApComputeFwSyncAckOperScheduler = _CfprApComputeFwSyncAckOperScheduler_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 17),
    _CfprApComputeFwSyncAckOperScheduler_Type()
)
cfprApComputeFwSyncAckOperScheduler.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckOperScheduler.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckOperScheduler.setDescription("Cisco Firepower compute:FwSyncAck:operScheduler managed object property")
_CfprApComputeFwSyncAckOperState_Type = CfprApTrigAckOperState
_CfprApComputeFwSyncAckOperState_Object = MibTableColumn
cfprApComputeFwSyncAckOperState = _CfprApComputeFwSyncAckOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 18),
    _CfprApComputeFwSyncAckOperState_Type()
)
cfprApComputeFwSyncAckOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckOperState.setDescription("Cisco Firepower compute:FwSyncAck:operState managed object property")
_CfprApComputeFwSyncAckPolicyLevel_Type = Gauge32
_CfprApComputeFwSyncAckPolicyLevel_Object = MibTableColumn
cfprApComputeFwSyncAckPolicyLevel = _CfprApComputeFwSyncAckPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 19),
    _CfprApComputeFwSyncAckPolicyLevel_Type()
)
cfprApComputeFwSyncAckPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckPolicyLevel.setDescription("Cisco Firepower compute:FwSyncAck:policyLevel managed object property")
_CfprApComputeFwSyncAckPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeFwSyncAckPolicyOwner_Object = MibTableColumn
cfprApComputeFwSyncAckPolicyOwner = _CfprApComputeFwSyncAckPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 20),
    _CfprApComputeFwSyncAckPolicyOwner_Type()
)
cfprApComputeFwSyncAckPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckPolicyOwner.setDescription("Cisco Firepower compute:FwSyncAck:policyOwner managed object property")
_CfprApComputeFwSyncAckPrevOperState_Type = CfprApTrigAckPrevOperState
_CfprApComputeFwSyncAckPrevOperState_Object = MibTableColumn
cfprApComputeFwSyncAckPrevOperState = _CfprApComputeFwSyncAckPrevOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 21),
    _CfprApComputeFwSyncAckPrevOperState_Type()
)
cfprApComputeFwSyncAckPrevOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckPrevOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckPrevOperState.setDescription("Cisco Firepower compute:FwSyncAck:prevOperState managed object property")
_CfprApComputeFwSyncAckScheduler_Type = SnmpAdminString
_CfprApComputeFwSyncAckScheduler_Object = MibTableColumn
cfprApComputeFwSyncAckScheduler = _CfprApComputeFwSyncAckScheduler_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 16, 1, 22),
    _CfprApComputeFwSyncAckScheduler_Type()
)
cfprApComputeFwSyncAckScheduler.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckScheduler.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeFwSyncAckScheduler.setDescription("Cisco Firepower compute:FwSyncAck:scheduler managed object property")
_CfprApComputeHealthLedSensorAlarmTable_Object = MibTable
cfprApComputeHealthLedSensorAlarmTable = _CfprApComputeHealthLedSensorAlarmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17)
)
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmTable.setDescription("Cisco Firepower compute:HealthLedSensorAlarm managed object table")
_CfprApComputeHealthLedSensorAlarmEntry_Object = MibTableRow
cfprApComputeHealthLedSensorAlarmEntry = _CfprApComputeHealthLedSensorAlarmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1)
)
cfprApComputeHealthLedSensorAlarmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeHealthLedSensorAlarmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmEntry.setDescription("Entry for the cfprApComputeHealthLedSensorAlarmTable table.")
_CfprApComputeHealthLedSensorAlarmInstanceId_Type = CfprApManagedObjectId
_CfprApComputeHealthLedSensorAlarmInstanceId_Object = MibTableColumn
cfprApComputeHealthLedSensorAlarmInstanceId = _CfprApComputeHealthLedSensorAlarmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1, 1),
    _CfprApComputeHealthLedSensorAlarmInstanceId_Type()
)
cfprApComputeHealthLedSensorAlarmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeHealthLedSensorAlarmDn_Type = CfprApManagedObjectDn
_CfprApComputeHealthLedSensorAlarmDn_Object = MibTableColumn
cfprApComputeHealthLedSensorAlarmDn = _CfprApComputeHealthLedSensorAlarmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1, 2),
    _CfprApComputeHealthLedSensorAlarmDn_Type()
)
cfprApComputeHealthLedSensorAlarmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmDn.setDescription("Cisco Firepower compute:HealthLedSensorAlarm:dn managed object property")
_CfprApComputeHealthLedSensorAlarmRn_Type = SnmpAdminString
_CfprApComputeHealthLedSensorAlarmRn_Object = MibTableColumn
cfprApComputeHealthLedSensorAlarmRn = _CfprApComputeHealthLedSensorAlarmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1, 3),
    _CfprApComputeHealthLedSensorAlarmRn_Type()
)
cfprApComputeHealthLedSensorAlarmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmRn.setDescription("Cisco Firepower compute:HealthLedSensorAlarm:rn managed object property")
_CfprApComputeHealthLedSensorAlarmAlarmDesc_Type = SnmpAdminString
_CfprApComputeHealthLedSensorAlarmAlarmDesc_Object = MibTableColumn
cfprApComputeHealthLedSensorAlarmAlarmDesc = _CfprApComputeHealthLedSensorAlarmAlarmDesc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1, 4),
    _CfprApComputeHealthLedSensorAlarmAlarmDesc_Type()
)
cfprApComputeHealthLedSensorAlarmAlarmDesc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmAlarmDesc.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmAlarmDesc.setDescription("Cisco Firepower compute:HealthLedSensorAlarm:alarmDesc managed object property")
_CfprApComputeHealthLedSensorAlarmAlarmSeverity_Type = CfprApComputeAlarmSeverity
_CfprApComputeHealthLedSensorAlarmAlarmSeverity_Object = MibTableColumn
cfprApComputeHealthLedSensorAlarmAlarmSeverity = _CfprApComputeHealthLedSensorAlarmAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1, 5),
    _CfprApComputeHealthLedSensorAlarmAlarmSeverity_Type()
)
cfprApComputeHealthLedSensorAlarmAlarmSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmAlarmSeverity.setDescription("Cisco Firepower compute:HealthLedSensorAlarm:alarmSeverity managed object property")
_CfprApComputeHealthLedSensorAlarmSensorId_Type = Gauge32
_CfprApComputeHealthLedSensorAlarmSensorId_Object = MibTableColumn
cfprApComputeHealthLedSensorAlarmSensorId = _CfprApComputeHealthLedSensorAlarmSensorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1, 6),
    _CfprApComputeHealthLedSensorAlarmSensorId_Type()
)
cfprApComputeHealthLedSensorAlarmSensorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmSensorId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmSensorId.setDescription("Cisco Firepower compute:HealthLedSensorAlarm:sensorId managed object property")
_CfprApComputeHealthLedSensorAlarmSensorName_Type = SnmpAdminString
_CfprApComputeHealthLedSensorAlarmSensorName_Object = MibTableColumn
cfprApComputeHealthLedSensorAlarmSensorName = _CfprApComputeHealthLedSensorAlarmSensorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 17, 1, 7),
    _CfprApComputeHealthLedSensorAlarmSensorName_Type()
)
cfprApComputeHealthLedSensorAlarmSensorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmSensorName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeHealthLedSensorAlarmSensorName.setDescription("Cisco Firepower compute:HealthLedSensorAlarm:sensorName managed object property")
_CfprApComputeIOHubTable_Object = MibTable
cfprApComputeIOHubTable = _CfprApComputeIOHubTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18)
)
if mibBuilder.loadTexts:
    cfprApComputeIOHubTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubTable.setDescription("Cisco Firepower compute:IOHub managed object table")
_CfprApComputeIOHubEntry_Object = MibTableRow
cfprApComputeIOHubEntry = _CfprApComputeIOHubEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1)
)
cfprApComputeIOHubEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeIOHubInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeIOHubEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEntry.setDescription("Entry for the cfprApComputeIOHubTable table.")
_CfprApComputeIOHubInstanceId_Type = CfprApManagedObjectId
_CfprApComputeIOHubInstanceId_Object = MibTableColumn
cfprApComputeIOHubInstanceId = _CfprApComputeIOHubInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 1),
    _CfprApComputeIOHubInstanceId_Type()
)
cfprApComputeIOHubInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeIOHubInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeIOHubDn_Type = CfprApManagedObjectDn
_CfprApComputeIOHubDn_Object = MibTableColumn
cfprApComputeIOHubDn = _CfprApComputeIOHubDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 2),
    _CfprApComputeIOHubDn_Type()
)
cfprApComputeIOHubDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubDn.setDescription("Cisco Firepower compute:IOHub:dn managed object property")
_CfprApComputeIOHubRn_Type = SnmpAdminString
_CfprApComputeIOHubRn_Object = MibTableColumn
cfprApComputeIOHubRn = _CfprApComputeIOHubRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 3),
    _CfprApComputeIOHubRn_Type()
)
cfprApComputeIOHubRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubRn.setDescription("Cisco Firepower compute:IOHub:rn managed object property")
_CfprApComputeIOHubId_Type = Gauge32
_CfprApComputeIOHubId_Object = MibTableColumn
cfprApComputeIOHubId = _CfprApComputeIOHubId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 4),
    _CfprApComputeIOHubId_Type()
)
cfprApComputeIOHubId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubId.setDescription("Cisco Firepower compute:IOHub:id managed object property")
_CfprApComputeIOHubLocationDn_Type = SnmpAdminString
_CfprApComputeIOHubLocationDn_Object = MibTableColumn
cfprApComputeIOHubLocationDn = _CfprApComputeIOHubLocationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 5),
    _CfprApComputeIOHubLocationDn_Type()
)
cfprApComputeIOHubLocationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubLocationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubLocationDn.setDescription("Cisco Firepower compute:IOHub:locationDn managed object property")
_CfprApComputeIOHubModel_Type = SnmpAdminString
_CfprApComputeIOHubModel_Object = MibTableColumn
cfprApComputeIOHubModel = _CfprApComputeIOHubModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 6),
    _CfprApComputeIOHubModel_Type()
)
cfprApComputeIOHubModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubModel.setDescription("Cisco Firepower compute:IOHub:model managed object property")
_CfprApComputeIOHubOperQualifierReason_Type = SnmpAdminString
_CfprApComputeIOHubOperQualifierReason_Object = MibTableColumn
cfprApComputeIOHubOperQualifierReason = _CfprApComputeIOHubOperQualifierReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 7),
    _CfprApComputeIOHubOperQualifierReason_Type()
)
cfprApComputeIOHubOperQualifierReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubOperQualifierReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubOperQualifierReason.setDescription("Cisco Firepower compute:IOHub:operQualifierReason managed object property")
_CfprApComputeIOHubOperState_Type = CfprApEquipmentOperability
_CfprApComputeIOHubOperState_Object = MibTableColumn
cfprApComputeIOHubOperState = _CfprApComputeIOHubOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 8),
    _CfprApComputeIOHubOperState_Type()
)
cfprApComputeIOHubOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubOperState.setDescription("Cisco Firepower compute:IOHub:operState managed object property")
_CfprApComputeIOHubOperability_Type = CfprApEquipmentOperability
_CfprApComputeIOHubOperability_Object = MibTableColumn
cfprApComputeIOHubOperability = _CfprApComputeIOHubOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 9),
    _CfprApComputeIOHubOperability_Type()
)
cfprApComputeIOHubOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubOperability.setDescription("Cisco Firepower compute:IOHub:operability managed object property")
_CfprApComputeIOHubPerf_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeIOHubPerf_Object = MibTableColumn
cfprApComputeIOHubPerf = _CfprApComputeIOHubPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 10),
    _CfprApComputeIOHubPerf_Type()
)
cfprApComputeIOHubPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubPerf.setDescription("Cisco Firepower compute:IOHub:perf managed object property")
_CfprApComputeIOHubPower_Type = CfprApEquipmentPowerState
_CfprApComputeIOHubPower_Object = MibTableColumn
cfprApComputeIOHubPower = _CfprApComputeIOHubPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 11),
    _CfprApComputeIOHubPower_Type()
)
cfprApComputeIOHubPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubPower.setDescription("Cisco Firepower compute:IOHub:power managed object property")
_CfprApComputeIOHubPresence_Type = CfprApEquipmentPresence
_CfprApComputeIOHubPresence_Object = MibTableColumn
cfprApComputeIOHubPresence = _CfprApComputeIOHubPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 12),
    _CfprApComputeIOHubPresence_Type()
)
cfprApComputeIOHubPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubPresence.setDescription("Cisco Firepower compute:IOHub:presence managed object property")
_CfprApComputeIOHubRevision_Type = SnmpAdminString
_CfprApComputeIOHubRevision_Object = MibTableColumn
cfprApComputeIOHubRevision = _CfprApComputeIOHubRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 13),
    _CfprApComputeIOHubRevision_Type()
)
cfprApComputeIOHubRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubRevision.setDescription("Cisco Firepower compute:IOHub:revision managed object property")
_CfprApComputeIOHubSerial_Type = SnmpAdminString
_CfprApComputeIOHubSerial_Object = MibTableColumn
cfprApComputeIOHubSerial = _CfprApComputeIOHubSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 14),
    _CfprApComputeIOHubSerial_Type()
)
cfprApComputeIOHubSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubSerial.setDescription("Cisco Firepower compute:IOHub:serial managed object property")
_CfprApComputeIOHubThermal_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeIOHubThermal_Object = MibTableColumn
cfprApComputeIOHubThermal = _CfprApComputeIOHubThermal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 15),
    _CfprApComputeIOHubThermal_Type()
)
cfprApComputeIOHubThermal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubThermal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubThermal.setDescription("Cisco Firepower compute:IOHub:thermal managed object property")
_CfprApComputeIOHubVendor_Type = SnmpAdminString
_CfprApComputeIOHubVendor_Object = MibTableColumn
cfprApComputeIOHubVendor = _CfprApComputeIOHubVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 16),
    _CfprApComputeIOHubVendor_Type()
)
cfprApComputeIOHubVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubVendor.setDescription("Cisco Firepower compute:IOHub:vendor managed object property")
_CfprApComputeIOHubVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeIOHubVoltage_Object = MibTableColumn
cfprApComputeIOHubVoltage = _CfprApComputeIOHubVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 18, 1, 17),
    _CfprApComputeIOHubVoltage_Type()
)
cfprApComputeIOHubVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubVoltage.setDescription("Cisco Firepower compute:IOHub:voltage managed object property")
_CfprApComputeIOHubEnvStatsTable_Object = MibTable
cfprApComputeIOHubEnvStatsTable = _CfprApComputeIOHubEnvStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19)
)
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTable.setDescription("Cisco Firepower compute:IOHubEnvStats managed object table")
_CfprApComputeIOHubEnvStatsEntry_Object = MibTableRow
cfprApComputeIOHubEnvStatsEntry = _CfprApComputeIOHubEnvStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1)
)
cfprApComputeIOHubEnvStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeIOHubEnvStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsEntry.setDescription("Entry for the cfprApComputeIOHubEnvStatsTable table.")
_CfprApComputeIOHubEnvStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputeIOHubEnvStatsInstanceId_Object = MibTableColumn
cfprApComputeIOHubEnvStatsInstanceId = _CfprApComputeIOHubEnvStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 1),
    _CfprApComputeIOHubEnvStatsInstanceId_Type()
)
cfprApComputeIOHubEnvStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeIOHubEnvStatsDn_Type = CfprApManagedObjectDn
_CfprApComputeIOHubEnvStatsDn_Object = MibTableColumn
cfprApComputeIOHubEnvStatsDn = _CfprApComputeIOHubEnvStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 2),
    _CfprApComputeIOHubEnvStatsDn_Type()
)
cfprApComputeIOHubEnvStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsDn.setDescription("Cisco Firepower compute:IOHubEnvStats:dn managed object property")
_CfprApComputeIOHubEnvStatsRn_Type = SnmpAdminString
_CfprApComputeIOHubEnvStatsRn_Object = MibTableColumn
cfprApComputeIOHubEnvStatsRn = _CfprApComputeIOHubEnvStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 3),
    _CfprApComputeIOHubEnvStatsRn_Type()
)
cfprApComputeIOHubEnvStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsRn.setDescription("Cisco Firepower compute:IOHubEnvStats:rn managed object property")
_CfprApComputeIOHubEnvStatsIntervals_Type = Gauge32
_CfprApComputeIOHubEnvStatsIntervals_Object = MibTableColumn
cfprApComputeIOHubEnvStatsIntervals = _CfprApComputeIOHubEnvStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 4),
    _CfprApComputeIOHubEnvStatsIntervals_Type()
)
cfprApComputeIOHubEnvStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsIntervals.setDescription("Cisco Firepower compute:IOHubEnvStats:intervals managed object property")
_CfprApComputeIOHubEnvStatsSuspect_Type = TruthValue
_CfprApComputeIOHubEnvStatsSuspect_Object = MibTableColumn
cfprApComputeIOHubEnvStatsSuspect = _CfprApComputeIOHubEnvStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 5),
    _CfprApComputeIOHubEnvStatsSuspect_Type()
)
cfprApComputeIOHubEnvStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsSuspect.setDescription("Cisco Firepower compute:IOHubEnvStats:suspect managed object property")
_CfprApComputeIOHubEnvStatsTemperature_Type = Integer32
_CfprApComputeIOHubEnvStatsTemperature_Object = MibTableColumn
cfprApComputeIOHubEnvStatsTemperature = _CfprApComputeIOHubEnvStatsTemperature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 6),
    _CfprApComputeIOHubEnvStatsTemperature_Type()
)
cfprApComputeIOHubEnvStatsTemperature.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperature.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperature.setDescription("Cisco Firepower compute:IOHubEnvStats:temperature managed object property")
_CfprApComputeIOHubEnvStatsTemperatureAvg_Type = Integer32
_CfprApComputeIOHubEnvStatsTemperatureAvg_Object = MibTableColumn
cfprApComputeIOHubEnvStatsTemperatureAvg = _CfprApComputeIOHubEnvStatsTemperatureAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 7),
    _CfprApComputeIOHubEnvStatsTemperatureAvg_Type()
)
cfprApComputeIOHubEnvStatsTemperatureAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperatureAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperatureAvg.setDescription("Cisco Firepower compute:IOHubEnvStats:temperatureAvg managed object property")
_CfprApComputeIOHubEnvStatsTemperatureMax_Type = Integer32
_CfprApComputeIOHubEnvStatsTemperatureMax_Object = MibTableColumn
cfprApComputeIOHubEnvStatsTemperatureMax = _CfprApComputeIOHubEnvStatsTemperatureMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 8),
    _CfprApComputeIOHubEnvStatsTemperatureMax_Type()
)
cfprApComputeIOHubEnvStatsTemperatureMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperatureMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperatureMax.setDescription("Cisco Firepower compute:IOHubEnvStats:temperatureMax managed object property")
_CfprApComputeIOHubEnvStatsTemperatureMin_Type = Integer32
_CfprApComputeIOHubEnvStatsTemperatureMin_Object = MibTableColumn
cfprApComputeIOHubEnvStatsTemperatureMin = _CfprApComputeIOHubEnvStatsTemperatureMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 9),
    _CfprApComputeIOHubEnvStatsTemperatureMin_Type()
)
cfprApComputeIOHubEnvStatsTemperatureMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperatureMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTemperatureMin.setDescription("Cisco Firepower compute:IOHubEnvStats:temperatureMin managed object property")
_CfprApComputeIOHubEnvStatsThresholded_Type = CfprApComputeIOHubEnvStatsThresholded
_CfprApComputeIOHubEnvStatsThresholded_Object = MibTableColumn
cfprApComputeIOHubEnvStatsThresholded = _CfprApComputeIOHubEnvStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 10),
    _CfprApComputeIOHubEnvStatsThresholded_Type()
)
cfprApComputeIOHubEnvStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsThresholded.setDescription("Cisco Firepower compute:IOHubEnvStats:thresholded managed object property")
_CfprApComputeIOHubEnvStatsTimeCollected_Type = DateAndTime
_CfprApComputeIOHubEnvStatsTimeCollected_Object = MibTableColumn
cfprApComputeIOHubEnvStatsTimeCollected = _CfprApComputeIOHubEnvStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 11),
    _CfprApComputeIOHubEnvStatsTimeCollected_Type()
)
cfprApComputeIOHubEnvStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsTimeCollected.setDescription("Cisco Firepower compute:IOHubEnvStats:timeCollected managed object property")
_CfprApComputeIOHubEnvStatsUpdate_Type = Gauge32
_CfprApComputeIOHubEnvStatsUpdate_Object = MibTableColumn
cfprApComputeIOHubEnvStatsUpdate = _CfprApComputeIOHubEnvStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 19, 1, 12),
    _CfprApComputeIOHubEnvStatsUpdate_Type()
)
cfprApComputeIOHubEnvStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsUpdate.setDescription("Cisco Firepower compute:IOHubEnvStats:update managed object property")
_CfprApComputeIOHubEnvStatsHistTable_Object = MibTable
cfprApComputeIOHubEnvStatsHistTable = _CfprApComputeIOHubEnvStatsHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20)
)
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTable.setDescription("Cisco Firepower compute:IOHubEnvStatsHist managed object table")
_CfprApComputeIOHubEnvStatsHistEntry_Object = MibTableRow
cfprApComputeIOHubEnvStatsHistEntry = _CfprApComputeIOHubEnvStatsHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1)
)
cfprApComputeIOHubEnvStatsHistEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeIOHubEnvStatsHistInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistEntry.setDescription("Entry for the cfprApComputeIOHubEnvStatsHistTable table.")
_CfprApComputeIOHubEnvStatsHistInstanceId_Type = CfprApManagedObjectId
_CfprApComputeIOHubEnvStatsHistInstanceId_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistInstanceId = _CfprApComputeIOHubEnvStatsHistInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 1),
    _CfprApComputeIOHubEnvStatsHistInstanceId_Type()
)
cfprApComputeIOHubEnvStatsHistInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeIOHubEnvStatsHistDn_Type = CfprApManagedObjectDn
_CfprApComputeIOHubEnvStatsHistDn_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistDn = _CfprApComputeIOHubEnvStatsHistDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 2),
    _CfprApComputeIOHubEnvStatsHistDn_Type()
)
cfprApComputeIOHubEnvStatsHistDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistDn.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:dn managed object property")
_CfprApComputeIOHubEnvStatsHistRn_Type = SnmpAdminString
_CfprApComputeIOHubEnvStatsHistRn_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistRn = _CfprApComputeIOHubEnvStatsHistRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 3),
    _CfprApComputeIOHubEnvStatsHistRn_Type()
)
cfprApComputeIOHubEnvStatsHistRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistRn.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:rn managed object property")
_CfprApComputeIOHubEnvStatsHistId_Type = Unsigned64
_CfprApComputeIOHubEnvStatsHistId_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistId = _CfprApComputeIOHubEnvStatsHistId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 4),
    _CfprApComputeIOHubEnvStatsHistId_Type()
)
cfprApComputeIOHubEnvStatsHistId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistId.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:id managed object property")
_CfprApComputeIOHubEnvStatsHistMostRecent_Type = TruthValue
_CfprApComputeIOHubEnvStatsHistMostRecent_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistMostRecent = _CfprApComputeIOHubEnvStatsHistMostRecent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 5),
    _CfprApComputeIOHubEnvStatsHistMostRecent_Type()
)
cfprApComputeIOHubEnvStatsHistMostRecent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistMostRecent.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistMostRecent.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:mostRecent managed object property")
_CfprApComputeIOHubEnvStatsHistSuspect_Type = TruthValue
_CfprApComputeIOHubEnvStatsHistSuspect_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistSuspect = _CfprApComputeIOHubEnvStatsHistSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 6),
    _CfprApComputeIOHubEnvStatsHistSuspect_Type()
)
cfprApComputeIOHubEnvStatsHistSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistSuspect.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:suspect managed object property")
_CfprApComputeIOHubEnvStatsHistTemperature_Type = Integer32
_CfprApComputeIOHubEnvStatsHistTemperature_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistTemperature = _CfprApComputeIOHubEnvStatsHistTemperature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 7),
    _CfprApComputeIOHubEnvStatsHistTemperature_Type()
)
cfprApComputeIOHubEnvStatsHistTemperature.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperature.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperature.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:temperature managed object property")
_CfprApComputeIOHubEnvStatsHistTemperatureAvg_Type = Integer32
_CfprApComputeIOHubEnvStatsHistTemperatureAvg_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistTemperatureAvg = _CfprApComputeIOHubEnvStatsHistTemperatureAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 8),
    _CfprApComputeIOHubEnvStatsHistTemperatureAvg_Type()
)
cfprApComputeIOHubEnvStatsHistTemperatureAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperatureAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperatureAvg.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:temperatureAvg managed object property")
_CfprApComputeIOHubEnvStatsHistTemperatureMax_Type = Integer32
_CfprApComputeIOHubEnvStatsHistTemperatureMax_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistTemperatureMax = _CfprApComputeIOHubEnvStatsHistTemperatureMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 9),
    _CfprApComputeIOHubEnvStatsHistTemperatureMax_Type()
)
cfprApComputeIOHubEnvStatsHistTemperatureMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperatureMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperatureMax.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:temperatureMax managed object property")
_CfprApComputeIOHubEnvStatsHistTemperatureMin_Type = Integer32
_CfprApComputeIOHubEnvStatsHistTemperatureMin_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistTemperatureMin = _CfprApComputeIOHubEnvStatsHistTemperatureMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 10),
    _CfprApComputeIOHubEnvStatsHistTemperatureMin_Type()
)
cfprApComputeIOHubEnvStatsHistTemperatureMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperatureMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTemperatureMin.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:temperatureMin managed object property")
_CfprApComputeIOHubEnvStatsHistThresholded_Type = CfprApComputeIOHubEnvStatsHistThresholded
_CfprApComputeIOHubEnvStatsHistThresholded_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistThresholded = _CfprApComputeIOHubEnvStatsHistThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 11),
    _CfprApComputeIOHubEnvStatsHistThresholded_Type()
)
cfprApComputeIOHubEnvStatsHistThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistThresholded.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:thresholded managed object property")
_CfprApComputeIOHubEnvStatsHistTimeCollected_Type = DateAndTime
_CfprApComputeIOHubEnvStatsHistTimeCollected_Object = MibTableColumn
cfprApComputeIOHubEnvStatsHistTimeCollected = _CfprApComputeIOHubEnvStatsHistTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 20, 1, 12),
    _CfprApComputeIOHubEnvStatsHistTimeCollected_Type()
)
cfprApComputeIOHubEnvStatsHistTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeIOHubEnvStatsHistTimeCollected.setDescription("Cisco Firepower compute:IOHubEnvStatsHist:timeCollected managed object property")
_CfprApComputeMbPowerStatsTable_Object = MibTable
cfprApComputeMbPowerStatsTable = _CfprApComputeMbPowerStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22)
)
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsTable.setDescription("Cisco Firepower compute:MbPowerStats managed object table")
_CfprApComputeMbPowerStatsEntry_Object = MibTableRow
cfprApComputeMbPowerStatsEntry = _CfprApComputeMbPowerStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1)
)
cfprApComputeMbPowerStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeMbPowerStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsEntry.setDescription("Entry for the cfprApComputeMbPowerStatsTable table.")
_CfprApComputeMbPowerStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputeMbPowerStatsInstanceId_Object = MibTableColumn
cfprApComputeMbPowerStatsInstanceId = _CfprApComputeMbPowerStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 1),
    _CfprApComputeMbPowerStatsInstanceId_Type()
)
cfprApComputeMbPowerStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeMbPowerStatsDn_Type = CfprApManagedObjectDn
_CfprApComputeMbPowerStatsDn_Object = MibTableColumn
cfprApComputeMbPowerStatsDn = _CfprApComputeMbPowerStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 2),
    _CfprApComputeMbPowerStatsDn_Type()
)
cfprApComputeMbPowerStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsDn.setDescription("Cisco Firepower compute:MbPowerStats:dn managed object property")
_CfprApComputeMbPowerStatsRn_Type = SnmpAdminString
_CfprApComputeMbPowerStatsRn_Object = MibTableColumn
cfprApComputeMbPowerStatsRn = _CfprApComputeMbPowerStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 3),
    _CfprApComputeMbPowerStatsRn_Type()
)
cfprApComputeMbPowerStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsRn.setDescription("Cisco Firepower compute:MbPowerStats:rn managed object property")
_CfprApComputeMbPowerStatsConsumedPower_Type = Integer32
_CfprApComputeMbPowerStatsConsumedPower_Object = MibTableColumn
cfprApComputeMbPowerStatsConsumedPower = _CfprApComputeMbPowerStatsConsumedPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 4),
    _CfprApComputeMbPowerStatsConsumedPower_Type()
)
cfprApComputeMbPowerStatsConsumedPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPower.setDescription("Cisco Firepower compute:MbPowerStats:consumedPower managed object property")
_CfprApComputeMbPowerStatsConsumedPowerAvg_Type = Integer32
_CfprApComputeMbPowerStatsConsumedPowerAvg_Object = MibTableColumn
cfprApComputeMbPowerStatsConsumedPowerAvg = _CfprApComputeMbPowerStatsConsumedPowerAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 5),
    _CfprApComputeMbPowerStatsConsumedPowerAvg_Type()
)
cfprApComputeMbPowerStatsConsumedPowerAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPowerAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPowerAvg.setDescription("Cisco Firepower compute:MbPowerStats:consumedPowerAvg managed object property")
_CfprApComputeMbPowerStatsConsumedPowerMax_Type = Integer32
_CfprApComputeMbPowerStatsConsumedPowerMax_Object = MibTableColumn
cfprApComputeMbPowerStatsConsumedPowerMax = _CfprApComputeMbPowerStatsConsumedPowerMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 6),
    _CfprApComputeMbPowerStatsConsumedPowerMax_Type()
)
cfprApComputeMbPowerStatsConsumedPowerMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPowerMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPowerMax.setDescription("Cisco Firepower compute:MbPowerStats:consumedPowerMax managed object property")
_CfprApComputeMbPowerStatsConsumedPowerMin_Type = Integer32
_CfprApComputeMbPowerStatsConsumedPowerMin_Object = MibTableColumn
cfprApComputeMbPowerStatsConsumedPowerMin = _CfprApComputeMbPowerStatsConsumedPowerMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 7),
    _CfprApComputeMbPowerStatsConsumedPowerMin_Type()
)
cfprApComputeMbPowerStatsConsumedPowerMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPowerMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsConsumedPowerMin.setDescription("Cisco Firepower compute:MbPowerStats:consumedPowerMin managed object property")
_CfprApComputeMbPowerStatsInputCurrent_Type = Integer32
_CfprApComputeMbPowerStatsInputCurrent_Object = MibTableColumn
cfprApComputeMbPowerStatsInputCurrent = _CfprApComputeMbPowerStatsInputCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 8),
    _CfprApComputeMbPowerStatsInputCurrent_Type()
)
cfprApComputeMbPowerStatsInputCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrent.setDescription("Cisco Firepower compute:MbPowerStats:inputCurrent managed object property")
_CfprApComputeMbPowerStatsInputCurrentAvg_Type = Integer32
_CfprApComputeMbPowerStatsInputCurrentAvg_Object = MibTableColumn
cfprApComputeMbPowerStatsInputCurrentAvg = _CfprApComputeMbPowerStatsInputCurrentAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 9),
    _CfprApComputeMbPowerStatsInputCurrentAvg_Type()
)
cfprApComputeMbPowerStatsInputCurrentAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrentAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrentAvg.setDescription("Cisco Firepower compute:MbPowerStats:inputCurrentAvg managed object property")
_CfprApComputeMbPowerStatsInputCurrentMax_Type = Integer32
_CfprApComputeMbPowerStatsInputCurrentMax_Object = MibTableColumn
cfprApComputeMbPowerStatsInputCurrentMax = _CfprApComputeMbPowerStatsInputCurrentMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 10),
    _CfprApComputeMbPowerStatsInputCurrentMax_Type()
)
cfprApComputeMbPowerStatsInputCurrentMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrentMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrentMax.setDescription("Cisco Firepower compute:MbPowerStats:inputCurrentMax managed object property")
_CfprApComputeMbPowerStatsInputCurrentMin_Type = Integer32
_CfprApComputeMbPowerStatsInputCurrentMin_Object = MibTableColumn
cfprApComputeMbPowerStatsInputCurrentMin = _CfprApComputeMbPowerStatsInputCurrentMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 11),
    _CfprApComputeMbPowerStatsInputCurrentMin_Type()
)
cfprApComputeMbPowerStatsInputCurrentMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrentMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputCurrentMin.setDescription("Cisco Firepower compute:MbPowerStats:inputCurrentMin managed object property")
_CfprApComputeMbPowerStatsInputVoltage_Type = Integer32
_CfprApComputeMbPowerStatsInputVoltage_Object = MibTableColumn
cfprApComputeMbPowerStatsInputVoltage = _CfprApComputeMbPowerStatsInputVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 12),
    _CfprApComputeMbPowerStatsInputVoltage_Type()
)
cfprApComputeMbPowerStatsInputVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltage.setDescription("Cisco Firepower compute:MbPowerStats:inputVoltage managed object property")
_CfprApComputeMbPowerStatsInputVoltageAvg_Type = Integer32
_CfprApComputeMbPowerStatsInputVoltageAvg_Object = MibTableColumn
cfprApComputeMbPowerStatsInputVoltageAvg = _CfprApComputeMbPowerStatsInputVoltageAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 13),
    _CfprApComputeMbPowerStatsInputVoltageAvg_Type()
)
cfprApComputeMbPowerStatsInputVoltageAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltageAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltageAvg.setDescription("Cisco Firepower compute:MbPowerStats:inputVoltageAvg managed object property")
_CfprApComputeMbPowerStatsInputVoltageMax_Type = Integer32
_CfprApComputeMbPowerStatsInputVoltageMax_Object = MibTableColumn
cfprApComputeMbPowerStatsInputVoltageMax = _CfprApComputeMbPowerStatsInputVoltageMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 14),
    _CfprApComputeMbPowerStatsInputVoltageMax_Type()
)
cfprApComputeMbPowerStatsInputVoltageMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltageMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltageMax.setDescription("Cisco Firepower compute:MbPowerStats:inputVoltageMax managed object property")
_CfprApComputeMbPowerStatsInputVoltageMin_Type = Integer32
_CfprApComputeMbPowerStatsInputVoltageMin_Object = MibTableColumn
cfprApComputeMbPowerStatsInputVoltageMin = _CfprApComputeMbPowerStatsInputVoltageMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 15),
    _CfprApComputeMbPowerStatsInputVoltageMin_Type()
)
cfprApComputeMbPowerStatsInputVoltageMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltageMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsInputVoltageMin.setDescription("Cisco Firepower compute:MbPowerStats:inputVoltageMin managed object property")
_CfprApComputeMbPowerStatsIntervals_Type = Gauge32
_CfprApComputeMbPowerStatsIntervals_Object = MibTableColumn
cfprApComputeMbPowerStatsIntervals = _CfprApComputeMbPowerStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 16),
    _CfprApComputeMbPowerStatsIntervals_Type()
)
cfprApComputeMbPowerStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsIntervals.setDescription("Cisco Firepower compute:MbPowerStats:intervals managed object property")
_CfprApComputeMbPowerStatsSuspect_Type = TruthValue
_CfprApComputeMbPowerStatsSuspect_Object = MibTableColumn
cfprApComputeMbPowerStatsSuspect = _CfprApComputeMbPowerStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 17),
    _CfprApComputeMbPowerStatsSuspect_Type()
)
cfprApComputeMbPowerStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsSuspect.setDescription("Cisco Firepower compute:MbPowerStats:suspect managed object property")
_CfprApComputeMbPowerStatsThresholded_Type = CfprApComputeMbPowerStatsThresholded
_CfprApComputeMbPowerStatsThresholded_Object = MibTableColumn
cfprApComputeMbPowerStatsThresholded = _CfprApComputeMbPowerStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 18),
    _CfprApComputeMbPowerStatsThresholded_Type()
)
cfprApComputeMbPowerStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsThresholded.setDescription("Cisco Firepower compute:MbPowerStats:thresholded managed object property")
_CfprApComputeMbPowerStatsTimeCollected_Type = DateAndTime
_CfprApComputeMbPowerStatsTimeCollected_Object = MibTableColumn
cfprApComputeMbPowerStatsTimeCollected = _CfprApComputeMbPowerStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 19),
    _CfprApComputeMbPowerStatsTimeCollected_Type()
)
cfprApComputeMbPowerStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsTimeCollected.setDescription("Cisco Firepower compute:MbPowerStats:timeCollected managed object property")
_CfprApComputeMbPowerStatsUpdate_Type = Gauge32
_CfprApComputeMbPowerStatsUpdate_Object = MibTableColumn
cfprApComputeMbPowerStatsUpdate = _CfprApComputeMbPowerStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 22, 1, 20),
    _CfprApComputeMbPowerStatsUpdate_Type()
)
cfprApComputeMbPowerStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsUpdate.setDescription("Cisco Firepower compute:MbPowerStats:update managed object property")
_CfprApComputeMbPowerStatsHistTable_Object = MibTable
cfprApComputeMbPowerStatsHistTable = _CfprApComputeMbPowerStatsHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23)
)
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistTable.setDescription("Cisco Firepower compute:MbPowerStatsHist managed object table")
_CfprApComputeMbPowerStatsHistEntry_Object = MibTableRow
cfprApComputeMbPowerStatsHistEntry = _CfprApComputeMbPowerStatsHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1)
)
cfprApComputeMbPowerStatsHistEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeMbPowerStatsHistInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistEntry.setDescription("Entry for the cfprApComputeMbPowerStatsHistTable table.")
_CfprApComputeMbPowerStatsHistInstanceId_Type = CfprApManagedObjectId
_CfprApComputeMbPowerStatsHistInstanceId_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInstanceId = _CfprApComputeMbPowerStatsHistInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 1),
    _CfprApComputeMbPowerStatsHistInstanceId_Type()
)
cfprApComputeMbPowerStatsHistInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeMbPowerStatsHistDn_Type = CfprApManagedObjectDn
_CfprApComputeMbPowerStatsHistDn_Object = MibTableColumn
cfprApComputeMbPowerStatsHistDn = _CfprApComputeMbPowerStatsHistDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 2),
    _CfprApComputeMbPowerStatsHistDn_Type()
)
cfprApComputeMbPowerStatsHistDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistDn.setDescription("Cisco Firepower compute:MbPowerStatsHist:dn managed object property")
_CfprApComputeMbPowerStatsHistRn_Type = SnmpAdminString
_CfprApComputeMbPowerStatsHistRn_Object = MibTableColumn
cfprApComputeMbPowerStatsHistRn = _CfprApComputeMbPowerStatsHistRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 3),
    _CfprApComputeMbPowerStatsHistRn_Type()
)
cfprApComputeMbPowerStatsHistRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistRn.setDescription("Cisco Firepower compute:MbPowerStatsHist:rn managed object property")
_CfprApComputeMbPowerStatsHistConsumedPower_Type = Integer32
_CfprApComputeMbPowerStatsHistConsumedPower_Object = MibTableColumn
cfprApComputeMbPowerStatsHistConsumedPower = _CfprApComputeMbPowerStatsHistConsumedPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 4),
    _CfprApComputeMbPowerStatsHistConsumedPower_Type()
)
cfprApComputeMbPowerStatsHistConsumedPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPower.setDescription("Cisco Firepower compute:MbPowerStatsHist:consumedPower managed object property")
_CfprApComputeMbPowerStatsHistConsumedPowerAvg_Type = Integer32
_CfprApComputeMbPowerStatsHistConsumedPowerAvg_Object = MibTableColumn
cfprApComputeMbPowerStatsHistConsumedPowerAvg = _CfprApComputeMbPowerStatsHistConsumedPowerAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 5),
    _CfprApComputeMbPowerStatsHistConsumedPowerAvg_Type()
)
cfprApComputeMbPowerStatsHistConsumedPowerAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPowerAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPowerAvg.setDescription("Cisco Firepower compute:MbPowerStatsHist:consumedPowerAvg managed object property")
_CfprApComputeMbPowerStatsHistConsumedPowerMax_Type = Integer32
_CfprApComputeMbPowerStatsHistConsumedPowerMax_Object = MibTableColumn
cfprApComputeMbPowerStatsHistConsumedPowerMax = _CfprApComputeMbPowerStatsHistConsumedPowerMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 6),
    _CfprApComputeMbPowerStatsHistConsumedPowerMax_Type()
)
cfprApComputeMbPowerStatsHistConsumedPowerMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPowerMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPowerMax.setDescription("Cisco Firepower compute:MbPowerStatsHist:consumedPowerMax managed object property")
_CfprApComputeMbPowerStatsHistConsumedPowerMin_Type = Integer32
_CfprApComputeMbPowerStatsHistConsumedPowerMin_Object = MibTableColumn
cfprApComputeMbPowerStatsHistConsumedPowerMin = _CfprApComputeMbPowerStatsHistConsumedPowerMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 7),
    _CfprApComputeMbPowerStatsHistConsumedPowerMin_Type()
)
cfprApComputeMbPowerStatsHistConsumedPowerMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPowerMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistConsumedPowerMin.setDescription("Cisco Firepower compute:MbPowerStatsHist:consumedPowerMin managed object property")
_CfprApComputeMbPowerStatsHistId_Type = Unsigned64
_CfprApComputeMbPowerStatsHistId_Object = MibTableColumn
cfprApComputeMbPowerStatsHistId = _CfprApComputeMbPowerStatsHistId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 8),
    _CfprApComputeMbPowerStatsHistId_Type()
)
cfprApComputeMbPowerStatsHistId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistId.setDescription("Cisco Firepower compute:MbPowerStatsHist:id managed object property")
_CfprApComputeMbPowerStatsHistInputCurrent_Type = Integer32
_CfprApComputeMbPowerStatsHistInputCurrent_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputCurrent = _CfprApComputeMbPowerStatsHistInputCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 9),
    _CfprApComputeMbPowerStatsHistInputCurrent_Type()
)
cfprApComputeMbPowerStatsHistInputCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrent.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputCurrent managed object property")
_CfprApComputeMbPowerStatsHistInputCurrentAvg_Type = Integer32
_CfprApComputeMbPowerStatsHistInputCurrentAvg_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputCurrentAvg = _CfprApComputeMbPowerStatsHistInputCurrentAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 10),
    _CfprApComputeMbPowerStatsHistInputCurrentAvg_Type()
)
cfprApComputeMbPowerStatsHistInputCurrentAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrentAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrentAvg.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputCurrentAvg managed object property")
_CfprApComputeMbPowerStatsHistInputCurrentMax_Type = Integer32
_CfprApComputeMbPowerStatsHistInputCurrentMax_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputCurrentMax = _CfprApComputeMbPowerStatsHistInputCurrentMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 11),
    _CfprApComputeMbPowerStatsHistInputCurrentMax_Type()
)
cfprApComputeMbPowerStatsHistInputCurrentMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrentMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrentMax.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputCurrentMax managed object property")
_CfprApComputeMbPowerStatsHistInputCurrentMin_Type = Integer32
_CfprApComputeMbPowerStatsHistInputCurrentMin_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputCurrentMin = _CfprApComputeMbPowerStatsHistInputCurrentMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 12),
    _CfprApComputeMbPowerStatsHistInputCurrentMin_Type()
)
cfprApComputeMbPowerStatsHistInputCurrentMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrentMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputCurrentMin.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputCurrentMin managed object property")
_CfprApComputeMbPowerStatsHistInputVoltage_Type = Integer32
_CfprApComputeMbPowerStatsHistInputVoltage_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputVoltage = _CfprApComputeMbPowerStatsHistInputVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 13),
    _CfprApComputeMbPowerStatsHistInputVoltage_Type()
)
cfprApComputeMbPowerStatsHistInputVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltage.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputVoltage managed object property")
_CfprApComputeMbPowerStatsHistInputVoltageAvg_Type = Integer32
_CfprApComputeMbPowerStatsHistInputVoltageAvg_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputVoltageAvg = _CfprApComputeMbPowerStatsHistInputVoltageAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 14),
    _CfprApComputeMbPowerStatsHistInputVoltageAvg_Type()
)
cfprApComputeMbPowerStatsHistInputVoltageAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltageAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltageAvg.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputVoltageAvg managed object property")
_CfprApComputeMbPowerStatsHistInputVoltageMax_Type = Integer32
_CfprApComputeMbPowerStatsHistInputVoltageMax_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputVoltageMax = _CfprApComputeMbPowerStatsHistInputVoltageMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 15),
    _CfprApComputeMbPowerStatsHistInputVoltageMax_Type()
)
cfprApComputeMbPowerStatsHistInputVoltageMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltageMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltageMax.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputVoltageMax managed object property")
_CfprApComputeMbPowerStatsHistInputVoltageMin_Type = Integer32
_CfprApComputeMbPowerStatsHistInputVoltageMin_Object = MibTableColumn
cfprApComputeMbPowerStatsHistInputVoltageMin = _CfprApComputeMbPowerStatsHistInputVoltageMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 16),
    _CfprApComputeMbPowerStatsHistInputVoltageMin_Type()
)
cfprApComputeMbPowerStatsHistInputVoltageMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltageMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistInputVoltageMin.setDescription("Cisco Firepower compute:MbPowerStatsHist:inputVoltageMin managed object property")
_CfprApComputeMbPowerStatsHistMostRecent_Type = TruthValue
_CfprApComputeMbPowerStatsHistMostRecent_Object = MibTableColumn
cfprApComputeMbPowerStatsHistMostRecent = _CfprApComputeMbPowerStatsHistMostRecent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 17),
    _CfprApComputeMbPowerStatsHistMostRecent_Type()
)
cfprApComputeMbPowerStatsHistMostRecent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistMostRecent.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistMostRecent.setDescription("Cisco Firepower compute:MbPowerStatsHist:mostRecent managed object property")
_CfprApComputeMbPowerStatsHistSuspect_Type = TruthValue
_CfprApComputeMbPowerStatsHistSuspect_Object = MibTableColumn
cfprApComputeMbPowerStatsHistSuspect = _CfprApComputeMbPowerStatsHistSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 18),
    _CfprApComputeMbPowerStatsHistSuspect_Type()
)
cfprApComputeMbPowerStatsHistSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistSuspect.setDescription("Cisco Firepower compute:MbPowerStatsHist:suspect managed object property")
_CfprApComputeMbPowerStatsHistThresholded_Type = CfprApComputeMbPowerStatsHistThresholded
_CfprApComputeMbPowerStatsHistThresholded_Object = MibTableColumn
cfprApComputeMbPowerStatsHistThresholded = _CfprApComputeMbPowerStatsHistThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 19),
    _CfprApComputeMbPowerStatsHistThresholded_Type()
)
cfprApComputeMbPowerStatsHistThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistThresholded.setDescription("Cisco Firepower compute:MbPowerStatsHist:thresholded managed object property")
_CfprApComputeMbPowerStatsHistTimeCollected_Type = DateAndTime
_CfprApComputeMbPowerStatsHistTimeCollected_Object = MibTableColumn
cfprApComputeMbPowerStatsHistTimeCollected = _CfprApComputeMbPowerStatsHistTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 23, 1, 20),
    _CfprApComputeMbPowerStatsHistTimeCollected_Type()
)
cfprApComputeMbPowerStatsHistTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbPowerStatsHistTimeCollected.setDescription("Cisco Firepower compute:MbPowerStatsHist:timeCollected managed object property")
_CfprApComputeMbTempStatsTable_Object = MibTable
cfprApComputeMbTempStatsTable = _CfprApComputeMbTempStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24)
)
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsTable.setDescription("Cisco Firepower compute:MbTempStats managed object table")
_CfprApComputeMbTempStatsEntry_Object = MibTableRow
cfprApComputeMbTempStatsEntry = _CfprApComputeMbTempStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1)
)
cfprApComputeMbTempStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeMbTempStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsEntry.setDescription("Entry for the cfprApComputeMbTempStatsTable table.")
_CfprApComputeMbTempStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputeMbTempStatsInstanceId_Object = MibTableColumn
cfprApComputeMbTempStatsInstanceId = _CfprApComputeMbTempStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 1),
    _CfprApComputeMbTempStatsInstanceId_Type()
)
cfprApComputeMbTempStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeMbTempStatsDn_Type = CfprApManagedObjectDn
_CfprApComputeMbTempStatsDn_Object = MibTableColumn
cfprApComputeMbTempStatsDn = _CfprApComputeMbTempStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 2),
    _CfprApComputeMbTempStatsDn_Type()
)
cfprApComputeMbTempStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsDn.setDescription("Cisco Firepower compute:MbTempStats:dn managed object property")
_CfprApComputeMbTempStatsRn_Type = SnmpAdminString
_CfprApComputeMbTempStatsRn_Object = MibTableColumn
cfprApComputeMbTempStatsRn = _CfprApComputeMbTempStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 3),
    _CfprApComputeMbTempStatsRn_Type()
)
cfprApComputeMbTempStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsRn.setDescription("Cisco Firepower compute:MbTempStats:rn managed object property")
_CfprApComputeMbTempStatsFmTempSenIo_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenIo_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenIo = _CfprApComputeMbTempStatsFmTempSenIo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 4),
    _CfprApComputeMbTempStatsFmTempSenIo_Type()
)
cfprApComputeMbTempStatsFmTempSenIo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIo.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIo.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenIo managed object property")
_CfprApComputeMbTempStatsFmTempSenIoAvg_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenIoAvg_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenIoAvg = _CfprApComputeMbTempStatsFmTempSenIoAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 5),
    _CfprApComputeMbTempStatsFmTempSenIoAvg_Type()
)
cfprApComputeMbTempStatsFmTempSenIoAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIoAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIoAvg.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenIoAvg managed object property")
_CfprApComputeMbTempStatsFmTempSenIoMax_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenIoMax_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenIoMax = _CfprApComputeMbTempStatsFmTempSenIoMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 6),
    _CfprApComputeMbTempStatsFmTempSenIoMax_Type()
)
cfprApComputeMbTempStatsFmTempSenIoMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIoMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIoMax.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenIoMax managed object property")
_CfprApComputeMbTempStatsFmTempSenIoMin_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenIoMin_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenIoMin = _CfprApComputeMbTempStatsFmTempSenIoMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 7),
    _CfprApComputeMbTempStatsFmTempSenIoMin_Type()
)
cfprApComputeMbTempStatsFmTempSenIoMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIoMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenIoMin.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenIoMin managed object property")
_CfprApComputeMbTempStatsFmTempSenRear_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRear_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRear = _CfprApComputeMbTempStatsFmTempSenRear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 8),
    _CfprApComputeMbTempStatsFmTempSenRear_Type()
)
cfprApComputeMbTempStatsFmTempSenRear.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRear.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRear.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRear managed object property")
_CfprApComputeMbTempStatsFmTempSenRearAvg_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearAvg_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearAvg = _CfprApComputeMbTempStatsFmTempSenRearAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 9),
    _CfprApComputeMbTempStatsFmTempSenRearAvg_Type()
)
cfprApComputeMbTempStatsFmTempSenRearAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearAvg.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearAvg managed object property")
_CfprApComputeMbTempStatsFmTempSenRearL_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearL_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearL = _CfprApComputeMbTempStatsFmTempSenRearL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 10),
    _CfprApComputeMbTempStatsFmTempSenRearL_Type()
)
cfprApComputeMbTempStatsFmTempSenRearL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearL.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearL.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearL managed object property")
_CfprApComputeMbTempStatsFmTempSenRearLAvg_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearLAvg_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearLAvg = _CfprApComputeMbTempStatsFmTempSenRearLAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 11),
    _CfprApComputeMbTempStatsFmTempSenRearLAvg_Type()
)
cfprApComputeMbTempStatsFmTempSenRearLAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearLAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearLAvg.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearLAvg managed object property")
_CfprApComputeMbTempStatsFmTempSenRearLMax_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearLMax_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearLMax = _CfprApComputeMbTempStatsFmTempSenRearLMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 12),
    _CfprApComputeMbTempStatsFmTempSenRearLMax_Type()
)
cfprApComputeMbTempStatsFmTempSenRearLMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearLMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearLMax.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearLMax managed object property")
_CfprApComputeMbTempStatsFmTempSenRearLMin_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearLMin_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearLMin = _CfprApComputeMbTempStatsFmTempSenRearLMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 13),
    _CfprApComputeMbTempStatsFmTempSenRearLMin_Type()
)
cfprApComputeMbTempStatsFmTempSenRearLMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearLMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearLMin.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearLMin managed object property")
_CfprApComputeMbTempStatsFmTempSenRearMax_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearMax_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearMax = _CfprApComputeMbTempStatsFmTempSenRearMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 14),
    _CfprApComputeMbTempStatsFmTempSenRearMax_Type()
)
cfprApComputeMbTempStatsFmTempSenRearMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearMax.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearMax managed object property")
_CfprApComputeMbTempStatsFmTempSenRearMin_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearMin_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearMin = _CfprApComputeMbTempStatsFmTempSenRearMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 15),
    _CfprApComputeMbTempStatsFmTempSenRearMin_Type()
)
cfprApComputeMbTempStatsFmTempSenRearMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearMin.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearMin managed object property")
_CfprApComputeMbTempStatsFmTempSenRearR_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearR_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearR = _CfprApComputeMbTempStatsFmTempSenRearR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 16),
    _CfprApComputeMbTempStatsFmTempSenRearR_Type()
)
cfprApComputeMbTempStatsFmTempSenRearR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearR.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearR.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearR managed object property")
_CfprApComputeMbTempStatsFmTempSenRearRAvg_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearRAvg_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearRAvg = _CfprApComputeMbTempStatsFmTempSenRearRAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 17),
    _CfprApComputeMbTempStatsFmTempSenRearRAvg_Type()
)
cfprApComputeMbTempStatsFmTempSenRearRAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearRAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearRAvg.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearRAvg managed object property")
_CfprApComputeMbTempStatsFmTempSenRearRMax_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearRMax_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearRMax = _CfprApComputeMbTempStatsFmTempSenRearRMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 18),
    _CfprApComputeMbTempStatsFmTempSenRearRMax_Type()
)
cfprApComputeMbTempStatsFmTempSenRearRMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearRMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearRMax.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearRMax managed object property")
_CfprApComputeMbTempStatsFmTempSenRearRMin_Type = Integer32
_CfprApComputeMbTempStatsFmTempSenRearRMin_Object = MibTableColumn
cfprApComputeMbTempStatsFmTempSenRearRMin = _CfprApComputeMbTempStatsFmTempSenRearRMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 19),
    _CfprApComputeMbTempStatsFmTempSenRearRMin_Type()
)
cfprApComputeMbTempStatsFmTempSenRearRMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearRMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsFmTempSenRearRMin.setDescription("Cisco Firepower compute:MbTempStats:fmTempSenRearRMin managed object property")
_CfprApComputeMbTempStatsIntervals_Type = Gauge32
_CfprApComputeMbTempStatsIntervals_Object = MibTableColumn
cfprApComputeMbTempStatsIntervals = _CfprApComputeMbTempStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 20),
    _CfprApComputeMbTempStatsIntervals_Type()
)
cfprApComputeMbTempStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsIntervals.setDescription("Cisco Firepower compute:MbTempStats:intervals managed object property")
_CfprApComputeMbTempStatsSuspect_Type = TruthValue
_CfprApComputeMbTempStatsSuspect_Object = MibTableColumn
cfprApComputeMbTempStatsSuspect = _CfprApComputeMbTempStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 21),
    _CfprApComputeMbTempStatsSuspect_Type()
)
cfprApComputeMbTempStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsSuspect.setDescription("Cisco Firepower compute:MbTempStats:suspect managed object property")
_CfprApComputeMbTempStatsThresholded_Type = CfprApComputeMbTempStatsThresholded
_CfprApComputeMbTempStatsThresholded_Object = MibTableColumn
cfprApComputeMbTempStatsThresholded = _CfprApComputeMbTempStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 22),
    _CfprApComputeMbTempStatsThresholded_Type()
)
cfprApComputeMbTempStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsThresholded.setDescription("Cisco Firepower compute:MbTempStats:thresholded managed object property")
_CfprApComputeMbTempStatsTimeCollected_Type = DateAndTime
_CfprApComputeMbTempStatsTimeCollected_Object = MibTableColumn
cfprApComputeMbTempStatsTimeCollected = _CfprApComputeMbTempStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 23),
    _CfprApComputeMbTempStatsTimeCollected_Type()
)
cfprApComputeMbTempStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsTimeCollected.setDescription("Cisco Firepower compute:MbTempStats:timeCollected managed object property")
_CfprApComputeMbTempStatsUpdate_Type = Gauge32
_CfprApComputeMbTempStatsUpdate_Object = MibTableColumn
cfprApComputeMbTempStatsUpdate = _CfprApComputeMbTempStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 24, 1, 24),
    _CfprApComputeMbTempStatsUpdate_Type()
)
cfprApComputeMbTempStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsUpdate.setDescription("Cisco Firepower compute:MbTempStats:update managed object property")
_CfprApComputeMbTempStatsHistTable_Object = MibTable
cfprApComputeMbTempStatsHistTable = _CfprApComputeMbTempStatsHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25)
)
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistTable.setDescription("Cisco Firepower compute:MbTempStatsHist managed object table")
_CfprApComputeMbTempStatsHistEntry_Object = MibTableRow
cfprApComputeMbTempStatsHistEntry = _CfprApComputeMbTempStatsHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1)
)
cfprApComputeMbTempStatsHistEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeMbTempStatsHistInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistEntry.setDescription("Entry for the cfprApComputeMbTempStatsHistTable table.")
_CfprApComputeMbTempStatsHistInstanceId_Type = CfprApManagedObjectId
_CfprApComputeMbTempStatsHistInstanceId_Object = MibTableColumn
cfprApComputeMbTempStatsHistInstanceId = _CfprApComputeMbTempStatsHistInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 1),
    _CfprApComputeMbTempStatsHistInstanceId_Type()
)
cfprApComputeMbTempStatsHistInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeMbTempStatsHistDn_Type = CfprApManagedObjectDn
_CfprApComputeMbTempStatsHistDn_Object = MibTableColumn
cfprApComputeMbTempStatsHistDn = _CfprApComputeMbTempStatsHistDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 2),
    _CfprApComputeMbTempStatsHistDn_Type()
)
cfprApComputeMbTempStatsHistDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistDn.setDescription("Cisco Firepower compute:MbTempStatsHist:dn managed object property")
_CfprApComputeMbTempStatsHistRn_Type = SnmpAdminString
_CfprApComputeMbTempStatsHistRn_Object = MibTableColumn
cfprApComputeMbTempStatsHistRn = _CfprApComputeMbTempStatsHistRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 3),
    _CfprApComputeMbTempStatsHistRn_Type()
)
cfprApComputeMbTempStatsHistRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistRn.setDescription("Cisco Firepower compute:MbTempStatsHist:rn managed object property")
_CfprApComputeMbTempStatsHistFmTempSenIo_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenIo_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenIo = _CfprApComputeMbTempStatsHistFmTempSenIo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 4),
    _CfprApComputeMbTempStatsHistFmTempSenIo_Type()
)
cfprApComputeMbTempStatsHistFmTempSenIo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIo.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIo.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenIo managed object property")
_CfprApComputeMbTempStatsHistFmTempSenIoAvg_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenIoAvg_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenIoAvg = _CfprApComputeMbTempStatsHistFmTempSenIoAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 5),
    _CfprApComputeMbTempStatsHistFmTempSenIoAvg_Type()
)
cfprApComputeMbTempStatsHistFmTempSenIoAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIoAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIoAvg.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenIoAvg managed object property")
_CfprApComputeMbTempStatsHistFmTempSenIoMax_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenIoMax_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenIoMax = _CfprApComputeMbTempStatsHistFmTempSenIoMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 6),
    _CfprApComputeMbTempStatsHistFmTempSenIoMax_Type()
)
cfprApComputeMbTempStatsHistFmTempSenIoMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIoMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIoMax.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenIoMax managed object property")
_CfprApComputeMbTempStatsHistFmTempSenIoMin_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenIoMin_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenIoMin = _CfprApComputeMbTempStatsHistFmTempSenIoMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 7),
    _CfprApComputeMbTempStatsHistFmTempSenIoMin_Type()
)
cfprApComputeMbTempStatsHistFmTempSenIoMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIoMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenIoMin.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenIoMin managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRear_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRear_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRear = _CfprApComputeMbTempStatsHistFmTempSenRear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 8),
    _CfprApComputeMbTempStatsHistFmTempSenRear_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRear.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRear.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRear.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRear managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearAvg_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearAvg_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearAvg = _CfprApComputeMbTempStatsHistFmTempSenRearAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 9),
    _CfprApComputeMbTempStatsHistFmTempSenRearAvg_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearAvg.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearAvg managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearL_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearL_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearL = _CfprApComputeMbTempStatsHistFmTempSenRearL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 10),
    _CfprApComputeMbTempStatsHistFmTempSenRearL_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearL.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearL.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearL managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearLAvg_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearLAvg_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearLAvg = _CfprApComputeMbTempStatsHistFmTempSenRearLAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 11),
    _CfprApComputeMbTempStatsHistFmTempSenRearLAvg_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearLAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearLAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearLAvg.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearLAvg managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearLMax_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearLMax_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearLMax = _CfprApComputeMbTempStatsHistFmTempSenRearLMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 12),
    _CfprApComputeMbTempStatsHistFmTempSenRearLMax_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearLMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearLMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearLMax.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearLMax managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearLMin_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearLMin_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearLMin = _CfprApComputeMbTempStatsHistFmTempSenRearLMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 13),
    _CfprApComputeMbTempStatsHistFmTempSenRearLMin_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearLMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearLMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearLMin.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearLMin managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearMax_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearMax_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearMax = _CfprApComputeMbTempStatsHistFmTempSenRearMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 14),
    _CfprApComputeMbTempStatsHistFmTempSenRearMax_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearMax.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearMax managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearMin_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearMin_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearMin = _CfprApComputeMbTempStatsHistFmTempSenRearMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 15),
    _CfprApComputeMbTempStatsHistFmTempSenRearMin_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearMin.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearMin managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearR_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearR_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearR = _CfprApComputeMbTempStatsHistFmTempSenRearR_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 16),
    _CfprApComputeMbTempStatsHistFmTempSenRearR_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearR.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearR.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearR managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearRAvg_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearRAvg_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearRAvg = _CfprApComputeMbTempStatsHistFmTempSenRearRAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 17),
    _CfprApComputeMbTempStatsHistFmTempSenRearRAvg_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearRAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearRAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearRAvg.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearRAvg managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearRMax_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearRMax_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearRMax = _CfprApComputeMbTempStatsHistFmTempSenRearRMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 18),
    _CfprApComputeMbTempStatsHistFmTempSenRearRMax_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearRMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearRMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearRMax.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearRMax managed object property")
_CfprApComputeMbTempStatsHistFmTempSenRearRMin_Type = Integer32
_CfprApComputeMbTempStatsHistFmTempSenRearRMin_Object = MibTableColumn
cfprApComputeMbTempStatsHistFmTempSenRearRMin = _CfprApComputeMbTempStatsHistFmTempSenRearRMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 19),
    _CfprApComputeMbTempStatsHistFmTempSenRearRMin_Type()
)
cfprApComputeMbTempStatsHistFmTempSenRearRMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearRMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistFmTempSenRearRMin.setDescription("Cisco Firepower compute:MbTempStatsHist:fmTempSenRearRMin managed object property")
_CfprApComputeMbTempStatsHistId_Type = Unsigned64
_CfprApComputeMbTempStatsHistId_Object = MibTableColumn
cfprApComputeMbTempStatsHistId = _CfprApComputeMbTempStatsHistId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 20),
    _CfprApComputeMbTempStatsHistId_Type()
)
cfprApComputeMbTempStatsHistId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistId.setDescription("Cisco Firepower compute:MbTempStatsHist:id managed object property")
_CfprApComputeMbTempStatsHistMostRecent_Type = TruthValue
_CfprApComputeMbTempStatsHistMostRecent_Object = MibTableColumn
cfprApComputeMbTempStatsHistMostRecent = _CfprApComputeMbTempStatsHistMostRecent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 21),
    _CfprApComputeMbTempStatsHistMostRecent_Type()
)
cfprApComputeMbTempStatsHistMostRecent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistMostRecent.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistMostRecent.setDescription("Cisco Firepower compute:MbTempStatsHist:mostRecent managed object property")
_CfprApComputeMbTempStatsHistSuspect_Type = TruthValue
_CfprApComputeMbTempStatsHistSuspect_Object = MibTableColumn
cfprApComputeMbTempStatsHistSuspect = _CfprApComputeMbTempStatsHistSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 22),
    _CfprApComputeMbTempStatsHistSuspect_Type()
)
cfprApComputeMbTempStatsHistSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistSuspect.setDescription("Cisco Firepower compute:MbTempStatsHist:suspect managed object property")
_CfprApComputeMbTempStatsHistThresholded_Type = CfprApComputeMbTempStatsHistThresholded
_CfprApComputeMbTempStatsHistThresholded_Object = MibTableColumn
cfprApComputeMbTempStatsHistThresholded = _CfprApComputeMbTempStatsHistThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 23),
    _CfprApComputeMbTempStatsHistThresholded_Type()
)
cfprApComputeMbTempStatsHistThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistThresholded.setDescription("Cisco Firepower compute:MbTempStatsHist:thresholded managed object property")
_CfprApComputeMbTempStatsHistTimeCollected_Type = DateAndTime
_CfprApComputeMbTempStatsHistTimeCollected_Object = MibTableColumn
cfprApComputeMbTempStatsHistTimeCollected = _CfprApComputeMbTempStatsHistTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 25, 1, 24),
    _CfprApComputeMbTempStatsHistTimeCollected_Type()
)
cfprApComputeMbTempStatsHistTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMbTempStatsHistTimeCollected.setDescription("Cisco Firepower compute:MbTempStatsHist:timeCollected managed object property")
_CfprApComputeMemoryConfigPolicyTable_Object = MibTable
cfprApComputeMemoryConfigPolicyTable = _CfprApComputeMemoryConfigPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26)
)
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyTable.setDescription("Cisco Firepower compute:MemoryConfigPolicy managed object table")
_CfprApComputeMemoryConfigPolicyEntry_Object = MibTableRow
cfprApComputeMemoryConfigPolicyEntry = _CfprApComputeMemoryConfigPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1)
)
cfprApComputeMemoryConfigPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeMemoryConfigPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyEntry.setDescription("Entry for the cfprApComputeMemoryConfigPolicyTable table.")
_CfprApComputeMemoryConfigPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeMemoryConfigPolicyInstanceId_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyInstanceId = _CfprApComputeMemoryConfigPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 1),
    _CfprApComputeMemoryConfigPolicyInstanceId_Type()
)
cfprApComputeMemoryConfigPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeMemoryConfigPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeMemoryConfigPolicyDn_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyDn = _CfprApComputeMemoryConfigPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 2),
    _CfprApComputeMemoryConfigPolicyDn_Type()
)
cfprApComputeMemoryConfigPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyDn.setDescription("Cisco Firepower compute:MemoryConfigPolicy:dn managed object property")
_CfprApComputeMemoryConfigPolicyRn_Type = SnmpAdminString
_CfprApComputeMemoryConfigPolicyRn_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyRn = _CfprApComputeMemoryConfigPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 3),
    _CfprApComputeMemoryConfigPolicyRn_Type()
)
cfprApComputeMemoryConfigPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyRn.setDescription("Cisco Firepower compute:MemoryConfigPolicy:rn managed object property")
_CfprApComputeMemoryConfigPolicyBlackListing_Type = CfprApComputeBlackListing
_CfprApComputeMemoryConfigPolicyBlackListing_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyBlackListing = _CfprApComputeMemoryConfigPolicyBlackListing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 4),
    _CfprApComputeMemoryConfigPolicyBlackListing_Type()
)
cfprApComputeMemoryConfigPolicyBlackListing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyBlackListing.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyBlackListing.setDescription("Cisco Firepower compute:MemoryConfigPolicy:blackListing managed object property")
_CfprApComputeMemoryConfigPolicyDescr_Type = SnmpAdminString
_CfprApComputeMemoryConfigPolicyDescr_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyDescr = _CfprApComputeMemoryConfigPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 5),
    _CfprApComputeMemoryConfigPolicyDescr_Type()
)
cfprApComputeMemoryConfigPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyDescr.setDescription("Cisco Firepower compute:MemoryConfigPolicy:descr managed object property")
_CfprApComputeMemoryConfigPolicyIntId_Type = SnmpAdminString
_CfprApComputeMemoryConfigPolicyIntId_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyIntId = _CfprApComputeMemoryConfigPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 6),
    _CfprApComputeMemoryConfigPolicyIntId_Type()
)
cfprApComputeMemoryConfigPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyIntId.setDescription("Cisco Firepower compute:MemoryConfigPolicy:intId managed object property")
_CfprApComputeMemoryConfigPolicyName_Type = SnmpAdminString
_CfprApComputeMemoryConfigPolicyName_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyName = _CfprApComputeMemoryConfigPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 7),
    _CfprApComputeMemoryConfigPolicyName_Type()
)
cfprApComputeMemoryConfigPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyName.setDescription("Cisco Firepower compute:MemoryConfigPolicy:name managed object property")
_CfprApComputeMemoryConfigPolicyPolicyLevel_Type = Gauge32
_CfprApComputeMemoryConfigPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyPolicyLevel = _CfprApComputeMemoryConfigPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 8),
    _CfprApComputeMemoryConfigPolicyPolicyLevel_Type()
)
cfprApComputeMemoryConfigPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyPolicyLevel.setDescription("Cisco Firepower compute:MemoryConfigPolicy:policyLevel managed object property")
_CfprApComputeMemoryConfigPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeMemoryConfigPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeMemoryConfigPolicyPolicyOwner = _CfprApComputeMemoryConfigPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 26, 1, 9),
    _CfprApComputeMemoryConfigPolicyPolicyOwner_Type()
)
cfprApComputeMemoryConfigPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigPolicyPolicyOwner.setDescription("Cisco Firepower compute:MemoryConfigPolicy:policyOwner managed object property")
_CfprApComputeMemoryConfigurationTable_Object = MibTable
cfprApComputeMemoryConfigurationTable = _CfprApComputeMemoryConfigurationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 27)
)
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationTable.setDescription("Cisco Firepower compute:MemoryConfiguration managed object table")
_CfprApComputeMemoryConfigurationEntry_Object = MibTableRow
cfprApComputeMemoryConfigurationEntry = _CfprApComputeMemoryConfigurationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 27, 1)
)
cfprApComputeMemoryConfigurationEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeMemoryConfigurationInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationEntry.setDescription("Entry for the cfprApComputeMemoryConfigurationTable table.")
_CfprApComputeMemoryConfigurationInstanceId_Type = CfprApManagedObjectId
_CfprApComputeMemoryConfigurationInstanceId_Object = MibTableColumn
cfprApComputeMemoryConfigurationInstanceId = _CfprApComputeMemoryConfigurationInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 27, 1, 1),
    _CfprApComputeMemoryConfigurationInstanceId_Type()
)
cfprApComputeMemoryConfigurationInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeMemoryConfigurationDn_Type = CfprApManagedObjectDn
_CfprApComputeMemoryConfigurationDn_Object = MibTableColumn
cfprApComputeMemoryConfigurationDn = _CfprApComputeMemoryConfigurationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 27, 1, 2),
    _CfprApComputeMemoryConfigurationDn_Type()
)
cfprApComputeMemoryConfigurationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationDn.setDescription("Cisco Firepower compute:MemoryConfiguration:dn managed object property")
_CfprApComputeMemoryConfigurationRn_Type = SnmpAdminString
_CfprApComputeMemoryConfigurationRn_Object = MibTableColumn
cfprApComputeMemoryConfigurationRn = _CfprApComputeMemoryConfigurationRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 27, 1, 3),
    _CfprApComputeMemoryConfigurationRn_Type()
)
cfprApComputeMemoryConfigurationRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationRn.setDescription("Cisco Firepower compute:MemoryConfiguration:rn managed object property")
_CfprApComputeMemoryConfigurationAdminMemoryState_Type = CfprApComputeAdminMemoryState
_CfprApComputeMemoryConfigurationAdminMemoryState_Object = MibTableColumn
cfprApComputeMemoryConfigurationAdminMemoryState = _CfprApComputeMemoryConfigurationAdminMemoryState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 27, 1, 4),
    _CfprApComputeMemoryConfigurationAdminMemoryState_Type()
)
cfprApComputeMemoryConfigurationAdminMemoryState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationAdminMemoryState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationAdminMemoryState.setDescription("Cisco Firepower compute:MemoryConfiguration:adminMemoryState managed object property")
_CfprApComputeMemoryConfigurationBlackListing_Type = CfprApComputeBlackListing
_CfprApComputeMemoryConfigurationBlackListing_Object = MibTableColumn
cfprApComputeMemoryConfigurationBlackListing = _CfprApComputeMemoryConfigurationBlackListing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 27, 1, 5),
    _CfprApComputeMemoryConfigurationBlackListing_Type()
)
cfprApComputeMemoryConfigurationBlackListing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationBlackListing.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryConfigurationBlackListing.setDescription("Cisco Firepower compute:MemoryConfiguration:blackListing managed object property")
_CfprApComputeMemoryUnitConstraintDefTable_Object = MibTable
cfprApComputeMemoryUnitConstraintDefTable = _CfprApComputeMemoryUnitConstraintDefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28)
)
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefTable.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef managed object table")
_CfprApComputeMemoryUnitConstraintDefEntry_Object = MibTableRow
cfprApComputeMemoryUnitConstraintDefEntry = _CfprApComputeMemoryUnitConstraintDefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1)
)
cfprApComputeMemoryUnitConstraintDefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeMemoryUnitConstraintDefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefEntry.setDescription("Entry for the cfprApComputeMemoryUnitConstraintDefTable table.")
_CfprApComputeMemoryUnitConstraintDefInstanceId_Type = CfprApManagedObjectId
_CfprApComputeMemoryUnitConstraintDefInstanceId_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefInstanceId = _CfprApComputeMemoryUnitConstraintDefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 1),
    _CfprApComputeMemoryUnitConstraintDefInstanceId_Type()
)
cfprApComputeMemoryUnitConstraintDefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeMemoryUnitConstraintDefDn_Type = CfprApManagedObjectDn
_CfprApComputeMemoryUnitConstraintDefDn_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefDn = _CfprApComputeMemoryUnitConstraintDefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 2),
    _CfprApComputeMemoryUnitConstraintDefDn_Type()
)
cfprApComputeMemoryUnitConstraintDefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefDn.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:dn managed object property")
_CfprApComputeMemoryUnitConstraintDefRn_Type = SnmpAdminString
_CfprApComputeMemoryUnitConstraintDefRn_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefRn = _CfprApComputeMemoryUnitConstraintDefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 3),
    _CfprApComputeMemoryUnitConstraintDefRn_Type()
)
cfprApComputeMemoryUnitConstraintDefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefRn.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:rn managed object property")
_CfprApComputeMemoryUnitConstraintDefDescr_Type = SnmpAdminString
_CfprApComputeMemoryUnitConstraintDefDescr_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefDescr = _CfprApComputeMemoryUnitConstraintDefDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 4),
    _CfprApComputeMemoryUnitConstraintDefDescr_Type()
)
cfprApComputeMemoryUnitConstraintDefDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefDescr.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:descr managed object property")
_CfprApComputeMemoryUnitConstraintDefIntId_Type = SnmpAdminString
_CfprApComputeMemoryUnitConstraintDefIntId_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefIntId = _CfprApComputeMemoryUnitConstraintDefIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 5),
    _CfprApComputeMemoryUnitConstraintDefIntId_Type()
)
cfprApComputeMemoryUnitConstraintDefIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefIntId.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:intId managed object property")
_CfprApComputeMemoryUnitConstraintDefName_Type = SnmpAdminString
_CfprApComputeMemoryUnitConstraintDefName_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefName = _CfprApComputeMemoryUnitConstraintDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 6),
    _CfprApComputeMemoryUnitConstraintDefName_Type()
)
cfprApComputeMemoryUnitConstraintDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefName.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:name managed object property")
_CfprApComputeMemoryUnitConstraintDefPolicyLevel_Type = Gauge32
_CfprApComputeMemoryUnitConstraintDefPolicyLevel_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefPolicyLevel = _CfprApComputeMemoryUnitConstraintDefPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 7),
    _CfprApComputeMemoryUnitConstraintDefPolicyLevel_Type()
)
cfprApComputeMemoryUnitConstraintDefPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefPolicyLevel.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:policyLevel managed object property")
_CfprApComputeMemoryUnitConstraintDefPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeMemoryUnitConstraintDefPolicyOwner_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefPolicyOwner = _CfprApComputeMemoryUnitConstraintDefPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 8),
    _CfprApComputeMemoryUnitConstraintDefPolicyOwner_Type()
)
cfprApComputeMemoryUnitConstraintDefPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefPolicyOwner.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:policyOwner managed object property")
_CfprApComputeMemoryUnitConstraintDefRevisionModifier_Type = SnmpAdminString
_CfprApComputeMemoryUnitConstraintDefRevisionModifier_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefRevisionModifier = _CfprApComputeMemoryUnitConstraintDefRevisionModifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 9),
    _CfprApComputeMemoryUnitConstraintDefRevisionModifier_Type()
)
cfprApComputeMemoryUnitConstraintDefRevisionModifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefRevisionModifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefRevisionModifier.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:revisionModifier managed object property")
_CfprApComputeMemoryUnitConstraintDefType_Type = CfprApComputeMemoryUnitConstraintType
_CfprApComputeMemoryUnitConstraintDefType_Object = MibTableColumn
cfprApComputeMemoryUnitConstraintDefType = _CfprApComputeMemoryUnitConstraintDefType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 28, 1, 10),
    _CfprApComputeMemoryUnitConstraintDefType_Type()
)
cfprApComputeMemoryUnitConstraintDefType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeMemoryUnitConstraintDefType.setDescription("Cisco Firepower compute:MemoryUnitConstraintDef:type managed object property")
_CfprApComputeNpuTable_Object = MibTable
cfprApComputeNpuTable = _CfprApComputeNpuTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29)
)
if mibBuilder.loadTexts:
    cfprApComputeNpuTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuTable.setDescription("Cisco Firepower compute:Npu managed object table")
_CfprApComputeNpuEntry_Object = MibTableRow
cfprApComputeNpuEntry = _CfprApComputeNpuEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1)
)
cfprApComputeNpuEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeNpuInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeNpuEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuEntry.setDescription("Entry for the cfprApComputeNpuTable table.")
_CfprApComputeNpuInstanceId_Type = CfprApManagedObjectId
_CfprApComputeNpuInstanceId_Object = MibTableColumn
cfprApComputeNpuInstanceId = _CfprApComputeNpuInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 1),
    _CfprApComputeNpuInstanceId_Type()
)
cfprApComputeNpuInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeNpuInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeNpuDn_Type = CfprApManagedObjectDn
_CfprApComputeNpuDn_Object = MibTableColumn
cfprApComputeNpuDn = _CfprApComputeNpuDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 2),
    _CfprApComputeNpuDn_Type()
)
cfprApComputeNpuDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuDn.setDescription("Cisco Firepower compute:Npu:dn managed object property")
_CfprApComputeNpuRn_Type = SnmpAdminString
_CfprApComputeNpuRn_Object = MibTableColumn
cfprApComputeNpuRn = _CfprApComputeNpuRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 3),
    _CfprApComputeNpuRn_Type()
)
cfprApComputeNpuRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuRn.setDescription("Cisco Firepower compute:Npu:rn managed object property")
_CfprApComputeNpuId_Type = Gauge32
_CfprApComputeNpuId_Object = MibTableColumn
cfprApComputeNpuId = _CfprApComputeNpuId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 4),
    _CfprApComputeNpuId_Type()
)
cfprApComputeNpuId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuId.setDescription("Cisco Firepower compute:Npu:id managed object property")
_CfprApComputeNpuLocationDn_Type = SnmpAdminString
_CfprApComputeNpuLocationDn_Object = MibTableColumn
cfprApComputeNpuLocationDn = _CfprApComputeNpuLocationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 5),
    _CfprApComputeNpuLocationDn_Type()
)
cfprApComputeNpuLocationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuLocationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuLocationDn.setDescription("Cisco Firepower compute:Npu:locationDn managed object property")
_CfprApComputeNpuModel_Type = SnmpAdminString
_CfprApComputeNpuModel_Object = MibTableColumn
cfprApComputeNpuModel = _CfprApComputeNpuModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 6),
    _CfprApComputeNpuModel_Type()
)
cfprApComputeNpuModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuModel.setDescription("Cisco Firepower compute:Npu:model managed object property")
_CfprApComputeNpuOperQualifierReason_Type = SnmpAdminString
_CfprApComputeNpuOperQualifierReason_Object = MibTableColumn
cfprApComputeNpuOperQualifierReason = _CfprApComputeNpuOperQualifierReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 7),
    _CfprApComputeNpuOperQualifierReason_Type()
)
cfprApComputeNpuOperQualifierReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuOperQualifierReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuOperQualifierReason.setDescription("Cisco Firepower compute:Npu:operQualifierReason managed object property")
_CfprApComputeNpuOperState_Type = CfprApEquipmentOperability
_CfprApComputeNpuOperState_Object = MibTableColumn
cfprApComputeNpuOperState = _CfprApComputeNpuOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 8),
    _CfprApComputeNpuOperState_Type()
)
cfprApComputeNpuOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuOperState.setDescription("Cisco Firepower compute:Npu:operState managed object property")
_CfprApComputeNpuOperability_Type = CfprApEquipmentOperability
_CfprApComputeNpuOperability_Object = MibTableColumn
cfprApComputeNpuOperability = _CfprApComputeNpuOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 9),
    _CfprApComputeNpuOperability_Type()
)
cfprApComputeNpuOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuOperability.setDescription("Cisco Firepower compute:Npu:operability managed object property")
_CfprApComputeNpuPerf_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeNpuPerf_Object = MibTableColumn
cfprApComputeNpuPerf = _CfprApComputeNpuPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 10),
    _CfprApComputeNpuPerf_Type()
)
cfprApComputeNpuPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuPerf.setDescription("Cisco Firepower compute:Npu:perf managed object property")
_CfprApComputeNpuPower_Type = CfprApEquipmentPowerState
_CfprApComputeNpuPower_Object = MibTableColumn
cfprApComputeNpuPower = _CfprApComputeNpuPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 11),
    _CfprApComputeNpuPower_Type()
)
cfprApComputeNpuPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuPower.setDescription("Cisco Firepower compute:Npu:power managed object property")
_CfprApComputeNpuPresence_Type = CfprApEquipmentPresence
_CfprApComputeNpuPresence_Object = MibTableColumn
cfprApComputeNpuPresence = _CfprApComputeNpuPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 12),
    _CfprApComputeNpuPresence_Type()
)
cfprApComputeNpuPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuPresence.setDescription("Cisco Firepower compute:Npu:presence managed object property")
_CfprApComputeNpuRevision_Type = SnmpAdminString
_CfprApComputeNpuRevision_Object = MibTableColumn
cfprApComputeNpuRevision = _CfprApComputeNpuRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 13),
    _CfprApComputeNpuRevision_Type()
)
cfprApComputeNpuRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuRevision.setDescription("Cisco Firepower compute:Npu:revision managed object property")
_CfprApComputeNpuSerial_Type = SnmpAdminString
_CfprApComputeNpuSerial_Object = MibTableColumn
cfprApComputeNpuSerial = _CfprApComputeNpuSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 14),
    _CfprApComputeNpuSerial_Type()
)
cfprApComputeNpuSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuSerial.setDescription("Cisco Firepower compute:Npu:serial managed object property")
_CfprApComputeNpuThermal_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeNpuThermal_Object = MibTableColumn
cfprApComputeNpuThermal = _CfprApComputeNpuThermal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 15),
    _CfprApComputeNpuThermal_Type()
)
cfprApComputeNpuThermal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuThermal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuThermal.setDescription("Cisco Firepower compute:Npu:thermal managed object property")
_CfprApComputeNpuVendor_Type = SnmpAdminString
_CfprApComputeNpuVendor_Object = MibTableColumn
cfprApComputeNpuVendor = _CfprApComputeNpuVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 16),
    _CfprApComputeNpuVendor_Type()
)
cfprApComputeNpuVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuVendor.setDescription("Cisco Firepower compute:Npu:vendor managed object property")
_CfprApComputeNpuVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeNpuVoltage_Object = MibTableColumn
cfprApComputeNpuVoltage = _CfprApComputeNpuVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 29, 1, 17),
    _CfprApComputeNpuVoltage_Type()
)
cfprApComputeNpuVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeNpuVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeNpuVoltage.setDescription("Cisco Firepower compute:Npu:voltage managed object property")
_CfprApComputePCIeFatalCompletionStatsTable_Object = MibTable
cfprApComputePCIeFatalCompletionStatsTable = _CfprApComputePCIeFatalCompletionStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30)
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTable.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats managed object table")
_CfprApComputePCIeFatalCompletionStatsEntry_Object = MibTableRow
cfprApComputePCIeFatalCompletionStatsEntry = _CfprApComputePCIeFatalCompletionStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1)
)
cfprApComputePCIeFatalCompletionStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePCIeFatalCompletionStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsEntry.setDescription("Entry for the cfprApComputePCIeFatalCompletionStatsTable table.")
_CfprApComputePCIeFatalCompletionStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputePCIeFatalCompletionStatsInstanceId_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsInstanceId = _CfprApComputePCIeFatalCompletionStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 1),
    _CfprApComputePCIeFatalCompletionStatsInstanceId_Type()
)
cfprApComputePCIeFatalCompletionStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePCIeFatalCompletionStatsDn_Type = CfprApManagedObjectDn
_CfprApComputePCIeFatalCompletionStatsDn_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsDn = _CfprApComputePCIeFatalCompletionStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 2),
    _CfprApComputePCIeFatalCompletionStatsDn_Type()
)
cfprApComputePCIeFatalCompletionStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsDn.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:dn managed object property")
_CfprApComputePCIeFatalCompletionStatsRn_Type = SnmpAdminString
_CfprApComputePCIeFatalCompletionStatsRn_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsRn = _CfprApComputePCIeFatalCompletionStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 3),
    _CfprApComputePCIeFatalCompletionStatsRn_Type()
)
cfprApComputePCIeFatalCompletionStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsRn.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:rn managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors_Type = Counter32
_CfprApComputePCIeFatalCompletionStatsAbortErrors_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors = _CfprApComputePCIeFatalCompletionStatsAbortErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 4),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors15Min = _CfprApComputePCIeFatalCompletionStatsAbortErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 5),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors15Min_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors15Min managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors15MinH = _CfprApComputePCIeFatalCompletionStatsAbortErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 6),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors15MinH_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors15Min H managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors1Day = _CfprApComputePCIeFatalCompletionStatsAbortErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 7),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors1Day_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors1Day managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors1DayH = _CfprApComputePCIeFatalCompletionStatsAbortErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 8),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors1DayH_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors1DayH managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors1Hour = _CfprApComputePCIeFatalCompletionStatsAbortErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 9),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors1Hour_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors1Hour managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors1HourH = _CfprApComputePCIeFatalCompletionStatsAbortErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 10),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors1HourH_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors1Hour H managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors1Week = _CfprApComputePCIeFatalCompletionStatsAbortErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 11),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors1Week_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors1Week managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH = _CfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 12),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors1Week H managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks = _CfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 13),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors2Week s managed object property")
_CfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH = _CfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 14),
    _CfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH_Type()
)
cfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:AbortErrors2Week sH managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors_Type = Counter32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 15),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 16),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors15M in managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 17),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors15M inH managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 18),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors1Da y managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 19),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors1Da yH managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 20),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors1Ho ur managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 21),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors1Ho urH managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 22),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors1We ek managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 23),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors1We ekH managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 24),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors2We eks managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH = _CfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 25),
    _CfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:TimeoutErrors2We eksH managed object property")
_CfprApComputePCIeFatalCompletionStatsIntervals_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsIntervals_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsIntervals = _CfprApComputePCIeFatalCompletionStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 26),
    _CfprApComputePCIeFatalCompletionStatsIntervals_Type()
)
cfprApComputePCIeFatalCompletionStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsIntervals.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:intervals managed object property")
_CfprApComputePCIeFatalCompletionStatsSuspect_Type = TruthValue
_CfprApComputePCIeFatalCompletionStatsSuspect_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsSuspect = _CfprApComputePCIeFatalCompletionStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 27),
    _CfprApComputePCIeFatalCompletionStatsSuspect_Type()
)
cfprApComputePCIeFatalCompletionStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsSuspect.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:suspect managed object property")
_CfprApComputePCIeFatalCompletionStatsThresholded_Type = CfprApComputePCIeFatalCompletionStatsThresholded
_CfprApComputePCIeFatalCompletionStatsThresholded_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsThresholded = _CfprApComputePCIeFatalCompletionStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 28),
    _CfprApComputePCIeFatalCompletionStatsThresholded_Type()
)
cfprApComputePCIeFatalCompletionStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsThresholded.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:thresholded managed object property")
_CfprApComputePCIeFatalCompletionStatsTimeCollected_Type = DateAndTime
_CfprApComputePCIeFatalCompletionStatsTimeCollected_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsTimeCollected = _CfprApComputePCIeFatalCompletionStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 29),
    _CfprApComputePCIeFatalCompletionStatsTimeCollected_Type()
)
cfprApComputePCIeFatalCompletionStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsTimeCollected.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:timeCollected managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors_Type = Counter32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 30),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 31),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 15Min managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 32),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 15MinH managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 33),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 1Day managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 34),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 1DayH managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 35),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 1Hour managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 36),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 1HourH managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 37),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 1Week managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 38),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 1WeekH managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 39),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 2Weeks managed object property")
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH = _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 40),
    _CfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH_Type()
)
cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:unexpectedErrors 2WeeksH managed object property")
_CfprApComputePCIeFatalCompletionStatsUpdate_Type = Gauge32
_CfprApComputePCIeFatalCompletionStatsUpdate_Object = MibTableColumn
cfprApComputePCIeFatalCompletionStatsUpdate = _CfprApComputePCIeFatalCompletionStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 30, 1, 41),
    _CfprApComputePCIeFatalCompletionStatsUpdate_Type()
)
cfprApComputePCIeFatalCompletionStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalCompletionStatsUpdate.setDescription("Cisco Firepower compute:PCIeFatalCompletionStats:update managed object property")
_CfprApComputePCIeFatalProtocolStatsTable_Object = MibTable
cfprApComputePCIeFatalProtocolStatsTable = _CfprApComputePCIeFatalProtocolStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31)
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsTable.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats managed object table")
_CfprApComputePCIeFatalProtocolStatsEntry_Object = MibTableRow
cfprApComputePCIeFatalProtocolStatsEntry = _CfprApComputePCIeFatalProtocolStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1)
)
cfprApComputePCIeFatalProtocolStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePCIeFatalProtocolStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsEntry.setDescription("Entry for the cfprApComputePCIeFatalProtocolStatsTable table.")
_CfprApComputePCIeFatalProtocolStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputePCIeFatalProtocolStatsInstanceId_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsInstanceId = _CfprApComputePCIeFatalProtocolStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 1),
    _CfprApComputePCIeFatalProtocolStatsInstanceId_Type()
)
cfprApComputePCIeFatalProtocolStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePCIeFatalProtocolStatsDn_Type = CfprApManagedObjectDn
_CfprApComputePCIeFatalProtocolStatsDn_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDn = _CfprApComputePCIeFatalProtocolStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 2),
    _CfprApComputePCIeFatalProtocolStatsDn_Type()
)
cfprApComputePCIeFatalProtocolStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDn.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dn managed object property")
_CfprApComputePCIeFatalProtocolStatsRn_Type = SnmpAdminString
_CfprApComputePCIeFatalProtocolStatsRn_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsRn = _CfprApComputePCIeFatalProtocolStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 3),
    _CfprApComputePCIeFatalProtocolStatsRn_Type()
)
cfprApComputePCIeFatalProtocolStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsRn.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:rn managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors_Type = Counter32
_CfprApComputePCIeFatalProtocolStatsDllpErrors_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors = _CfprApComputePCIeFatalProtocolStatsDllpErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 4),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors15Min = _CfprApComputePCIeFatalProtocolStatsDllpErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 5),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors15Min_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors15Min managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors15MinH = _CfprApComputePCIeFatalProtocolStatsDllpErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 6),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors15MinH_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors15MinH managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors1Day = _CfprApComputePCIeFatalProtocolStatsDllpErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 7),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors1Day_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors1Day managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors1DayH = _CfprApComputePCIeFatalProtocolStatsDllpErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 8),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors1DayH_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors1DayH managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors1Hour = _CfprApComputePCIeFatalProtocolStatsDllpErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 9),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors1Hour_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors1Hour managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors1HourH = _CfprApComputePCIeFatalProtocolStatsDllpErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 10),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors1HourH_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors1HourH managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors1Week = _CfprApComputePCIeFatalProtocolStatsDllpErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 11),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors1Week_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors1Week managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH = _CfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 12),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors1WeekH managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks = _CfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 13),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors2Weeks managed object property")
_CfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH = _CfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 14),
    _CfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH_Type()
)
cfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:dllpErrors2WeeksH managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors_Type = Counter32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 15),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 16),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 5Min managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 17),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 5MinH managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 18),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 Day managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 19),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 DayH managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 20),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 Hour managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 21),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 HourH managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 22),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 Week managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 23),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors1 WeekH managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 24),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors2 Weeks managed object property")
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH = _CfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 25),
    _CfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH_Type()
)
cfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:flowControlErrors2 WeeksH managed object property")
_CfprApComputePCIeFatalProtocolStatsIntervals_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsIntervals_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsIntervals = _CfprApComputePCIeFatalProtocolStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 26),
    _CfprApComputePCIeFatalProtocolStatsIntervals_Type()
)
cfprApComputePCIeFatalProtocolStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsIntervals.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:intervals managed object property")
_CfprApComputePCIeFatalProtocolStatsSuspect_Type = TruthValue
_CfprApComputePCIeFatalProtocolStatsSuspect_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsSuspect = _CfprApComputePCIeFatalProtocolStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 27),
    _CfprApComputePCIeFatalProtocolStatsSuspect_Type()
)
cfprApComputePCIeFatalProtocolStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsSuspect.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:suspect managed object property")
_CfprApComputePCIeFatalProtocolStatsThresholded_Type = CfprApComputePCIeFatalProtocolStatsThresholded
_CfprApComputePCIeFatalProtocolStatsThresholded_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsThresholded = _CfprApComputePCIeFatalProtocolStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 28),
    _CfprApComputePCIeFatalProtocolStatsThresholded_Type()
)
cfprApComputePCIeFatalProtocolStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsThresholded.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:thresholded managed object property")
_CfprApComputePCIeFatalProtocolStatsTimeCollected_Type = DateAndTime
_CfprApComputePCIeFatalProtocolStatsTimeCollected_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsTimeCollected = _CfprApComputePCIeFatalProtocolStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 29),
    _CfprApComputePCIeFatalProtocolStatsTimeCollected_Type()
)
cfprApComputePCIeFatalProtocolStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsTimeCollected.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:timeCollected managed object property")
_CfprApComputePCIeFatalProtocolStatsUpdate_Type = Gauge32
_CfprApComputePCIeFatalProtocolStatsUpdate_Object = MibTableColumn
cfprApComputePCIeFatalProtocolStatsUpdate = _CfprApComputePCIeFatalProtocolStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 31, 1, 30),
    _CfprApComputePCIeFatalProtocolStatsUpdate_Type()
)
cfprApComputePCIeFatalProtocolStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalProtocolStatsUpdate.setDescription("Cisco Firepower compute:PCIeFatalProtocolStats:update managed object property")
_CfprApComputePCIeFatalReceiveStatsTable_Object = MibTable
cfprApComputePCIeFatalReceiveStatsTable = _CfprApComputePCIeFatalReceiveStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32)
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsTable.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats managed object table")
_CfprApComputePCIeFatalReceiveStatsEntry_Object = MibTableRow
cfprApComputePCIeFatalReceiveStatsEntry = _CfprApComputePCIeFatalReceiveStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1)
)
cfprApComputePCIeFatalReceiveStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePCIeFatalReceiveStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsEntry.setDescription("Entry for the cfprApComputePCIeFatalReceiveStatsTable table.")
_CfprApComputePCIeFatalReceiveStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputePCIeFatalReceiveStatsInstanceId_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsInstanceId = _CfprApComputePCIeFatalReceiveStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 1),
    _CfprApComputePCIeFatalReceiveStatsInstanceId_Type()
)
cfprApComputePCIeFatalReceiveStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePCIeFatalReceiveStatsDn_Type = CfprApManagedObjectDn
_CfprApComputePCIeFatalReceiveStatsDn_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsDn = _CfprApComputePCIeFatalReceiveStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 2),
    _CfprApComputePCIeFatalReceiveStatsDn_Type()
)
cfprApComputePCIeFatalReceiveStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsDn.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:dn managed object property")
_CfprApComputePCIeFatalReceiveStatsRn_Type = SnmpAdminString
_CfprApComputePCIeFatalReceiveStatsRn_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsRn = _CfprApComputePCIeFatalReceiveStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 3),
    _CfprApComputePCIeFatalReceiveStatsRn_Type()
)
cfprApComputePCIeFatalReceiveStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsRn.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:rn managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors_Type = Counter32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 4),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 5),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s15Min managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 6),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s15MinH managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 7),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s1Day managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 8),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s1DayH managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 9),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s1Hour managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 10),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s1HourH managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 11),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s1Week managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 12),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s1WeekH managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 13),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s2Weeks managed object property")
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH = _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 14),
    _CfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH_Type()
)
cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:bufferOverflowError s2WeeksH managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors_Type = Counter32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 15),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 16),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors15Min managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 17),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors15Min H managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 18),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors1Day managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 19),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors1DayH managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 20),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors1Hour managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 21),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors1Hour H managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 22),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors1Week managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 23),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors1Week H managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 24),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors2Week s managed object property")
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH = _CfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 25),
    _CfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errFatalErrors2Week sH managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors_Type = Counter32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 26),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 27),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors15 Min managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 28),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors15 MinH managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 29),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors1D ay managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 30),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors1D ayH managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 31),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors1H our managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 32),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors1H ourH managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 33),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors1W eek managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 34),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors1W eekH managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 35),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors2W eeks managed object property")
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH = _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 36),
    _CfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH_Type()
)
cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:errNonFatalErrors2W eeksH managed object property")
_CfprApComputePCIeFatalReceiveStatsIntervals_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsIntervals_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsIntervals = _CfprApComputePCIeFatalReceiveStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 37),
    _CfprApComputePCIeFatalReceiveStatsIntervals_Type()
)
cfprApComputePCIeFatalReceiveStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsIntervals.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:intervals managed object property")
_CfprApComputePCIeFatalReceiveStatsSuspect_Type = TruthValue
_CfprApComputePCIeFatalReceiveStatsSuspect_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsSuspect = _CfprApComputePCIeFatalReceiveStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 38),
    _CfprApComputePCIeFatalReceiveStatsSuspect_Type()
)
cfprApComputePCIeFatalReceiveStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsSuspect.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:suspect managed object property")
_CfprApComputePCIeFatalReceiveStatsThresholded_Type = CfprApComputePCIeFatalReceiveStatsThresholded
_CfprApComputePCIeFatalReceiveStatsThresholded_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsThresholded = _CfprApComputePCIeFatalReceiveStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 39),
    _CfprApComputePCIeFatalReceiveStatsThresholded_Type()
)
cfprApComputePCIeFatalReceiveStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsThresholded.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:thresholded managed object property")
_CfprApComputePCIeFatalReceiveStatsTimeCollected_Type = DateAndTime
_CfprApComputePCIeFatalReceiveStatsTimeCollected_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsTimeCollected = _CfprApComputePCIeFatalReceiveStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 40),
    _CfprApComputePCIeFatalReceiveStatsTimeCollected_Type()
)
cfprApComputePCIeFatalReceiveStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsTimeCollected.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:timeCollected managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors_Type = Counter32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 41),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 42),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors15Min managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 43),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors15MinH managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 44),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors1Day managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 45),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors1DayH managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 46),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors1Hour managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 47),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors1HourH managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 48),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors1Week managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 49),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors1WeekH managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 50),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors2Weeks managed object property")
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH = _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 51),
    _CfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH_Type()
)
cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:unsupportedRequestE rrors2WeeksH managed object property")
_CfprApComputePCIeFatalReceiveStatsUpdate_Type = Gauge32
_CfprApComputePCIeFatalReceiveStatsUpdate_Object = MibTableColumn
cfprApComputePCIeFatalReceiveStatsUpdate = _CfprApComputePCIeFatalReceiveStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 32, 1, 52),
    _CfprApComputePCIeFatalReceiveStatsUpdate_Type()
)
cfprApComputePCIeFatalReceiveStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalReceiveStatsUpdate.setDescription("Cisco Firepower compute:PCIeFatalReceiveStats:update managed object property")
_CfprApComputePCIeFatalStatsTable_Object = MibTable
cfprApComputePCIeFatalStatsTable = _CfprApComputePCIeFatalStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33)
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsTable.setDescription("Cisco Firepower compute:PCIeFatalStats managed object table")
_CfprApComputePCIeFatalStatsEntry_Object = MibTableRow
cfprApComputePCIeFatalStatsEntry = _CfprApComputePCIeFatalStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1)
)
cfprApComputePCIeFatalStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePCIeFatalStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsEntry.setDescription("Entry for the cfprApComputePCIeFatalStatsTable table.")
_CfprApComputePCIeFatalStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputePCIeFatalStatsInstanceId_Object = MibTableColumn
cfprApComputePCIeFatalStatsInstanceId = _CfprApComputePCIeFatalStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 1),
    _CfprApComputePCIeFatalStatsInstanceId_Type()
)
cfprApComputePCIeFatalStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePCIeFatalStatsDn_Type = CfprApManagedObjectDn
_CfprApComputePCIeFatalStatsDn_Object = MibTableColumn
cfprApComputePCIeFatalStatsDn = _CfprApComputePCIeFatalStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 2),
    _CfprApComputePCIeFatalStatsDn_Type()
)
cfprApComputePCIeFatalStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsDn.setDescription("Cisco Firepower compute:PCIeFatalStats:dn managed object property")
_CfprApComputePCIeFatalStatsRn_Type = SnmpAdminString
_CfprApComputePCIeFatalStatsRn_Object = MibTableColumn
cfprApComputePCIeFatalStatsRn = _CfprApComputePCIeFatalStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 3),
    _CfprApComputePCIeFatalStatsRn_Type()
)
cfprApComputePCIeFatalStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsRn.setDescription("Cisco Firepower compute:PCIeFatalStats:rn managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors_Type = Counter32
_CfprApComputePCIeFatalStatsAcsViolationErrors_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors = _CfprApComputePCIeFatalStatsAcsViolationErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 4),
    _CfprApComputePCIeFatalStatsAcsViolationErrors_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors15Min = _CfprApComputePCIeFatalStatsAcsViolationErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 5),
    _CfprApComputePCIeFatalStatsAcsViolationErrors15Min_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors15Min managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors15MinH = _CfprApComputePCIeFatalStatsAcsViolationErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 6),
    _CfprApComputePCIeFatalStatsAcsViolationErrors15MinH_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors15MinH managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors1Day = _CfprApComputePCIeFatalStatsAcsViolationErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 7),
    _CfprApComputePCIeFatalStatsAcsViolationErrors1Day_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors1Day managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors1DayH = _CfprApComputePCIeFatalStatsAcsViolationErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 8),
    _CfprApComputePCIeFatalStatsAcsViolationErrors1DayH_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors1DayH managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors1Hour = _CfprApComputePCIeFatalStatsAcsViolationErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 9),
    _CfprApComputePCIeFatalStatsAcsViolationErrors1Hour_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors1Hour managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors1HourH = _CfprApComputePCIeFatalStatsAcsViolationErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 10),
    _CfprApComputePCIeFatalStatsAcsViolationErrors1HourH_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors1HourH managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors1Week = _CfprApComputePCIeFatalStatsAcsViolationErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 11),
    _CfprApComputePCIeFatalStatsAcsViolationErrors1Week_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors1Week managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors1WeekH = _CfprApComputePCIeFatalStatsAcsViolationErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 12),
    _CfprApComputePCIeFatalStatsAcsViolationErrors1WeekH_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors1WeekH managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors2Weeks = _CfprApComputePCIeFatalStatsAcsViolationErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 13),
    _CfprApComputePCIeFatalStatsAcsViolationErrors2Weeks_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors2Weeks managed object property")
_CfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH = _CfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 14),
    _CfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH_Type()
)
cfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalStats:acsViolationErrors2WeeksH managed object property")
_CfprApComputePCIeFatalStatsIntervals_Type = Gauge32
_CfprApComputePCIeFatalStatsIntervals_Object = MibTableColumn
cfprApComputePCIeFatalStatsIntervals = _CfprApComputePCIeFatalStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 15),
    _CfprApComputePCIeFatalStatsIntervals_Type()
)
cfprApComputePCIeFatalStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsIntervals.setDescription("Cisco Firepower compute:PCIeFatalStats:intervals managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors_Type = Counter32
_CfprApComputePCIeFatalStatsMalformedTLPErrors_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors = _CfprApComputePCIeFatalStatsMalformedTLPErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 16),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors15Min = _CfprApComputePCIeFatalStatsMalformedTLPErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 17),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors15Min_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors15Min managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors15MinH = _CfprApComputePCIeFatalStatsMalformedTLPErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 18),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors15MinH_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors15MinH managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors1Day = _CfprApComputePCIeFatalStatsMalformedTLPErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 19),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors1Day_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors1Day managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors1DayH = _CfprApComputePCIeFatalStatsMalformedTLPErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 20),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors1DayH_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors1DayH managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors1Hour = _CfprApComputePCIeFatalStatsMalformedTLPErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 21),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors1Hour_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors1Hour managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors1HourH = _CfprApComputePCIeFatalStatsMalformedTLPErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 22),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors1HourH_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors1HourH managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors1Week = _CfprApComputePCIeFatalStatsMalformedTLPErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 23),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors1Week_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors1Week managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH = _CfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 24),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors1WeekH managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks = _CfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 25),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors2Weeks managed object property")
_CfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH = _CfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 26),
    _CfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH_Type()
)
cfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalStats:malformedTLPErrors2WeeksH managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors_Type = Counter32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors = _CfprApComputePCIeFatalStatsPoisonedTLPErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 27),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors15Min = _CfprApComputePCIeFatalStatsPoisonedTLPErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 28),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors15Min_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors15Min managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH = _CfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 29),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors15MinH managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors1Day = _CfprApComputePCIeFatalStatsPoisonedTLPErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 30),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors1Day_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors1Day managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH = _CfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 31),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors1DayH managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour = _CfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 32),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors1Hour managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH = _CfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 33),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors1HourH managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors1Week = _CfprApComputePCIeFatalStatsPoisonedTLPErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 34),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors1Week_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors1Week managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH = _CfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 35),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors1WeekH managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks = _CfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 36),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors2Weeks managed object property")
_CfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH = _CfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 37),
    _CfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH_Type()
)
cfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalStats:poisonedTLPErrors2WeeksH managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors_Type = Counter32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 38),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 39),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors15Mi n managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 40),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors15Mi nH managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 41),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors1Day managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 42),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors1Day H managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 43),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors1Hou r managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 44),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors1Hou rH managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 45),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors1Wee k managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 46),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors1Wee kH managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 47),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors2Wee ks managed object property")
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH_Type = Gauge32
_CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH_Object = MibTableColumn
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH = _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 48),
    _CfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH_Type()
)
cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH.setDescription("Cisco Firepower compute:PCIeFatalStats:surpriseLinkDownErrors2Wee ksH managed object property")
_CfprApComputePCIeFatalStatsSuspect_Type = TruthValue
_CfprApComputePCIeFatalStatsSuspect_Object = MibTableColumn
cfprApComputePCIeFatalStatsSuspect = _CfprApComputePCIeFatalStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 49),
    _CfprApComputePCIeFatalStatsSuspect_Type()
)
cfprApComputePCIeFatalStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsSuspect.setDescription("Cisco Firepower compute:PCIeFatalStats:suspect managed object property")
_CfprApComputePCIeFatalStatsThresholded_Type = CfprApComputePCIeFatalStatsThresholded
_CfprApComputePCIeFatalStatsThresholded_Object = MibTableColumn
cfprApComputePCIeFatalStatsThresholded = _CfprApComputePCIeFatalStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 50),
    _CfprApComputePCIeFatalStatsThresholded_Type()
)
cfprApComputePCIeFatalStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsThresholded.setDescription("Cisco Firepower compute:PCIeFatalStats:thresholded managed object property")
_CfprApComputePCIeFatalStatsTimeCollected_Type = DateAndTime
_CfprApComputePCIeFatalStatsTimeCollected_Object = MibTableColumn
cfprApComputePCIeFatalStatsTimeCollected = _CfprApComputePCIeFatalStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 51),
    _CfprApComputePCIeFatalStatsTimeCollected_Type()
)
cfprApComputePCIeFatalStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsTimeCollected.setDescription("Cisco Firepower compute:PCIeFatalStats:timeCollected managed object property")
_CfprApComputePCIeFatalStatsUpdate_Type = Gauge32
_CfprApComputePCIeFatalStatsUpdate_Object = MibTableColumn
cfprApComputePCIeFatalStatsUpdate = _CfprApComputePCIeFatalStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 33, 1, 52),
    _CfprApComputePCIeFatalStatsUpdate_Type()
)
cfprApComputePCIeFatalStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePCIeFatalStatsUpdate.setDescription("Cisco Firepower compute:PCIeFatalStats:update managed object property")
_CfprApComputePciCapTable_Object = MibTable
cfprApComputePciCapTable = _CfprApComputePciCapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34)
)
if mibBuilder.loadTexts:
    cfprApComputePciCapTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapTable.setDescription("Cisco Firepower compute:PciCap managed object table")
_CfprApComputePciCapEntry_Object = MibTableRow
cfprApComputePciCapEntry = _CfprApComputePciCapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1)
)
cfprApComputePciCapEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePciCapInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePciCapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapEntry.setDescription("Entry for the cfprApComputePciCapTable table.")
_CfprApComputePciCapInstanceId_Type = CfprApManagedObjectId
_CfprApComputePciCapInstanceId_Object = MibTableColumn
cfprApComputePciCapInstanceId = _CfprApComputePciCapInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1, 1),
    _CfprApComputePciCapInstanceId_Type()
)
cfprApComputePciCapInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePciCapInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePciCapDn_Type = CfprApManagedObjectDn
_CfprApComputePciCapDn_Object = MibTableColumn
cfprApComputePciCapDn = _CfprApComputePciCapDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1, 2),
    _CfprApComputePciCapDn_Type()
)
cfprApComputePciCapDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciCapDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapDn.setDescription("Cisco Firepower compute:PciCap:dn managed object property")
_CfprApComputePciCapRn_Type = SnmpAdminString
_CfprApComputePciCapRn_Object = MibTableColumn
cfprApComputePciCapRn = _CfprApComputePciCapRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1, 3),
    _CfprApComputePciCapRn_Type()
)
cfprApComputePciCapRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciCapRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapRn.setDescription("Cisco Firepower compute:PciCap:rn managed object property")
_CfprApComputePciCapMaxBusIdPerSlot_Type = Gauge32
_CfprApComputePciCapMaxBusIdPerSlot_Object = MibTableColumn
cfprApComputePciCapMaxBusIdPerSlot = _CfprApComputePciCapMaxBusIdPerSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1, 4),
    _CfprApComputePciCapMaxBusIdPerSlot_Type()
)
cfprApComputePciCapMaxBusIdPerSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciCapMaxBusIdPerSlot.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapMaxBusIdPerSlot.setDescription("Cisco Firepower compute:PciCap:maxBusIdPerSlot managed object property")
_CfprApComputePciCapNumOfPhysSlots_Type = Gauge32
_CfprApComputePciCapNumOfPhysSlots_Object = MibTableColumn
cfprApComputePciCapNumOfPhysSlots = _CfprApComputePciCapNumOfPhysSlots_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1, 5),
    _CfprApComputePciCapNumOfPhysSlots_Type()
)
cfprApComputePciCapNumOfPhysSlots.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciCapNumOfPhysSlots.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapNumOfPhysSlots.setDescription("Cisco Firepower compute:PciCap:numOfPhysSlots managed object property")
_CfprApComputePciCapOrder_Type = CfprApComputePciCapOrder
_CfprApComputePciCapOrder_Object = MibTableColumn
cfprApComputePciCapOrder = _CfprApComputePciCapOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1, 6),
    _CfprApComputePciCapOrder_Type()
)
cfprApComputePciCapOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciCapOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapOrder.setDescription("Cisco Firepower compute:PciCap:order managed object property")
_CfprApComputePciCapStartsWith_Type = Gauge32
_CfprApComputePciCapStartsWith_Object = MibTableColumn
cfprApComputePciCapStartsWith = _CfprApComputePciCapStartsWith_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 34, 1, 7),
    _CfprApComputePciCapStartsWith_Type()
)
cfprApComputePciCapStartsWith.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciCapStartsWith.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciCapStartsWith.setDescription("Cisco Firepower compute:PciCap:startsWith managed object property")
_CfprApComputePciSlotScanDefTable_Object = MibTable
cfprApComputePciSlotScanDefTable = _CfprApComputePciSlotScanDefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35)
)
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefTable.setDescription("Cisco Firepower compute:PciSlotScanDef managed object table")
_CfprApComputePciSlotScanDefEntry_Object = MibTableRow
cfprApComputePciSlotScanDefEntry = _CfprApComputePciSlotScanDefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1)
)
cfprApComputePciSlotScanDefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePciSlotScanDefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefEntry.setDescription("Entry for the cfprApComputePciSlotScanDefTable table.")
_CfprApComputePciSlotScanDefInstanceId_Type = CfprApManagedObjectId
_CfprApComputePciSlotScanDefInstanceId_Object = MibTableColumn
cfprApComputePciSlotScanDefInstanceId = _CfprApComputePciSlotScanDefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 1),
    _CfprApComputePciSlotScanDefInstanceId_Type()
)
cfprApComputePciSlotScanDefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePciSlotScanDefDn_Type = CfprApManagedObjectDn
_CfprApComputePciSlotScanDefDn_Object = MibTableColumn
cfprApComputePciSlotScanDefDn = _CfprApComputePciSlotScanDefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 2),
    _CfprApComputePciSlotScanDefDn_Type()
)
cfprApComputePciSlotScanDefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefDn.setDescription("Cisco Firepower compute:PciSlotScanDef:dn managed object property")
_CfprApComputePciSlotScanDefRn_Type = SnmpAdminString
_CfprApComputePciSlotScanDefRn_Object = MibTableColumn
cfprApComputePciSlotScanDefRn = _CfprApComputePciSlotScanDefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 3),
    _CfprApComputePciSlotScanDefRn_Type()
)
cfprApComputePciSlotScanDefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefRn.setDescription("Cisco Firepower compute:PciSlotScanDef:rn managed object property")
_CfprApComputePciSlotScanDefDescr_Type = SnmpAdminString
_CfprApComputePciSlotScanDefDescr_Object = MibTableColumn
cfprApComputePciSlotScanDefDescr = _CfprApComputePciSlotScanDefDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 4),
    _CfprApComputePciSlotScanDefDescr_Type()
)
cfprApComputePciSlotScanDefDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefDescr.setDescription("Cisco Firepower compute:PciSlotScanDef:descr managed object property")
_CfprApComputePciSlotScanDefIntId_Type = SnmpAdminString
_CfprApComputePciSlotScanDefIntId_Object = MibTableColumn
cfprApComputePciSlotScanDefIntId = _CfprApComputePciSlotScanDefIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 5),
    _CfprApComputePciSlotScanDefIntId_Type()
)
cfprApComputePciSlotScanDefIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefIntId.setDescription("Cisco Firepower compute:PciSlotScanDef:intId managed object property")
_CfprApComputePciSlotScanDefName_Type = SnmpAdminString
_CfprApComputePciSlotScanDefName_Object = MibTableColumn
cfprApComputePciSlotScanDefName = _CfprApComputePciSlotScanDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 6),
    _CfprApComputePciSlotScanDefName_Type()
)
cfprApComputePciSlotScanDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefName.setDescription("Cisco Firepower compute:PciSlotScanDef:name managed object property")
_CfprApComputePciSlotScanDefPolicyLevel_Type = Gauge32
_CfprApComputePciSlotScanDefPolicyLevel_Object = MibTableColumn
cfprApComputePciSlotScanDefPolicyLevel = _CfprApComputePciSlotScanDefPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 7),
    _CfprApComputePciSlotScanDefPolicyLevel_Type()
)
cfprApComputePciSlotScanDefPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefPolicyLevel.setDescription("Cisco Firepower compute:PciSlotScanDef:policyLevel managed object property")
_CfprApComputePciSlotScanDefPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputePciSlotScanDefPolicyOwner_Object = MibTableColumn
cfprApComputePciSlotScanDefPolicyOwner = _CfprApComputePciSlotScanDefPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 8),
    _CfprApComputePciSlotScanDefPolicyOwner_Type()
)
cfprApComputePciSlotScanDefPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefPolicyOwner.setDescription("Cisco Firepower compute:PciSlotScanDef:policyOwner managed object property")
_CfprApComputePciSlotScanDefScanOrder_Type = Gauge32
_CfprApComputePciSlotScanDefScanOrder_Object = MibTableColumn
cfprApComputePciSlotScanDefScanOrder = _CfprApComputePciSlotScanDefScanOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 9),
    _CfprApComputePciSlotScanDefScanOrder_Type()
)
cfprApComputePciSlotScanDefScanOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefScanOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefScanOrder.setDescription("Cisco Firepower compute:PciSlotScanDef:scanOrder managed object property")
_CfprApComputePciSlotScanDefSlotId_Type = Gauge32
_CfprApComputePciSlotScanDefSlotId_Object = MibTableColumn
cfprApComputePciSlotScanDefSlotId = _CfprApComputePciSlotScanDefSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 35, 1, 10),
    _CfprApComputePciSlotScanDefSlotId_Type()
)
cfprApComputePciSlotScanDefSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePciSlotScanDefSlotId.setDescription("Cisco Firepower compute:PciSlotScanDef:slotId managed object property")
_CfprApComputePhysicalAssocCtxTable_Object = MibTable
cfprApComputePhysicalAssocCtxTable = _CfprApComputePhysicalAssocCtxTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 36)
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxTable.setDescription("Cisco Firepower compute:PhysicalAssocCtx managed object table")
_CfprApComputePhysicalAssocCtxEntry_Object = MibTableRow
cfprApComputePhysicalAssocCtxEntry = _CfprApComputePhysicalAssocCtxEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 36, 1)
)
cfprApComputePhysicalAssocCtxEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePhysicalAssocCtxInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxEntry.setDescription("Entry for the cfprApComputePhysicalAssocCtxTable table.")
_CfprApComputePhysicalAssocCtxInstanceId_Type = CfprApManagedObjectId
_CfprApComputePhysicalAssocCtxInstanceId_Object = MibTableColumn
cfprApComputePhysicalAssocCtxInstanceId = _CfprApComputePhysicalAssocCtxInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 36, 1, 1),
    _CfprApComputePhysicalAssocCtxInstanceId_Type()
)
cfprApComputePhysicalAssocCtxInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePhysicalAssocCtxDn_Type = CfprApManagedObjectDn
_CfprApComputePhysicalAssocCtxDn_Object = MibTableColumn
cfprApComputePhysicalAssocCtxDn = _CfprApComputePhysicalAssocCtxDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 36, 1, 2),
    _CfprApComputePhysicalAssocCtxDn_Type()
)
cfprApComputePhysicalAssocCtxDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxDn.setDescription("Cisco Firepower compute:PhysicalAssocCtx:dn managed object property")
_CfprApComputePhysicalAssocCtxRn_Type = SnmpAdminString
_CfprApComputePhysicalAssocCtxRn_Object = MibTableColumn
cfprApComputePhysicalAssocCtxRn = _CfprApComputePhysicalAssocCtxRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 36, 1, 3),
    _CfprApComputePhysicalAssocCtxRn_Type()
)
cfprApComputePhysicalAssocCtxRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxRn.setDescription("Cisco Firepower compute:PhysicalAssocCtx:rn managed object property")
_CfprApComputePhysicalAssocCtxFruCapDn_Type = SnmpAdminString
_CfprApComputePhysicalAssocCtxFruCapDn_Object = MibTableColumn
cfprApComputePhysicalAssocCtxFruCapDn = _CfprApComputePhysicalAssocCtxFruCapDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 36, 1, 4),
    _CfprApComputePhysicalAssocCtxFruCapDn_Type()
)
cfprApComputePhysicalAssocCtxFruCapDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxFruCapDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalAssocCtxFruCapDn.setDescription("Cisco Firepower compute:PhysicalAssocCtx:fruCapDn managed object property")
_CfprApComputePhysicalFsmTable_Object = MibTable
cfprApComputePhysicalFsmTable = _CfprApComputePhysicalFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37)
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTable.setDescription("Cisco Firepower compute:PhysicalFsm managed object table")
_CfprApComputePhysicalFsmEntry_Object = MibTableRow
cfprApComputePhysicalFsmEntry = _CfprApComputePhysicalFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1)
)
cfprApComputePhysicalFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePhysicalFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmEntry.setDescription("Entry for the cfprApComputePhysicalFsmTable table.")
_CfprApComputePhysicalFsmInstanceId_Type = CfprApManagedObjectId
_CfprApComputePhysicalFsmInstanceId_Object = MibTableColumn
cfprApComputePhysicalFsmInstanceId = _CfprApComputePhysicalFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 1),
    _CfprApComputePhysicalFsmInstanceId_Type()
)
cfprApComputePhysicalFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePhysicalFsmDn_Type = CfprApManagedObjectDn
_CfprApComputePhysicalFsmDn_Object = MibTableColumn
cfprApComputePhysicalFsmDn = _CfprApComputePhysicalFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 2),
    _CfprApComputePhysicalFsmDn_Type()
)
cfprApComputePhysicalFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmDn.setDescription("Cisco Firepower compute:PhysicalFsm:dn managed object property")
_CfprApComputePhysicalFsmRn_Type = SnmpAdminString
_CfprApComputePhysicalFsmRn_Object = MibTableColumn
cfprApComputePhysicalFsmRn = _CfprApComputePhysicalFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 3),
    _CfprApComputePhysicalFsmRn_Type()
)
cfprApComputePhysicalFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRn.setDescription("Cisco Firepower compute:PhysicalFsm:rn managed object property")
_CfprApComputePhysicalFsmCompletionTime_Type = DateAndTime
_CfprApComputePhysicalFsmCompletionTime_Object = MibTableColumn
cfprApComputePhysicalFsmCompletionTime = _CfprApComputePhysicalFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 4),
    _CfprApComputePhysicalFsmCompletionTime_Type()
)
cfprApComputePhysicalFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmCompletionTime.setDescription("Cisco Firepower compute:PhysicalFsm:completionTime managed object property")
_CfprApComputePhysicalFsmCurrentFsm_Type = CfprApComputePhysicalFsmCurrentFsm
_CfprApComputePhysicalFsmCurrentFsm_Object = MibTableColumn
cfprApComputePhysicalFsmCurrentFsm = _CfprApComputePhysicalFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 5),
    _CfprApComputePhysicalFsmCurrentFsm_Type()
)
cfprApComputePhysicalFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmCurrentFsm.setDescription("Cisco Firepower compute:PhysicalFsm:currentFsm managed object property")
_CfprApComputePhysicalFsmDescr_Type = SnmpAdminString
_CfprApComputePhysicalFsmDescr_Object = MibTableColumn
cfprApComputePhysicalFsmDescr = _CfprApComputePhysicalFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 6),
    _CfprApComputePhysicalFsmDescr_Type()
)
cfprApComputePhysicalFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmDescr.setDescription("Cisco Firepower compute:PhysicalFsm:descr managed object property")
_CfprApComputePhysicalFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputePhysicalFsmFsmStatus_Object = MibTableColumn
cfprApComputePhysicalFsmFsmStatus = _CfprApComputePhysicalFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 7),
    _CfprApComputePhysicalFsmFsmStatus_Type()
)
cfprApComputePhysicalFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmFsmStatus.setDescription("Cisco Firepower compute:PhysicalFsm:fsmStatus managed object property")
_CfprApComputePhysicalFsmProgress_Type = Gauge32
_CfprApComputePhysicalFsmProgress_Object = MibTableColumn
cfprApComputePhysicalFsmProgress = _CfprApComputePhysicalFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 8),
    _CfprApComputePhysicalFsmProgress_Type()
)
cfprApComputePhysicalFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmProgress.setDescription("Cisco Firepower compute:PhysicalFsm:progress managed object property")
_CfprApComputePhysicalFsmRmtErrCode_Type = Gauge32
_CfprApComputePhysicalFsmRmtErrCode_Object = MibTableColumn
cfprApComputePhysicalFsmRmtErrCode = _CfprApComputePhysicalFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 9),
    _CfprApComputePhysicalFsmRmtErrCode_Type()
)
cfprApComputePhysicalFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRmtErrCode.setDescription("Cisco Firepower compute:PhysicalFsm:rmtErrCode managed object property")
_CfprApComputePhysicalFsmRmtErrDescr_Type = SnmpAdminString
_CfprApComputePhysicalFsmRmtErrDescr_Object = MibTableColumn
cfprApComputePhysicalFsmRmtErrDescr = _CfprApComputePhysicalFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 10),
    _CfprApComputePhysicalFsmRmtErrDescr_Type()
)
cfprApComputePhysicalFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRmtErrDescr.setDescription("Cisco Firepower compute:PhysicalFsm:rmtErrDescr managed object property")
_CfprApComputePhysicalFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApComputePhysicalFsmRmtRslt_Object = MibTableColumn
cfprApComputePhysicalFsmRmtRslt = _CfprApComputePhysicalFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 37, 1, 11),
    _CfprApComputePhysicalFsmRmtRslt_Type()
)
cfprApComputePhysicalFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmRmtRslt.setDescription("Cisco Firepower compute:PhysicalFsm:rmtRslt managed object property")
_CfprApComputePhysicalFsmStageTable_Object = MibTable
cfprApComputePhysicalFsmStageTable = _CfprApComputePhysicalFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38)
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageTable.setDescription("Cisco Firepower compute:PhysicalFsmStage managed object table")
_CfprApComputePhysicalFsmStageEntry_Object = MibTableRow
cfprApComputePhysicalFsmStageEntry = _CfprApComputePhysicalFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1)
)
cfprApComputePhysicalFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePhysicalFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageEntry.setDescription("Entry for the cfprApComputePhysicalFsmStageTable table.")
_CfprApComputePhysicalFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApComputePhysicalFsmStageInstanceId_Object = MibTableColumn
cfprApComputePhysicalFsmStageInstanceId = _CfprApComputePhysicalFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 1),
    _CfprApComputePhysicalFsmStageInstanceId_Type()
)
cfprApComputePhysicalFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePhysicalFsmStageDn_Type = CfprApManagedObjectDn
_CfprApComputePhysicalFsmStageDn_Object = MibTableColumn
cfprApComputePhysicalFsmStageDn = _CfprApComputePhysicalFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 2),
    _CfprApComputePhysicalFsmStageDn_Type()
)
cfprApComputePhysicalFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageDn.setDescription("Cisco Firepower compute:PhysicalFsmStage:dn managed object property")
_CfprApComputePhysicalFsmStageRn_Type = SnmpAdminString
_CfprApComputePhysicalFsmStageRn_Object = MibTableColumn
cfprApComputePhysicalFsmStageRn = _CfprApComputePhysicalFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 3),
    _CfprApComputePhysicalFsmStageRn_Type()
)
cfprApComputePhysicalFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageRn.setDescription("Cisco Firepower compute:PhysicalFsmStage:rn managed object property")
_CfprApComputePhysicalFsmStageDescr_Type = SnmpAdminString
_CfprApComputePhysicalFsmStageDescr_Object = MibTableColumn
cfprApComputePhysicalFsmStageDescr = _CfprApComputePhysicalFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 4),
    _CfprApComputePhysicalFsmStageDescr_Type()
)
cfprApComputePhysicalFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageDescr.setDescription("Cisco Firepower compute:PhysicalFsmStage:descr managed object property")
_CfprApComputePhysicalFsmStageLastUpdateTime_Type = DateAndTime
_CfprApComputePhysicalFsmStageLastUpdateTime_Object = MibTableColumn
cfprApComputePhysicalFsmStageLastUpdateTime = _CfprApComputePhysicalFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 5),
    _CfprApComputePhysicalFsmStageLastUpdateTime_Type()
)
cfprApComputePhysicalFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageLastUpdateTime.setDescription("Cisco Firepower compute:PhysicalFsmStage:lastUpdateTime managed object property")
_CfprApComputePhysicalFsmStageName_Type = CfprApComputePhysicalFsmStageName
_CfprApComputePhysicalFsmStageName_Object = MibTableColumn
cfprApComputePhysicalFsmStageName = _CfprApComputePhysicalFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 6),
    _CfprApComputePhysicalFsmStageName_Type()
)
cfprApComputePhysicalFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageName.setDescription("Cisco Firepower compute:PhysicalFsmStage:name managed object property")
_CfprApComputePhysicalFsmStageOrder_Type = Gauge32
_CfprApComputePhysicalFsmStageOrder_Object = MibTableColumn
cfprApComputePhysicalFsmStageOrder = _CfprApComputePhysicalFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 7),
    _CfprApComputePhysicalFsmStageOrder_Type()
)
cfprApComputePhysicalFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageOrder.setDescription("Cisco Firepower compute:PhysicalFsmStage:order managed object property")
_CfprApComputePhysicalFsmStageRetry_Type = Gauge32
_CfprApComputePhysicalFsmStageRetry_Object = MibTableColumn
cfprApComputePhysicalFsmStageRetry = _CfprApComputePhysicalFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 8),
    _CfprApComputePhysicalFsmStageRetry_Type()
)
cfprApComputePhysicalFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageRetry.setDescription("Cisco Firepower compute:PhysicalFsmStage:retry managed object property")
_CfprApComputePhysicalFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputePhysicalFsmStageStageStatus_Object = MibTableColumn
cfprApComputePhysicalFsmStageStageStatus = _CfprApComputePhysicalFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 38, 1, 9),
    _CfprApComputePhysicalFsmStageStageStatus_Type()
)
cfprApComputePhysicalFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmStageStageStatus.setDescription("Cisco Firepower compute:PhysicalFsmStage:stageStatus managed object property")
_CfprApComputePhysicalFsmTaskTable_Object = MibTable
cfprApComputePhysicalFsmTaskTable = _CfprApComputePhysicalFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39)
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskTable.setDescription("Cisco Firepower compute:PhysicalFsmTask managed object table")
_CfprApComputePhysicalFsmTaskEntry_Object = MibTableRow
cfprApComputePhysicalFsmTaskEntry = _CfprApComputePhysicalFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1)
)
cfprApComputePhysicalFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePhysicalFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskEntry.setDescription("Entry for the cfprApComputePhysicalFsmTaskTable table.")
_CfprApComputePhysicalFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApComputePhysicalFsmTaskInstanceId_Object = MibTableColumn
cfprApComputePhysicalFsmTaskInstanceId = _CfprApComputePhysicalFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1, 1),
    _CfprApComputePhysicalFsmTaskInstanceId_Type()
)
cfprApComputePhysicalFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePhysicalFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApComputePhysicalFsmTaskDn_Object = MibTableColumn
cfprApComputePhysicalFsmTaskDn = _CfprApComputePhysicalFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1, 2),
    _CfprApComputePhysicalFsmTaskDn_Type()
)
cfprApComputePhysicalFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskDn.setDescription("Cisco Firepower compute:PhysicalFsmTask:dn managed object property")
_CfprApComputePhysicalFsmTaskRn_Type = SnmpAdminString
_CfprApComputePhysicalFsmTaskRn_Object = MibTableColumn
cfprApComputePhysicalFsmTaskRn = _CfprApComputePhysicalFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1, 3),
    _CfprApComputePhysicalFsmTaskRn_Type()
)
cfprApComputePhysicalFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskRn.setDescription("Cisco Firepower compute:PhysicalFsmTask:rn managed object property")
_CfprApComputePhysicalFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApComputePhysicalFsmTaskCompletion_Object = MibTableColumn
cfprApComputePhysicalFsmTaskCompletion = _CfprApComputePhysicalFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1, 4),
    _CfprApComputePhysicalFsmTaskCompletion_Type()
)
cfprApComputePhysicalFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskCompletion.setDescription("Cisco Firepower compute:PhysicalFsmTask:completion managed object property")
_CfprApComputePhysicalFsmTaskFlags_Type = CfprApFsmFlags
_CfprApComputePhysicalFsmTaskFlags_Object = MibTableColumn
cfprApComputePhysicalFsmTaskFlags = _CfprApComputePhysicalFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1, 5),
    _CfprApComputePhysicalFsmTaskFlags_Type()
)
cfprApComputePhysicalFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskFlags.setDescription("Cisco Firepower compute:PhysicalFsmTask:flags managed object property")
_CfprApComputePhysicalFsmTaskItem_Type = CfprApComputePhysicalFsmTaskItem
_CfprApComputePhysicalFsmTaskItem_Object = MibTableColumn
cfprApComputePhysicalFsmTaskItem = _CfprApComputePhysicalFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1, 6),
    _CfprApComputePhysicalFsmTaskItem_Type()
)
cfprApComputePhysicalFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskItem.setDescription("Cisco Firepower compute:PhysicalFsmTask:item managed object property")
_CfprApComputePhysicalFsmTaskSeqId_Type = Gauge32
_CfprApComputePhysicalFsmTaskSeqId_Object = MibTableColumn
cfprApComputePhysicalFsmTaskSeqId = _CfprApComputePhysicalFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 39, 1, 7),
    _CfprApComputePhysicalFsmTaskSeqId_Type()
)
cfprApComputePhysicalFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalFsmTaskSeqId.setDescription("Cisco Firepower compute:PhysicalFsmTask:seqId managed object property")
_CfprApComputePhysicalQualTable_Object = MibTable
cfprApComputePhysicalQualTable = _CfprApComputePhysicalQualTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 40)
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualTable.setDescription("Cisco Firepower compute:PhysicalQual managed object table")
_CfprApComputePhysicalQualEntry_Object = MibTableRow
cfprApComputePhysicalQualEntry = _CfprApComputePhysicalQualEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 40, 1)
)
cfprApComputePhysicalQualEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePhysicalQualInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualEntry.setDescription("Entry for the cfprApComputePhysicalQualTable table.")
_CfprApComputePhysicalQualInstanceId_Type = CfprApManagedObjectId
_CfprApComputePhysicalQualInstanceId_Object = MibTableColumn
cfprApComputePhysicalQualInstanceId = _CfprApComputePhysicalQualInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 40, 1, 1),
    _CfprApComputePhysicalQualInstanceId_Type()
)
cfprApComputePhysicalQualInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePhysicalQualDn_Type = CfprApManagedObjectDn
_CfprApComputePhysicalQualDn_Object = MibTableColumn
cfprApComputePhysicalQualDn = _CfprApComputePhysicalQualDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 40, 1, 2),
    _CfprApComputePhysicalQualDn_Type()
)
cfprApComputePhysicalQualDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualDn.setDescription("Cisco Firepower compute:PhysicalQual:dn managed object property")
_CfprApComputePhysicalQualRn_Type = SnmpAdminString
_CfprApComputePhysicalQualRn_Object = MibTableColumn
cfprApComputePhysicalQualRn = _CfprApComputePhysicalQualRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 40, 1, 3),
    _CfprApComputePhysicalQualRn_Type()
)
cfprApComputePhysicalQualRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualRn.setDescription("Cisco Firepower compute:PhysicalQual:rn managed object property")
_CfprApComputePhysicalQualModel_Type = SnmpAdminString
_CfprApComputePhysicalQualModel_Object = MibTableColumn
cfprApComputePhysicalQualModel = _CfprApComputePhysicalQualModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 40, 1, 4),
    _CfprApComputePhysicalQualModel_Type()
)
cfprApComputePhysicalQualModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePhysicalQualModel.setDescription("Cisco Firepower compute:PhysicalQual:model managed object property")
_CfprApComputePlatformTable_Object = MibTable
cfprApComputePlatformTable = _CfprApComputePlatformTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41)
)
if mibBuilder.loadTexts:
    cfprApComputePlatformTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformTable.setDescription("Cisco Firepower compute:Platform managed object table")
_CfprApComputePlatformEntry_Object = MibTableRow
cfprApComputePlatformEntry = _CfprApComputePlatformEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1)
)
cfprApComputePlatformEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePlatformInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePlatformEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformEntry.setDescription("Entry for the cfprApComputePlatformTable table.")
_CfprApComputePlatformInstanceId_Type = CfprApManagedObjectId
_CfprApComputePlatformInstanceId_Object = MibTableColumn
cfprApComputePlatformInstanceId = _CfprApComputePlatformInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1, 1),
    _CfprApComputePlatformInstanceId_Type()
)
cfprApComputePlatformInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePlatformInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePlatformDn_Type = CfprApManagedObjectDn
_CfprApComputePlatformDn_Object = MibTableColumn
cfprApComputePlatformDn = _CfprApComputePlatformDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1, 2),
    _CfprApComputePlatformDn_Type()
)
cfprApComputePlatformDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePlatformDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformDn.setDescription("Cisco Firepower compute:Platform:dn managed object property")
_CfprApComputePlatformRn_Type = SnmpAdminString
_CfprApComputePlatformRn_Object = MibTableColumn
cfprApComputePlatformRn = _CfprApComputePlatformRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1, 3),
    _CfprApComputePlatformRn_Type()
)
cfprApComputePlatformRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePlatformRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformRn.setDescription("Cisco Firepower compute:Platform:rn managed object property")
_CfprApComputePlatformModel_Type = SnmpAdminString
_CfprApComputePlatformModel_Object = MibTableColumn
cfprApComputePlatformModel = _CfprApComputePlatformModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1, 4),
    _CfprApComputePlatformModel_Type()
)
cfprApComputePlatformModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePlatformModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformModel.setDescription("Cisco Firepower compute:Platform:model managed object property")
_CfprApComputePlatformProductName_Type = SnmpAdminString
_CfprApComputePlatformProductName_Object = MibTableColumn
cfprApComputePlatformProductName = _CfprApComputePlatformProductName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1, 5),
    _CfprApComputePlatformProductName_Type()
)
cfprApComputePlatformProductName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePlatformProductName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformProductName.setDescription("Cisco Firepower compute:Platform:productName managed object property")
_CfprApComputePlatformRevision_Type = SnmpAdminString
_CfprApComputePlatformRevision_Object = MibTableColumn
cfprApComputePlatformRevision = _CfprApComputePlatformRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1, 6),
    _CfprApComputePlatformRevision_Type()
)
cfprApComputePlatformRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePlatformRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformRevision.setDescription("Cisco Firepower compute:Platform:revision managed object property")
_CfprApComputePlatformVendor_Type = SnmpAdminString
_CfprApComputePlatformVendor_Object = MibTableColumn
cfprApComputePlatformVendor = _CfprApComputePlatformVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 41, 1, 7),
    _CfprApComputePlatformVendor_Type()
)
cfprApComputePlatformVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePlatformVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePlatformVendor.setDescription("Cisco Firepower compute:Platform:vendor managed object property")
_CfprApComputePnuOSImageTable_Object = MibTable
cfprApComputePnuOSImageTable = _CfprApComputePnuOSImageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42)
)
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageTable.setDescription("Cisco Firepower compute:PnuOSImage managed object table")
_CfprApComputePnuOSImageEntry_Object = MibTableRow
cfprApComputePnuOSImageEntry = _CfprApComputePnuOSImageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42, 1)
)
cfprApComputePnuOSImageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePnuOSImageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageEntry.setDescription("Entry for the cfprApComputePnuOSImageTable table.")
_CfprApComputePnuOSImageInstanceId_Type = CfprApManagedObjectId
_CfprApComputePnuOSImageInstanceId_Object = MibTableColumn
cfprApComputePnuOSImageInstanceId = _CfprApComputePnuOSImageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42, 1, 1),
    _CfprApComputePnuOSImageInstanceId_Type()
)
cfprApComputePnuOSImageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePnuOSImageDn_Type = CfprApManagedObjectDn
_CfprApComputePnuOSImageDn_Object = MibTableColumn
cfprApComputePnuOSImageDn = _CfprApComputePnuOSImageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42, 1, 2),
    _CfprApComputePnuOSImageDn_Type()
)
cfprApComputePnuOSImageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageDn.setDescription("Cisco Firepower compute:PnuOSImage:dn managed object property")
_CfprApComputePnuOSImageRn_Type = SnmpAdminString
_CfprApComputePnuOSImageRn_Object = MibTableColumn
cfprApComputePnuOSImageRn = _CfprApComputePnuOSImageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42, 1, 3),
    _CfprApComputePnuOSImageRn_Type()
)
cfprApComputePnuOSImageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageRn.setDescription("Cisco Firepower compute:PnuOSImage:rn managed object property")
_CfprApComputePnuOSImageImgLFBFFName_Type = SnmpAdminString
_CfprApComputePnuOSImageImgLFBFFName_Object = MibTableColumn
cfprApComputePnuOSImageImgLFBFFName = _CfprApComputePnuOSImageImgLFBFFName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42, 1, 4),
    _CfprApComputePnuOSImageImgLFBFFName_Type()
)
cfprApComputePnuOSImageImgLFBFFName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageImgLFBFFName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageImgLFBFFName.setDescription("Cisco Firepower compute:PnuOSImage:imgLFBFFName managed object property")
_CfprApComputePnuOSImageImgLoc_Type = SnmpAdminString
_CfprApComputePnuOSImageImgLoc_Object = MibTableColumn
cfprApComputePnuOSImageImgLoc = _CfprApComputePnuOSImageImgLoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42, 1, 5),
    _CfprApComputePnuOSImageImgLoc_Type()
)
cfprApComputePnuOSImageImgLoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageImgLoc.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageImgLoc.setDescription("Cisco Firepower compute:PnuOSImage:imgLoc managed object property")
_CfprApComputePnuOSImageImgName_Type = SnmpAdminString
_CfprApComputePnuOSImageImgName_Object = MibTableColumn
cfprApComputePnuOSImageImgName = _CfprApComputePnuOSImageImgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 42, 1, 6),
    _CfprApComputePnuOSImageImgName_Type()
)
cfprApComputePnuOSImageImgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageImgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePnuOSImageImgName.setDescription("Cisco Firepower compute:PnuOSImage:imgName managed object property")
_CfprApComputePoolTable_Object = MibTable
cfprApComputePoolTable = _CfprApComputePoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43)
)
if mibBuilder.loadTexts:
    cfprApComputePoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolTable.setDescription("Cisco Firepower compute:Pool managed object table")
_CfprApComputePoolEntry_Object = MibTableRow
cfprApComputePoolEntry = _CfprApComputePoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1)
)
cfprApComputePoolEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePoolInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolEntry.setDescription("Entry for the cfprApComputePoolTable table.")
_CfprApComputePoolInstanceId_Type = CfprApManagedObjectId
_CfprApComputePoolInstanceId_Object = MibTableColumn
cfprApComputePoolInstanceId = _CfprApComputePoolInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 1),
    _CfprApComputePoolInstanceId_Type()
)
cfprApComputePoolInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePoolInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePoolDn_Type = CfprApManagedObjectDn
_CfprApComputePoolDn_Object = MibTableColumn
cfprApComputePoolDn = _CfprApComputePoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 2),
    _CfprApComputePoolDn_Type()
)
cfprApComputePoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolDn.setDescription("Cisco Firepower compute:Pool:dn managed object property")
_CfprApComputePoolRn_Type = SnmpAdminString
_CfprApComputePoolRn_Object = MibTableColumn
cfprApComputePoolRn = _CfprApComputePoolRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 3),
    _CfprApComputePoolRn_Type()
)
cfprApComputePoolRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolRn.setDescription("Cisco Firepower compute:Pool:rn managed object property")
_CfprApComputePoolAssigned_Type = Gauge32
_CfprApComputePoolAssigned_Object = MibTableColumn
cfprApComputePoolAssigned = _CfprApComputePoolAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 4),
    _CfprApComputePoolAssigned_Type()
)
cfprApComputePoolAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolAssigned.setDescription("Cisco Firepower compute:Pool:assigned managed object property")
_CfprApComputePoolAssignmentOrder_Type = CfprApPoolPoolAssignmentOrder
_CfprApComputePoolAssignmentOrder_Object = MibTableColumn
cfprApComputePoolAssignmentOrder = _CfprApComputePoolAssignmentOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 5),
    _CfprApComputePoolAssignmentOrder_Type()
)
cfprApComputePoolAssignmentOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolAssignmentOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolAssignmentOrder.setDescription("Cisco Firepower compute:Pool:assignmentOrder managed object property")
_CfprApComputePoolDescr_Type = SnmpAdminString
_CfprApComputePoolDescr_Object = MibTableColumn
cfprApComputePoolDescr = _CfprApComputePoolDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 6),
    _CfprApComputePoolDescr_Type()
)
cfprApComputePoolDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolDescr.setDescription("Cisco Firepower compute:Pool:descr managed object property")
_CfprApComputePoolIntId_Type = SnmpAdminString
_CfprApComputePoolIntId_Object = MibTableColumn
cfprApComputePoolIntId = _CfprApComputePoolIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 7),
    _CfprApComputePoolIntId_Type()
)
cfprApComputePoolIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolIntId.setDescription("Cisco Firepower compute:Pool:intId managed object property")
_CfprApComputePoolName_Type = SnmpAdminString
_CfprApComputePoolName_Object = MibTableColumn
cfprApComputePoolName = _CfprApComputePoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 8),
    _CfprApComputePoolName_Type()
)
cfprApComputePoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolName.setDescription("Cisco Firepower compute:Pool:name managed object property")
_CfprApComputePoolPolicyLevel_Type = Gauge32
_CfprApComputePoolPolicyLevel_Object = MibTableColumn
cfprApComputePoolPolicyLevel = _CfprApComputePoolPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 9),
    _CfprApComputePoolPolicyLevel_Type()
)
cfprApComputePoolPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyLevel.setDescription("Cisco Firepower compute:Pool:policyLevel managed object property")
_CfprApComputePoolPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputePoolPolicyOwner_Object = MibTableColumn
cfprApComputePoolPolicyOwner = _CfprApComputePoolPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 10),
    _CfprApComputePoolPolicyOwner_Type()
)
cfprApComputePoolPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyOwner.setDescription("Cisco Firepower compute:Pool:policyOwner managed object property")
_CfprApComputePoolSize_Type = Gauge32
_CfprApComputePoolSize_Object = MibTableColumn
cfprApComputePoolSize = _CfprApComputePoolSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 43, 1, 11),
    _CfprApComputePoolSize_Type()
)
cfprApComputePoolSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolSize.setDescription("Cisco Firepower compute:Pool:size managed object property")
_CfprApComputePoolPolicyRefTable_Object = MibTable
cfprApComputePoolPolicyRefTable = _CfprApComputePoolPolicyRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 44)
)
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefTable.setDescription("Cisco Firepower compute:PoolPolicyRef managed object table")
_CfprApComputePoolPolicyRefEntry_Object = MibTableRow
cfprApComputePoolPolicyRefEntry = _CfprApComputePoolPolicyRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 44, 1)
)
cfprApComputePoolPolicyRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePoolPolicyRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefEntry.setDescription("Entry for the cfprApComputePoolPolicyRefTable table.")
_CfprApComputePoolPolicyRefInstanceId_Type = CfprApManagedObjectId
_CfprApComputePoolPolicyRefInstanceId_Object = MibTableColumn
cfprApComputePoolPolicyRefInstanceId = _CfprApComputePoolPolicyRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 44, 1, 1),
    _CfprApComputePoolPolicyRefInstanceId_Type()
)
cfprApComputePoolPolicyRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePoolPolicyRefDn_Type = CfprApManagedObjectDn
_CfprApComputePoolPolicyRefDn_Object = MibTableColumn
cfprApComputePoolPolicyRefDn = _CfprApComputePoolPolicyRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 44, 1, 2),
    _CfprApComputePoolPolicyRefDn_Type()
)
cfprApComputePoolPolicyRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefDn.setDescription("Cisco Firepower compute:PoolPolicyRef:dn managed object property")
_CfprApComputePoolPolicyRefRn_Type = SnmpAdminString
_CfprApComputePoolPolicyRefRn_Object = MibTableColumn
cfprApComputePoolPolicyRefRn = _CfprApComputePoolPolicyRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 44, 1, 3),
    _CfprApComputePoolPolicyRefRn_Type()
)
cfprApComputePoolPolicyRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefRn.setDescription("Cisco Firepower compute:PoolPolicyRef:rn managed object property")
_CfprApComputePoolPolicyRefId_Type = Unsigned64
_CfprApComputePoolPolicyRefId_Object = MibTableColumn
cfprApComputePoolPolicyRefId = _CfprApComputePoolPolicyRefId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 44, 1, 4),
    _CfprApComputePoolPolicyRefId_Type()
)
cfprApComputePoolPolicyRefId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefId.setDescription("Cisco Firepower compute:PoolPolicyRef:id managed object property")
_CfprApComputePoolPolicyRefPolicyDn_Type = SnmpAdminString
_CfprApComputePoolPolicyRefPolicyDn_Object = MibTableColumn
cfprApComputePoolPolicyRefPolicyDn = _CfprApComputePoolPolicyRefPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 44, 1, 5),
    _CfprApComputePoolPolicyRefPolicyDn_Type()
)
cfprApComputePoolPolicyRefPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolPolicyRefPolicyDn.setDescription("Cisco Firepower compute:PoolPolicyRef:policyDn managed object property")
_CfprApComputePoolableTable_Object = MibTable
cfprApComputePoolableTable = _CfprApComputePoolableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 45)
)
if mibBuilder.loadTexts:
    cfprApComputePoolableTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolableTable.setDescription("Cisco Firepower compute:Poolable managed object table")
_CfprApComputePoolableEntry_Object = MibTableRow
cfprApComputePoolableEntry = _CfprApComputePoolableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 45, 1)
)
cfprApComputePoolableEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePoolableInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePoolableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolableEntry.setDescription("Entry for the cfprApComputePoolableTable table.")
_CfprApComputePoolableInstanceId_Type = CfprApManagedObjectId
_CfprApComputePoolableInstanceId_Object = MibTableColumn
cfprApComputePoolableInstanceId = _CfprApComputePoolableInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 45, 1, 1),
    _CfprApComputePoolableInstanceId_Type()
)
cfprApComputePoolableInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePoolableInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolableInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePoolableDn_Type = CfprApManagedObjectDn
_CfprApComputePoolableDn_Object = MibTableColumn
cfprApComputePoolableDn = _CfprApComputePoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 45, 1, 2),
    _CfprApComputePoolableDn_Type()
)
cfprApComputePoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolableDn.setDescription("Cisco Firepower compute:Poolable:dn managed object property")
_CfprApComputePoolableRn_Type = SnmpAdminString
_CfprApComputePoolableRn_Object = MibTableColumn
cfprApComputePoolableRn = _CfprApComputePoolableRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 45, 1, 3),
    _CfprApComputePoolableRn_Type()
)
cfprApComputePoolableRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolableRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolableRn.setDescription("Cisco Firepower compute:Poolable:rn managed object property")
_CfprApComputePoolableId_Type = Unsigned64
_CfprApComputePoolableId_Object = MibTableColumn
cfprApComputePoolableId = _CfprApComputePoolableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 45, 1, 4),
    _CfprApComputePoolableId_Type()
)
cfprApComputePoolableId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolableId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolableId.setDescription("Cisco Firepower compute:Poolable:id managed object property")
_CfprApComputePoolablePoolDn_Type = SnmpAdminString
_CfprApComputePoolablePoolDn_Object = MibTableColumn
cfprApComputePoolablePoolDn = _CfprApComputePoolablePoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 45, 1, 5),
    _CfprApComputePoolablePoolDn_Type()
)
cfprApComputePoolablePoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolablePoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolablePoolDn.setDescription("Cisco Firepower compute:Poolable:poolDn managed object property")
_CfprApComputePooledRackUnitTable_Object = MibTable
cfprApComputePooledRackUnitTable = _CfprApComputePooledRackUnitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46)
)
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitTable.setDescription("Cisco Firepower compute:PooledRackUnit managed object table")
_CfprApComputePooledRackUnitEntry_Object = MibTableRow
cfprApComputePooledRackUnitEntry = _CfprApComputePooledRackUnitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1)
)
cfprApComputePooledRackUnitEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePooledRackUnitInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitEntry.setDescription("Entry for the cfprApComputePooledRackUnitTable table.")
_CfprApComputePooledRackUnitInstanceId_Type = CfprApManagedObjectId
_CfprApComputePooledRackUnitInstanceId_Object = MibTableColumn
cfprApComputePooledRackUnitInstanceId = _CfprApComputePooledRackUnitInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 1),
    _CfprApComputePooledRackUnitInstanceId_Type()
)
cfprApComputePooledRackUnitInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePooledRackUnitDn_Type = CfprApManagedObjectDn
_CfprApComputePooledRackUnitDn_Object = MibTableColumn
cfprApComputePooledRackUnitDn = _CfprApComputePooledRackUnitDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 2),
    _CfprApComputePooledRackUnitDn_Type()
)
cfprApComputePooledRackUnitDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitDn.setDescription("Cisco Firepower compute:PooledRackUnit:dn managed object property")
_CfprApComputePooledRackUnitRn_Type = SnmpAdminString
_CfprApComputePooledRackUnitRn_Object = MibTableColumn
cfprApComputePooledRackUnitRn = _CfprApComputePooledRackUnitRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 3),
    _CfprApComputePooledRackUnitRn_Type()
)
cfprApComputePooledRackUnitRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitRn.setDescription("Cisco Firepower compute:PooledRackUnit:rn managed object property")
_CfprApComputePooledRackUnitAssigned_Type = TruthValue
_CfprApComputePooledRackUnitAssigned_Object = MibTableColumn
cfprApComputePooledRackUnitAssigned = _CfprApComputePooledRackUnitAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 4),
    _CfprApComputePooledRackUnitAssigned_Type()
)
cfprApComputePooledRackUnitAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitAssigned.setDescription("Cisco Firepower compute:PooledRackUnit:assigned managed object property")
_CfprApComputePooledRackUnitAssignedToDn_Type = SnmpAdminString
_CfprApComputePooledRackUnitAssignedToDn_Object = MibTableColumn
cfprApComputePooledRackUnitAssignedToDn = _CfprApComputePooledRackUnitAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 5),
    _CfprApComputePooledRackUnitAssignedToDn_Type()
)
cfprApComputePooledRackUnitAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitAssignedToDn.setDescription("Cisco Firepower compute:PooledRackUnit:assignedToDn managed object property")
_CfprApComputePooledRackUnitId_Type = CfprApComputePooledRackUnitId
_CfprApComputePooledRackUnitId_Object = MibTableColumn
cfprApComputePooledRackUnitId = _CfprApComputePooledRackUnitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 6),
    _CfprApComputePooledRackUnitId_Type()
)
cfprApComputePooledRackUnitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitId.setDescription("Cisco Firepower compute:PooledRackUnit:id managed object property")
_CfprApComputePooledRackUnitOwner_Type = CfprApComputeOwner
_CfprApComputePooledRackUnitOwner_Object = MibTableColumn
cfprApComputePooledRackUnitOwner = _CfprApComputePooledRackUnitOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 7),
    _CfprApComputePooledRackUnitOwner_Type()
)
cfprApComputePooledRackUnitOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitOwner.setDescription("Cisco Firepower compute:PooledRackUnit:owner managed object property")
_CfprApComputePooledRackUnitPoolableDn_Type = SnmpAdminString
_CfprApComputePooledRackUnitPoolableDn_Object = MibTableColumn
cfprApComputePooledRackUnitPoolableDn = _CfprApComputePooledRackUnitPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 8),
    _CfprApComputePooledRackUnitPoolableDn_Type()
)
cfprApComputePooledRackUnitPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitPoolableDn.setDescription("Cisco Firepower compute:PooledRackUnit:poolableDn managed object property")
_CfprApComputePooledRackUnitPrevAssignedToDn_Type = SnmpAdminString
_CfprApComputePooledRackUnitPrevAssignedToDn_Object = MibTableColumn
cfprApComputePooledRackUnitPrevAssignedToDn = _CfprApComputePooledRackUnitPrevAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 46, 1, 9),
    _CfprApComputePooledRackUnitPrevAssignedToDn_Type()
)
cfprApComputePooledRackUnitPrevAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitPrevAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledRackUnitPrevAssignedToDn.setDescription("Cisco Firepower compute:PooledRackUnit:prevAssignedToDn managed object property")
_CfprApComputePooledSlotTable_Object = MibTable
cfprApComputePooledSlotTable = _CfprApComputePooledSlotTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47)
)
if mibBuilder.loadTexts:
    cfprApComputePooledSlotTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotTable.setDescription("Cisco Firepower compute:PooledSlot managed object table")
_CfprApComputePooledSlotEntry_Object = MibTableRow
cfprApComputePooledSlotEntry = _CfprApComputePooledSlotEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1)
)
cfprApComputePooledSlotEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePooledSlotInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePooledSlotEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotEntry.setDescription("Entry for the cfprApComputePooledSlotTable table.")
_CfprApComputePooledSlotInstanceId_Type = CfprApManagedObjectId
_CfprApComputePooledSlotInstanceId_Object = MibTableColumn
cfprApComputePooledSlotInstanceId = _CfprApComputePooledSlotInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 1),
    _CfprApComputePooledSlotInstanceId_Type()
)
cfprApComputePooledSlotInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePooledSlotDn_Type = CfprApManagedObjectDn
_CfprApComputePooledSlotDn_Object = MibTableColumn
cfprApComputePooledSlotDn = _CfprApComputePooledSlotDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 2),
    _CfprApComputePooledSlotDn_Type()
)
cfprApComputePooledSlotDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotDn.setDescription("Cisco Firepower compute:PooledSlot:dn managed object property")
_CfprApComputePooledSlotRn_Type = SnmpAdminString
_CfprApComputePooledSlotRn_Object = MibTableColumn
cfprApComputePooledSlotRn = _CfprApComputePooledSlotRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 3),
    _CfprApComputePooledSlotRn_Type()
)
cfprApComputePooledSlotRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotRn.setDescription("Cisco Firepower compute:PooledSlot:rn managed object property")
_CfprApComputePooledSlotAssigned_Type = TruthValue
_CfprApComputePooledSlotAssigned_Object = MibTableColumn
cfprApComputePooledSlotAssigned = _CfprApComputePooledSlotAssigned_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 4),
    _CfprApComputePooledSlotAssigned_Type()
)
cfprApComputePooledSlotAssigned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotAssigned.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotAssigned.setDescription("Cisco Firepower compute:PooledSlot:assigned managed object property")
_CfprApComputePooledSlotAssignedToDn_Type = SnmpAdminString
_CfprApComputePooledSlotAssignedToDn_Object = MibTableColumn
cfprApComputePooledSlotAssignedToDn = _CfprApComputePooledSlotAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 5),
    _CfprApComputePooledSlotAssignedToDn_Type()
)
cfprApComputePooledSlotAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotAssignedToDn.setDescription("Cisco Firepower compute:PooledSlot:assignedToDn managed object property")
_CfprApComputePooledSlotChassisId_Type = Gauge32
_CfprApComputePooledSlotChassisId_Object = MibTableColumn
cfprApComputePooledSlotChassisId = _CfprApComputePooledSlotChassisId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 6),
    _CfprApComputePooledSlotChassisId_Type()
)
cfprApComputePooledSlotChassisId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotChassisId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotChassisId.setDescription("Cisco Firepower compute:PooledSlot:chassisId managed object property")
_CfprApComputePooledSlotOwner_Type = CfprApComputeOwner
_CfprApComputePooledSlotOwner_Object = MibTableColumn
cfprApComputePooledSlotOwner = _CfprApComputePooledSlotOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 7),
    _CfprApComputePooledSlotOwner_Type()
)
cfprApComputePooledSlotOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotOwner.setDescription("Cisco Firepower compute:PooledSlot:owner managed object property")
_CfprApComputePooledSlotPoolableDn_Type = SnmpAdminString
_CfprApComputePooledSlotPoolableDn_Object = MibTableColumn
cfprApComputePooledSlotPoolableDn = _CfprApComputePooledSlotPoolableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 8),
    _CfprApComputePooledSlotPoolableDn_Type()
)
cfprApComputePooledSlotPoolableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotPoolableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotPoolableDn.setDescription("Cisco Firepower compute:PooledSlot:poolableDn managed object property")
_CfprApComputePooledSlotPrevAssignedToDn_Type = SnmpAdminString
_CfprApComputePooledSlotPrevAssignedToDn_Object = MibTableColumn
cfprApComputePooledSlotPrevAssignedToDn = _CfprApComputePooledSlotPrevAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 9),
    _CfprApComputePooledSlotPrevAssignedToDn_Type()
)
cfprApComputePooledSlotPrevAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotPrevAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotPrevAssignedToDn.setDescription("Cisco Firepower compute:PooledSlot:prevAssignedToDn managed object property")
_CfprApComputePooledSlotSlotId_Type = CfprApComputePooledSlotSlotId
_CfprApComputePooledSlotSlotId_Object = MibTableColumn
cfprApComputePooledSlotSlotId = _CfprApComputePooledSlotSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 47, 1, 10),
    _CfprApComputePooledSlotSlotId_Type()
)
cfprApComputePooledSlotSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePooledSlotSlotId.setDescription("Cisco Firepower compute:PooledSlot:slotId managed object property")
_CfprApComputePoolingPolicyTable_Object = MibTable
cfprApComputePoolingPolicyTable = _CfprApComputePoolingPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48)
)
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyTable.setDescription("Cisco Firepower compute:PoolingPolicy managed object table")
_CfprApComputePoolingPolicyEntry_Object = MibTableRow
cfprApComputePoolingPolicyEntry = _CfprApComputePoolingPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1)
)
cfprApComputePoolingPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePoolingPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyEntry.setDescription("Entry for the cfprApComputePoolingPolicyTable table.")
_CfprApComputePoolingPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputePoolingPolicyInstanceId_Object = MibTableColumn
cfprApComputePoolingPolicyInstanceId = _CfprApComputePoolingPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 1),
    _CfprApComputePoolingPolicyInstanceId_Type()
)
cfprApComputePoolingPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePoolingPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputePoolingPolicyDn_Object = MibTableColumn
cfprApComputePoolingPolicyDn = _CfprApComputePoolingPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 2),
    _CfprApComputePoolingPolicyDn_Type()
)
cfprApComputePoolingPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyDn.setDescription("Cisco Firepower compute:PoolingPolicy:dn managed object property")
_CfprApComputePoolingPolicyRn_Type = SnmpAdminString
_CfprApComputePoolingPolicyRn_Object = MibTableColumn
cfprApComputePoolingPolicyRn = _CfprApComputePoolingPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 3),
    _CfprApComputePoolingPolicyRn_Type()
)
cfprApComputePoolingPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyRn.setDescription("Cisco Firepower compute:PoolingPolicy:rn managed object property")
_CfprApComputePoolingPolicyDescr_Type = SnmpAdminString
_CfprApComputePoolingPolicyDescr_Object = MibTableColumn
cfprApComputePoolingPolicyDescr = _CfprApComputePoolingPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 4),
    _CfprApComputePoolingPolicyDescr_Type()
)
cfprApComputePoolingPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyDescr.setDescription("Cisco Firepower compute:PoolingPolicy:descr managed object property")
_CfprApComputePoolingPolicyIntId_Type = SnmpAdminString
_CfprApComputePoolingPolicyIntId_Object = MibTableColumn
cfprApComputePoolingPolicyIntId = _CfprApComputePoolingPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 5),
    _CfprApComputePoolingPolicyIntId_Type()
)
cfprApComputePoolingPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyIntId.setDescription("Cisco Firepower compute:PoolingPolicy:intId managed object property")
_CfprApComputePoolingPolicyName_Type = SnmpAdminString
_CfprApComputePoolingPolicyName_Object = MibTableColumn
cfprApComputePoolingPolicyName = _CfprApComputePoolingPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 6),
    _CfprApComputePoolingPolicyName_Type()
)
cfprApComputePoolingPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyName.setDescription("Cisco Firepower compute:PoolingPolicy:name managed object property")
_CfprApComputePoolingPolicyPolicyLevel_Type = Gauge32
_CfprApComputePoolingPolicyPolicyLevel_Object = MibTableColumn
cfprApComputePoolingPolicyPolicyLevel = _CfprApComputePoolingPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 7),
    _CfprApComputePoolingPolicyPolicyLevel_Type()
)
cfprApComputePoolingPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyPolicyLevel.setDescription("Cisco Firepower compute:PoolingPolicy:policyLevel managed object property")
_CfprApComputePoolingPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputePoolingPolicyPolicyOwner_Object = MibTableColumn
cfprApComputePoolingPolicyPolicyOwner = _CfprApComputePoolingPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 8),
    _CfprApComputePoolingPolicyPolicyOwner_Type()
)
cfprApComputePoolingPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyPolicyOwner.setDescription("Cisco Firepower compute:PoolingPolicy:policyOwner managed object property")
_CfprApComputePoolingPolicyPoolDn_Type = SnmpAdminString
_CfprApComputePoolingPolicyPoolDn_Object = MibTableColumn
cfprApComputePoolingPolicyPoolDn = _CfprApComputePoolingPolicyPoolDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 9),
    _CfprApComputePoolingPolicyPoolDn_Type()
)
cfprApComputePoolingPolicyPoolDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyPoolDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyPoolDn.setDescription("Cisco Firepower compute:PoolingPolicy:poolDn managed object property")
_CfprApComputePoolingPolicyQualifier_Type = SnmpAdminString
_CfprApComputePoolingPolicyQualifier_Object = MibTableColumn
cfprApComputePoolingPolicyQualifier = _CfprApComputePoolingPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 48, 1, 10),
    _CfprApComputePoolingPolicyQualifier_Type()
)
cfprApComputePoolingPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePoolingPolicyQualifier.setDescription("Cisco Firepower compute:PoolingPolicy:qualifier managed object property")
_CfprApComputePsuControlTable_Object = MibTable
cfprApComputePsuControlTable = _CfprApComputePsuControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49)
)
if mibBuilder.loadTexts:
    cfprApComputePsuControlTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlTable.setDescription("Cisco Firepower compute:PsuControl managed object table")
_CfprApComputePsuControlEntry_Object = MibTableRow
cfprApComputePsuControlEntry = _CfprApComputePsuControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1)
)
cfprApComputePsuControlEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePsuControlInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePsuControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlEntry.setDescription("Entry for the cfprApComputePsuControlTable table.")
_CfprApComputePsuControlInstanceId_Type = CfprApManagedObjectId
_CfprApComputePsuControlInstanceId_Object = MibTableColumn
cfprApComputePsuControlInstanceId = _CfprApComputePsuControlInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 1),
    _CfprApComputePsuControlInstanceId_Type()
)
cfprApComputePsuControlInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePsuControlInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePsuControlDn_Type = CfprApManagedObjectDn
_CfprApComputePsuControlDn_Object = MibTableColumn
cfprApComputePsuControlDn = _CfprApComputePsuControlDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 2),
    _CfprApComputePsuControlDn_Type()
)
cfprApComputePsuControlDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlDn.setDescription("Cisco Firepower compute:PsuControl:dn managed object property")
_CfprApComputePsuControlRn_Type = SnmpAdminString
_CfprApComputePsuControlRn_Object = MibTableColumn
cfprApComputePsuControlRn = _CfprApComputePsuControlRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 3),
    _CfprApComputePsuControlRn_Type()
)
cfprApComputePsuControlRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlRn.setDescription("Cisco Firepower compute:PsuControl:rn managed object property")
_CfprApComputePsuControlClusterState_Type = CfprApComputePsuClusterState
_CfprApComputePsuControlClusterState_Object = MibTableColumn
cfprApComputePsuControlClusterState = _CfprApComputePsuControlClusterState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 4),
    _CfprApComputePsuControlClusterState_Type()
)
cfprApComputePsuControlClusterState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlClusterState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlClusterState.setDescription("Cisco Firepower compute:PsuControl:clusterState managed object property")
_CfprApComputePsuControlDescr_Type = SnmpAdminString
_CfprApComputePsuControlDescr_Object = MibTableColumn
cfprApComputePsuControlDescr = _CfprApComputePsuControlDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 5),
    _CfprApComputePsuControlDescr_Type()
)
cfprApComputePsuControlDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlDescr.setDescription("Cisco Firepower compute:PsuControl:descr managed object property")
_CfprApComputePsuControlInputPowerState_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputePsuControlInputPowerState_Object = MibTableColumn
cfprApComputePsuControlInputPowerState = _CfprApComputePsuControlInputPowerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 6),
    _CfprApComputePsuControlInputPowerState_Type()
)
cfprApComputePsuControlInputPowerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlInputPowerState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlInputPowerState.setDescription("Cisco Firepower compute:PsuControl:inputPowerState managed object property")
_CfprApComputePsuControlIntId_Type = SnmpAdminString
_CfprApComputePsuControlIntId_Object = MibTableColumn
cfprApComputePsuControlIntId = _CfprApComputePsuControlIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 7),
    _CfprApComputePsuControlIntId_Type()
)
cfprApComputePsuControlIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlIntId.setDescription("Cisco Firepower compute:PsuControl:intId managed object property")
_CfprApComputePsuControlName_Type = SnmpAdminString
_CfprApComputePsuControlName_Object = MibTableColumn
cfprApComputePsuControlName = _CfprApComputePsuControlName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 8),
    _CfprApComputePsuControlName_Type()
)
cfprApComputePsuControlName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlName.setDescription("Cisco Firepower compute:PsuControl:name managed object property")
_CfprApComputePsuControlOperQualifier_Type = CfprApComputePsuRedundancyOperQualifier
_CfprApComputePsuControlOperQualifier_Object = MibTableColumn
cfprApComputePsuControlOperQualifier = _CfprApComputePsuControlOperQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 9),
    _CfprApComputePsuControlOperQualifier_Type()
)
cfprApComputePsuControlOperQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlOperQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlOperQualifier.setDescription("Cisco Firepower compute:PsuControl:operQualifier managed object property")
_CfprApComputePsuControlOperState_Type = CfprApComputePsuRedundancyOperState
_CfprApComputePsuControlOperState_Object = MibTableColumn
cfprApComputePsuControlOperState = _CfprApComputePsuControlOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 10),
    _CfprApComputePsuControlOperState_Type()
)
cfprApComputePsuControlOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlOperState.setDescription("Cisco Firepower compute:PsuControl:operState managed object property")
_CfprApComputePsuControlOutputPowerState_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputePsuControlOutputPowerState_Object = MibTableColumn
cfprApComputePsuControlOutputPowerState = _CfprApComputePsuControlOutputPowerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 11),
    _CfprApComputePsuControlOutputPowerState_Type()
)
cfprApComputePsuControlOutputPowerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlOutputPowerState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlOutputPowerState.setDescription("Cisco Firepower compute:PsuControl:outputPowerState managed object property")
_CfprApComputePsuControlPolicyLevel_Type = Gauge32
_CfprApComputePsuControlPolicyLevel_Object = MibTableColumn
cfprApComputePsuControlPolicyLevel = _CfprApComputePsuControlPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 12),
    _CfprApComputePsuControlPolicyLevel_Type()
)
cfprApComputePsuControlPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlPolicyLevel.setDescription("Cisco Firepower compute:PsuControl:policyLevel managed object property")
_CfprApComputePsuControlPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputePsuControlPolicyOwner_Object = MibTableColumn
cfprApComputePsuControlPolicyOwner = _CfprApComputePsuControlPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 13),
    _CfprApComputePsuControlPolicyOwner_Type()
)
cfprApComputePsuControlPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlPolicyOwner.setDescription("Cisco Firepower compute:PsuControl:policyOwner managed object property")
_CfprApComputePsuControlRedundancy_Type = CfprApComputePsuControlRedundancy
_CfprApComputePsuControlRedundancy_Object = MibTableColumn
cfprApComputePsuControlRedundancy = _CfprApComputePsuControlRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 49, 1, 14),
    _CfprApComputePsuControlRedundancy_Type()
)
cfprApComputePsuControlRedundancy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuControlRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuControlRedundancy.setDescription("Cisco Firepower compute:PsuControl:redundancy managed object property")
_CfprApComputePsuPolicyTable_Object = MibTable
cfprApComputePsuPolicyTable = _CfprApComputePsuPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50)
)
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyTable.setDescription("Cisco Firepower compute:PsuPolicy managed object table")
_CfprApComputePsuPolicyEntry_Object = MibTableRow
cfprApComputePsuPolicyEntry = _CfprApComputePsuPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1)
)
cfprApComputePsuPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputePsuPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyEntry.setDescription("Entry for the cfprApComputePsuPolicyTable table.")
_CfprApComputePsuPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputePsuPolicyInstanceId_Object = MibTableColumn
cfprApComputePsuPolicyInstanceId = _CfprApComputePsuPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 1),
    _CfprApComputePsuPolicyInstanceId_Type()
)
cfprApComputePsuPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputePsuPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputePsuPolicyDn_Object = MibTableColumn
cfprApComputePsuPolicyDn = _CfprApComputePsuPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 2),
    _CfprApComputePsuPolicyDn_Type()
)
cfprApComputePsuPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyDn.setDescription("Cisco Firepower compute:PsuPolicy:dn managed object property")
_CfprApComputePsuPolicyRn_Type = SnmpAdminString
_CfprApComputePsuPolicyRn_Object = MibTableColumn
cfprApComputePsuPolicyRn = _CfprApComputePsuPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 3),
    _CfprApComputePsuPolicyRn_Type()
)
cfprApComputePsuPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyRn.setDescription("Cisco Firepower compute:PsuPolicy:rn managed object property")
_CfprApComputePsuPolicyDescr_Type = SnmpAdminString
_CfprApComputePsuPolicyDescr_Object = MibTableColumn
cfprApComputePsuPolicyDescr = _CfprApComputePsuPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 4),
    _CfprApComputePsuPolicyDescr_Type()
)
cfprApComputePsuPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyDescr.setDescription("Cisco Firepower compute:PsuPolicy:descr managed object property")
_CfprApComputePsuPolicyIntId_Type = SnmpAdminString
_CfprApComputePsuPolicyIntId_Object = MibTableColumn
cfprApComputePsuPolicyIntId = _CfprApComputePsuPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 5),
    _CfprApComputePsuPolicyIntId_Type()
)
cfprApComputePsuPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyIntId.setDescription("Cisco Firepower compute:PsuPolicy:intId managed object property")
_CfprApComputePsuPolicyName_Type = SnmpAdminString
_CfprApComputePsuPolicyName_Object = MibTableColumn
cfprApComputePsuPolicyName = _CfprApComputePsuPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 6),
    _CfprApComputePsuPolicyName_Type()
)
cfprApComputePsuPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyName.setDescription("Cisco Firepower compute:PsuPolicy:name managed object property")
_CfprApComputePsuPolicyPolicyLevel_Type = Gauge32
_CfprApComputePsuPolicyPolicyLevel_Object = MibTableColumn
cfprApComputePsuPolicyPolicyLevel = _CfprApComputePsuPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 7),
    _CfprApComputePsuPolicyPolicyLevel_Type()
)
cfprApComputePsuPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyPolicyLevel.setDescription("Cisco Firepower compute:PsuPolicy:policyLevel managed object property")
_CfprApComputePsuPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputePsuPolicyPolicyOwner_Object = MibTableColumn
cfprApComputePsuPolicyPolicyOwner = _CfprApComputePsuPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 8),
    _CfprApComputePsuPolicyPolicyOwner_Type()
)
cfprApComputePsuPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyPolicyOwner.setDescription("Cisco Firepower compute:PsuPolicy:policyOwner managed object property")
_CfprApComputePsuPolicyRedundancy_Type = CfprApComputePsuRedundancy
_CfprApComputePsuPolicyRedundancy_Object = MibTableColumn
cfprApComputePsuPolicyRedundancy = _CfprApComputePsuPolicyRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 50, 1, 9),
    _CfprApComputePsuPolicyRedundancy_Type()
)
cfprApComputePsuPolicyRedundancy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputePsuPolicyRedundancy.setDescription("Cisco Firepower compute:PsuPolicy:redundancy managed object property")
_CfprApComputeQualTable_Object = MibTable
cfprApComputeQualTable = _CfprApComputeQualTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51)
)
if mibBuilder.loadTexts:
    cfprApComputeQualTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualTable.setDescription("Cisco Firepower compute:Qual managed object table")
_CfprApComputeQualEntry_Object = MibTableRow
cfprApComputeQualEntry = _CfprApComputeQualEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1)
)
cfprApComputeQualEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeQualInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeQualEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualEntry.setDescription("Entry for the cfprApComputeQualTable table.")
_CfprApComputeQualInstanceId_Type = CfprApManagedObjectId
_CfprApComputeQualInstanceId_Object = MibTableColumn
cfprApComputeQualInstanceId = _CfprApComputeQualInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 1),
    _CfprApComputeQualInstanceId_Type()
)
cfprApComputeQualInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeQualInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeQualDn_Type = CfprApManagedObjectDn
_CfprApComputeQualDn_Object = MibTableColumn
cfprApComputeQualDn = _CfprApComputeQualDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 2),
    _CfprApComputeQualDn_Type()
)
cfprApComputeQualDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeQualDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualDn.setDescription("Cisco Firepower compute:Qual:dn managed object property")
_CfprApComputeQualRn_Type = SnmpAdminString
_CfprApComputeQualRn_Object = MibTableColumn
cfprApComputeQualRn = _CfprApComputeQualRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 3),
    _CfprApComputeQualRn_Type()
)
cfprApComputeQualRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeQualRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualRn.setDescription("Cisco Firepower compute:Qual:rn managed object property")
_CfprApComputeQualDescr_Type = SnmpAdminString
_CfprApComputeQualDescr_Object = MibTableColumn
cfprApComputeQualDescr = _CfprApComputeQualDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 4),
    _CfprApComputeQualDescr_Type()
)
cfprApComputeQualDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeQualDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualDescr.setDescription("Cisco Firepower compute:Qual:descr managed object property")
_CfprApComputeQualIntId_Type = SnmpAdminString
_CfprApComputeQualIntId_Object = MibTableColumn
cfprApComputeQualIntId = _CfprApComputeQualIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 5),
    _CfprApComputeQualIntId_Type()
)
cfprApComputeQualIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeQualIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualIntId.setDescription("Cisco Firepower compute:Qual:intId managed object property")
_CfprApComputeQualName_Type = SnmpAdminString
_CfprApComputeQualName_Object = MibTableColumn
cfprApComputeQualName = _CfprApComputeQualName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 6),
    _CfprApComputeQualName_Type()
)
cfprApComputeQualName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeQualName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualName.setDescription("Cisco Firepower compute:Qual:name managed object property")
_CfprApComputeQualPolicyLevel_Type = Gauge32
_CfprApComputeQualPolicyLevel_Object = MibTableColumn
cfprApComputeQualPolicyLevel = _CfprApComputeQualPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 7),
    _CfprApComputeQualPolicyLevel_Type()
)
cfprApComputeQualPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeQualPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualPolicyLevel.setDescription("Cisco Firepower compute:Qual:policyLevel managed object property")
_CfprApComputeQualPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeQualPolicyOwner_Object = MibTableColumn
cfprApComputeQualPolicyOwner = _CfprApComputeQualPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 51, 1, 8),
    _CfprApComputeQualPolicyOwner_Type()
)
cfprApComputeQualPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeQualPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeQualPolicyOwner.setDescription("Cisco Firepower compute:Qual:policyOwner managed object property")
_CfprApComputeRackQualTable_Object = MibTable
cfprApComputeRackQualTable = _CfprApComputeRackQualTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 52)
)
if mibBuilder.loadTexts:
    cfprApComputeRackQualTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackQualTable.setDescription("Cisco Firepower compute:RackQual managed object table")
_CfprApComputeRackQualEntry_Object = MibTableRow
cfprApComputeRackQualEntry = _CfprApComputeRackQualEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 52, 1)
)
cfprApComputeRackQualEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeRackQualInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeRackQualEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackQualEntry.setDescription("Entry for the cfprApComputeRackQualTable table.")
_CfprApComputeRackQualInstanceId_Type = CfprApManagedObjectId
_CfprApComputeRackQualInstanceId_Object = MibTableColumn
cfprApComputeRackQualInstanceId = _CfprApComputeRackQualInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 52, 1, 1),
    _CfprApComputeRackQualInstanceId_Type()
)
cfprApComputeRackQualInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeRackQualInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackQualInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeRackQualDn_Type = CfprApManagedObjectDn
_CfprApComputeRackQualDn_Object = MibTableColumn
cfprApComputeRackQualDn = _CfprApComputeRackQualDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 52, 1, 2),
    _CfprApComputeRackQualDn_Type()
)
cfprApComputeRackQualDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackQualDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackQualDn.setDescription("Cisco Firepower compute:RackQual:dn managed object property")
_CfprApComputeRackQualRn_Type = SnmpAdminString
_CfprApComputeRackQualRn_Object = MibTableColumn
cfprApComputeRackQualRn = _CfprApComputeRackQualRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 52, 1, 3),
    _CfprApComputeRackQualRn_Type()
)
cfprApComputeRackQualRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackQualRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackQualRn.setDescription("Cisco Firepower compute:RackQual:rn managed object property")
_CfprApComputeRackQualMaxId_Type = CfprApComputeRackQualMaxId
_CfprApComputeRackQualMaxId_Object = MibTableColumn
cfprApComputeRackQualMaxId = _CfprApComputeRackQualMaxId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 52, 1, 4),
    _CfprApComputeRackQualMaxId_Type()
)
cfprApComputeRackQualMaxId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackQualMaxId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackQualMaxId.setDescription("Cisco Firepower compute:RackQual:maxId managed object property")
_CfprApComputeRackQualMinId_Type = CfprApComputeRackQualMinId
_CfprApComputeRackQualMinId_Object = MibTableColumn
cfprApComputeRackQualMinId = _CfprApComputeRackQualMinId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 52, 1, 5),
    _CfprApComputeRackQualMinId_Type()
)
cfprApComputeRackQualMinId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackQualMinId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackQualMinId.setDescription("Cisco Firepower compute:RackQual:minId managed object property")
_CfprApComputeRackUnitTable_Object = MibTable
cfprApComputeRackUnitTable = _CfprApComputeRackUnitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53)
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitTable.setDescription("Cisco Firepower compute:RackUnit managed object table")
_CfprApComputeRackUnitEntry_Object = MibTableRow
cfprApComputeRackUnitEntry = _CfprApComputeRackUnitEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1)
)
cfprApComputeRackUnitEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeRackUnitInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitEntry.setDescription("Entry for the cfprApComputeRackUnitTable table.")
_CfprApComputeRackUnitInstanceId_Type = CfprApManagedObjectId
_CfprApComputeRackUnitInstanceId_Object = MibTableColumn
cfprApComputeRackUnitInstanceId = _CfprApComputeRackUnitInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 1),
    _CfprApComputeRackUnitInstanceId_Type()
)
cfprApComputeRackUnitInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeRackUnitDn_Type = CfprApManagedObjectDn
_CfprApComputeRackUnitDn_Object = MibTableColumn
cfprApComputeRackUnitDn = _CfprApComputeRackUnitDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 2),
    _CfprApComputeRackUnitDn_Type()
)
cfprApComputeRackUnitDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitDn.setDescription("Cisco Firepower compute:RackUnit:dn managed object property")
_CfprApComputeRackUnitRn_Type = SnmpAdminString
_CfprApComputeRackUnitRn_Object = MibTableColumn
cfprApComputeRackUnitRn = _CfprApComputeRackUnitRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 3),
    _CfprApComputeRackUnitRn_Type()
)
cfprApComputeRackUnitRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitRn.setDescription("Cisco Firepower compute:RackUnit:rn managed object property")
_CfprApComputeRackUnitAdminPower_Type = CfprApComputeAdminPowerState
_CfprApComputeRackUnitAdminPower_Object = MibTableColumn
cfprApComputeRackUnitAdminPower = _CfprApComputeRackUnitAdminPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 4),
    _CfprApComputeRackUnitAdminPower_Type()
)
cfprApComputeRackUnitAdminPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAdminPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAdminPower.setDescription("Cisco Firepower compute:RackUnit:adminPower managed object property")
_CfprApComputeRackUnitAdminState_Type = CfprApComputeAdminState
_CfprApComputeRackUnitAdminState_Object = MibTableColumn
cfprApComputeRackUnitAdminState = _CfprApComputeRackUnitAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 5),
    _CfprApComputeRackUnitAdminState_Type()
)
cfprApComputeRackUnitAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAdminState.setDescription("Cisco Firepower compute:RackUnit:adminState managed object property")
_CfprApComputeRackUnitAssignedToDn_Type = SnmpAdminString
_CfprApComputeRackUnitAssignedToDn_Object = MibTableColumn
cfprApComputeRackUnitAssignedToDn = _CfprApComputeRackUnitAssignedToDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 6),
    _CfprApComputeRackUnitAssignedToDn_Type()
)
cfprApComputeRackUnitAssignedToDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAssignedToDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAssignedToDn.setDescription("Cisco Firepower compute:RackUnit:assignedToDn managed object property")
_CfprApComputeRackUnitAssociation_Type = CfprApComputeAssociation
_CfprApComputeRackUnitAssociation_Object = MibTableColumn
cfprApComputeRackUnitAssociation = _CfprApComputeRackUnitAssociation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 7),
    _CfprApComputeRackUnitAssociation_Type()
)
cfprApComputeRackUnitAssociation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAssociation.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAssociation.setDescription("Cisco Firepower compute:RackUnit:association managed object property")
_CfprApComputeRackUnitAvailability_Type = CfprApComputeAvailability
_CfprApComputeRackUnitAvailability_Object = MibTableColumn
cfprApComputeRackUnitAvailability = _CfprApComputeRackUnitAvailability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 8),
    _CfprApComputeRackUnitAvailability_Type()
)
cfprApComputeRackUnitAvailability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAvailability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAvailability.setDescription("Cisco Firepower compute:RackUnit:availability managed object property")
_CfprApComputeRackUnitAvailableMemory_Type = Gauge32
_CfprApComputeRackUnitAvailableMemory_Object = MibTableColumn
cfprApComputeRackUnitAvailableMemory = _CfprApComputeRackUnitAvailableMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 9),
    _CfprApComputeRackUnitAvailableMemory_Type()
)
cfprApComputeRackUnitAvailableMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAvailableMemory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitAvailableMemory.setDescription("Cisco Firepower compute:RackUnit:availableMemory managed object property")
_CfprApComputeRackUnitCheckPoint_Type = CfprApComputeCheckPoint
_CfprApComputeRackUnitCheckPoint_Object = MibTableColumn
cfprApComputeRackUnitCheckPoint = _CfprApComputeRackUnitCheckPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 10),
    _CfprApComputeRackUnitCheckPoint_Type()
)
cfprApComputeRackUnitCheckPoint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitCheckPoint.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitCheckPoint.setDescription("Cisco Firepower compute:RackUnit:checkPoint managed object property")
_CfprApComputeRackUnitConnPath_Type = CfprApEquipmentConnectionStatus
_CfprApComputeRackUnitConnPath_Object = MibTableColumn
cfprApComputeRackUnitConnPath = _CfprApComputeRackUnitConnPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 11),
    _CfprApComputeRackUnitConnPath_Type()
)
cfprApComputeRackUnitConnPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitConnPath.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitConnPath.setDescription("Cisco Firepower compute:RackUnit:connPath managed object property")
_CfprApComputeRackUnitConnStatus_Type = CfprApEquipmentConnectionStatus
_CfprApComputeRackUnitConnStatus_Object = MibTableColumn
cfprApComputeRackUnitConnStatus = _CfprApComputeRackUnitConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 12),
    _CfprApComputeRackUnitConnStatus_Type()
)
cfprApComputeRackUnitConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitConnStatus.setDescription("Cisco Firepower compute:RackUnit:connStatus managed object property")
_CfprApComputeRackUnitDescr_Type = SnmpAdminString
_CfprApComputeRackUnitDescr_Object = MibTableColumn
cfprApComputeRackUnitDescr = _CfprApComputeRackUnitDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 13),
    _CfprApComputeRackUnitDescr_Type()
)
cfprApComputeRackUnitDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitDescr.setDescription("Cisco Firepower compute:RackUnit:descr managed object property")
_CfprApComputeRackUnitDiscovery_Type = CfprApComputeDiscovery
_CfprApComputeRackUnitDiscovery_Object = MibTableColumn
cfprApComputeRackUnitDiscovery = _CfprApComputeRackUnitDiscovery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 14),
    _CfprApComputeRackUnitDiscovery_Type()
)
cfprApComputeRackUnitDiscovery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitDiscovery.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitDiscovery.setDescription("Cisco Firepower compute:RackUnit:discovery managed object property")
_CfprApComputeRackUnitFltAggr_Type = Unsigned64
_CfprApComputeRackUnitFltAggr_Object = MibTableColumn
cfprApComputeRackUnitFltAggr = _CfprApComputeRackUnitFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 15),
    _CfprApComputeRackUnitFltAggr_Type()
)
cfprApComputeRackUnitFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFltAggr.setDescription("Cisco Firepower compute:RackUnit:fltAggr managed object property")
_CfprApComputeRackUnitFsmDescr_Type = SnmpAdminString
_CfprApComputeRackUnitFsmDescr_Object = MibTableColumn
cfprApComputeRackUnitFsmDescr = _CfprApComputeRackUnitFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 16),
    _CfprApComputeRackUnitFsmDescr_Type()
)
cfprApComputeRackUnitFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmDescr.setDescription("Cisco Firepower compute:RackUnit:fsmDescr managed object property")
_CfprApComputeRackUnitFsmPrev_Type = SnmpAdminString
_CfprApComputeRackUnitFsmPrev_Object = MibTableColumn
cfprApComputeRackUnitFsmPrev = _CfprApComputeRackUnitFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 17),
    _CfprApComputeRackUnitFsmPrev_Type()
)
cfprApComputeRackUnitFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmPrev.setDescription("Cisco Firepower compute:RackUnit:fsmPrev managed object property")
_CfprApComputeRackUnitFsmProgr_Type = Gauge32
_CfprApComputeRackUnitFsmProgr_Object = MibTableColumn
cfprApComputeRackUnitFsmProgr = _CfprApComputeRackUnitFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 18),
    _CfprApComputeRackUnitFsmProgr_Type()
)
cfprApComputeRackUnitFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmProgr.setDescription("Cisco Firepower compute:RackUnit:fsmProgr managed object property")
_CfprApComputeRackUnitFsmRmtInvErrCode_Type = Gauge32
_CfprApComputeRackUnitFsmRmtInvErrCode_Object = MibTableColumn
cfprApComputeRackUnitFsmRmtInvErrCode = _CfprApComputeRackUnitFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 19),
    _CfprApComputeRackUnitFsmRmtInvErrCode_Type()
)
cfprApComputeRackUnitFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtInvErrCode.setDescription("Cisco Firepower compute:RackUnit:fsmRmtInvErrCode managed object property")
_CfprApComputeRackUnitFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApComputeRackUnitFsmRmtInvErrDescr_Object = MibTableColumn
cfprApComputeRackUnitFsmRmtInvErrDescr = _CfprApComputeRackUnitFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 20),
    _CfprApComputeRackUnitFsmRmtInvErrDescr_Type()
)
cfprApComputeRackUnitFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtInvErrDescr.setDescription("Cisco Firepower compute:RackUnit:fsmRmtInvErrDescr managed object property")
_CfprApComputeRackUnitFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApComputeRackUnitFsmRmtInvRslt_Object = MibTableColumn
cfprApComputeRackUnitFsmRmtInvRslt = _CfprApComputeRackUnitFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 21),
    _CfprApComputeRackUnitFsmRmtInvRslt_Type()
)
cfprApComputeRackUnitFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtInvRslt.setDescription("Cisco Firepower compute:RackUnit:fsmRmtInvRslt managed object property")
_CfprApComputeRackUnitFsmStageDescr_Type = SnmpAdminString
_CfprApComputeRackUnitFsmStageDescr_Object = MibTableColumn
cfprApComputeRackUnitFsmStageDescr = _CfprApComputeRackUnitFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 22),
    _CfprApComputeRackUnitFsmStageDescr_Type()
)
cfprApComputeRackUnitFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageDescr.setDescription("Cisco Firepower compute:RackUnit:fsmStageDescr managed object property")
_CfprApComputeRackUnitFsmStamp_Type = DateAndTime
_CfprApComputeRackUnitFsmStamp_Object = MibTableColumn
cfprApComputeRackUnitFsmStamp = _CfprApComputeRackUnitFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 23),
    _CfprApComputeRackUnitFsmStamp_Type()
)
cfprApComputeRackUnitFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStamp.setDescription("Cisco Firepower compute:RackUnit:fsmStamp managed object property")
_CfprApComputeRackUnitFsmStatus_Type = SnmpAdminString
_CfprApComputeRackUnitFsmStatus_Object = MibTableColumn
cfprApComputeRackUnitFsmStatus = _CfprApComputeRackUnitFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 24),
    _CfprApComputeRackUnitFsmStatus_Type()
)
cfprApComputeRackUnitFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStatus.setDescription("Cisco Firepower compute:RackUnit:fsmStatus managed object property")
_CfprApComputeRackUnitFsmTry_Type = Gauge32
_CfprApComputeRackUnitFsmTry_Object = MibTableColumn
cfprApComputeRackUnitFsmTry = _CfprApComputeRackUnitFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 25),
    _CfprApComputeRackUnitFsmTry_Type()
)
cfprApComputeRackUnitFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmTry.setDescription("Cisco Firepower compute:RackUnit:fsmTry managed object property")
_CfprApComputeRackUnitId_Type = CfprApComputeRackUnitId
_CfprApComputeRackUnitId_Object = MibTableColumn
cfprApComputeRackUnitId = _CfprApComputeRackUnitId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 26),
    _CfprApComputeRackUnitId_Type()
)
cfprApComputeRackUnitId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitId.setDescription("Cisco Firepower compute:RackUnit:id managed object property")
_CfprApComputeRackUnitIntId_Type = SnmpAdminString
_CfprApComputeRackUnitIntId_Object = MibTableColumn
cfprApComputeRackUnitIntId = _CfprApComputeRackUnitIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 27),
    _CfprApComputeRackUnitIntId_Type()
)
cfprApComputeRackUnitIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitIntId.setDescription("Cisco Firepower compute:RackUnit:intId managed object property")
_CfprApComputeRackUnitLc_Type = CfprApComputeAdminTrigger
_CfprApComputeRackUnitLc_Object = MibTableColumn
cfprApComputeRackUnitLc = _CfprApComputeRackUnitLc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 28),
    _CfprApComputeRackUnitLc_Type()
)
cfprApComputeRackUnitLc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLc.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLc.setDescription("Cisco Firepower compute:RackUnit:lc managed object property")
_CfprApComputeRackUnitLcTs_Type = DateAndTime
_CfprApComputeRackUnitLcTs_Object = MibTableColumn
cfprApComputeRackUnitLcTs = _CfprApComputeRackUnitLcTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 29),
    _CfprApComputeRackUnitLcTs_Type()
)
cfprApComputeRackUnitLcTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLcTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLcTs.setDescription("Cisco Firepower compute:RackUnit:lcTs managed object property")
_CfprApComputeRackUnitLocalId_Type = SnmpAdminString
_CfprApComputeRackUnitLocalId_Object = MibTableColumn
cfprApComputeRackUnitLocalId = _CfprApComputeRackUnitLocalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 30),
    _CfprApComputeRackUnitLocalId_Type()
)
cfprApComputeRackUnitLocalId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLocalId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLocalId.setDescription("Cisco Firepower compute:RackUnit:localId managed object property")
_CfprApComputeRackUnitLowVoltageMemory_Type = CfprApComputePhysicalLowVoltageMemory
_CfprApComputeRackUnitLowVoltageMemory_Object = MibTableColumn
cfprApComputeRackUnitLowVoltageMemory = _CfprApComputeRackUnitLowVoltageMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 31),
    _CfprApComputeRackUnitLowVoltageMemory_Type()
)
cfprApComputeRackUnitLowVoltageMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLowVoltageMemory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitLowVoltageMemory.setDescription("Cisco Firepower compute:RackUnit:lowVoltageMemory managed object property")
_CfprApComputeRackUnitManagingInst_Type = CfprApNetworkSwitchId
_CfprApComputeRackUnitManagingInst_Object = MibTableColumn
cfprApComputeRackUnitManagingInst = _CfprApComputeRackUnitManagingInst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 32),
    _CfprApComputeRackUnitManagingInst_Type()
)
cfprApComputeRackUnitManagingInst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitManagingInst.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitManagingInst.setDescription("Cisco Firepower compute:RackUnit:managingInst managed object property")
_CfprApComputeRackUnitMemorySpeed_Type = Gauge32
_CfprApComputeRackUnitMemorySpeed_Object = MibTableColumn
cfprApComputeRackUnitMemorySpeed = _CfprApComputeRackUnitMemorySpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 33),
    _CfprApComputeRackUnitMemorySpeed_Type()
)
cfprApComputeRackUnitMemorySpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMemorySpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMemorySpeed.setDescription("Cisco Firepower compute:RackUnit:memorySpeed managed object property")
_CfprApComputeRackUnitMfgTime_Type = DateAndTime
_CfprApComputeRackUnitMfgTime_Object = MibTableColumn
cfprApComputeRackUnitMfgTime = _CfprApComputeRackUnitMfgTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 34),
    _CfprApComputeRackUnitMfgTime_Type()
)
cfprApComputeRackUnitMfgTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMfgTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMfgTime.setDescription("Cisco Firepower compute:RackUnit:mfgTime managed object property")
_CfprApComputeRackUnitModel_Type = SnmpAdminString
_CfprApComputeRackUnitModel_Object = MibTableColumn
cfprApComputeRackUnitModel = _CfprApComputeRackUnitModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 35),
    _CfprApComputeRackUnitModel_Type()
)
cfprApComputeRackUnitModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitModel.setDescription("Cisco Firepower compute:RackUnit:model managed object property")
_CfprApComputeRackUnitName_Type = SnmpAdminString
_CfprApComputeRackUnitName_Object = MibTableColumn
cfprApComputeRackUnitName = _CfprApComputeRackUnitName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 36),
    _CfprApComputeRackUnitName_Type()
)
cfprApComputeRackUnitName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitName.setDescription("Cisco Firepower compute:RackUnit:name managed object property")
_CfprApComputeRackUnitNumOfAdaptors_Type = Gauge32
_CfprApComputeRackUnitNumOfAdaptors_Object = MibTableColumn
cfprApComputeRackUnitNumOfAdaptors = _CfprApComputeRackUnitNumOfAdaptors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 37),
    _CfprApComputeRackUnitNumOfAdaptors_Type()
)
cfprApComputeRackUnitNumOfAdaptors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfAdaptors.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfAdaptors.setDescription("Cisco Firepower compute:RackUnit:numOfAdaptors managed object property")
_CfprApComputeRackUnitNumOfCores_Type = Gauge32
_CfprApComputeRackUnitNumOfCores_Object = MibTableColumn
cfprApComputeRackUnitNumOfCores = _CfprApComputeRackUnitNumOfCores_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 38),
    _CfprApComputeRackUnitNumOfCores_Type()
)
cfprApComputeRackUnitNumOfCores.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfCores.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfCores.setDescription("Cisco Firepower compute:RackUnit:numOfCores managed object property")
_CfprApComputeRackUnitNumOfCoresEnabled_Type = Gauge32
_CfprApComputeRackUnitNumOfCoresEnabled_Object = MibTableColumn
cfprApComputeRackUnitNumOfCoresEnabled = _CfprApComputeRackUnitNumOfCoresEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 39),
    _CfprApComputeRackUnitNumOfCoresEnabled_Type()
)
cfprApComputeRackUnitNumOfCoresEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfCoresEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfCoresEnabled.setDescription("Cisco Firepower compute:RackUnit:numOfCoresEnabled managed object property")
_CfprApComputeRackUnitNumOfCpus_Type = Gauge32
_CfprApComputeRackUnitNumOfCpus_Object = MibTableColumn
cfprApComputeRackUnitNumOfCpus = _CfprApComputeRackUnitNumOfCpus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 40),
    _CfprApComputeRackUnitNumOfCpus_Type()
)
cfprApComputeRackUnitNumOfCpus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfCpus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfCpus.setDescription("Cisco Firepower compute:RackUnit:numOfCpus managed object property")
_CfprApComputeRackUnitNumOfEthHostIfs_Type = Gauge32
_CfprApComputeRackUnitNumOfEthHostIfs_Object = MibTableColumn
cfprApComputeRackUnitNumOfEthHostIfs = _CfprApComputeRackUnitNumOfEthHostIfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 41),
    _CfprApComputeRackUnitNumOfEthHostIfs_Type()
)
cfprApComputeRackUnitNumOfEthHostIfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfEthHostIfs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfEthHostIfs.setDescription("Cisco Firepower compute:RackUnit:numOfEthHostIfs managed object property")
_CfprApComputeRackUnitNumOfFcHostIfs_Type = Gauge32
_CfprApComputeRackUnitNumOfFcHostIfs_Object = MibTableColumn
cfprApComputeRackUnitNumOfFcHostIfs = _CfprApComputeRackUnitNumOfFcHostIfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 42),
    _CfprApComputeRackUnitNumOfFcHostIfs_Type()
)
cfprApComputeRackUnitNumOfFcHostIfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfFcHostIfs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfFcHostIfs.setDescription("Cisco Firepower compute:RackUnit:numOfFcHostIfs managed object property")
_CfprApComputeRackUnitNumOfThreads_Type = Gauge32
_CfprApComputeRackUnitNumOfThreads_Object = MibTableColumn
cfprApComputeRackUnitNumOfThreads = _CfprApComputeRackUnitNumOfThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 43),
    _CfprApComputeRackUnitNumOfThreads_Type()
)
cfprApComputeRackUnitNumOfThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfThreads.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitNumOfThreads.setDescription("Cisco Firepower compute:RackUnit:numOfThreads managed object property")
_CfprApComputeRackUnitOperPower_Type = CfprApEquipmentPowerState
_CfprApComputeRackUnitOperPower_Object = MibTableColumn
cfprApComputeRackUnitOperPower = _CfprApComputeRackUnitOperPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 44),
    _CfprApComputeRackUnitOperPower_Type()
)
cfprApComputeRackUnitOperPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperPower.setDescription("Cisco Firepower compute:RackUnit:operPower managed object property")
_CfprApComputeRackUnitOperQualifier_Type = CfprApComputeIssues
_CfprApComputeRackUnitOperQualifier_Object = MibTableColumn
cfprApComputeRackUnitOperQualifier = _CfprApComputeRackUnitOperQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 45),
    _CfprApComputeRackUnitOperQualifier_Type()
)
cfprApComputeRackUnitOperQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperQualifier.setDescription("Cisco Firepower compute:RackUnit:operQualifier managed object property")
_CfprApComputeRackUnitOperState_Type = CfprApLsOperState
_CfprApComputeRackUnitOperState_Object = MibTableColumn
cfprApComputeRackUnitOperState = _CfprApComputeRackUnitOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 46),
    _CfprApComputeRackUnitOperState_Type()
)
cfprApComputeRackUnitOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperState.setDescription("Cisco Firepower compute:RackUnit:operState managed object property")
_CfprApComputeRackUnitOperability_Type = CfprApEquipmentOperability
_CfprApComputeRackUnitOperability_Object = MibTableColumn
cfprApComputeRackUnitOperability = _CfprApComputeRackUnitOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 47),
    _CfprApComputeRackUnitOperability_Type()
)
cfprApComputeRackUnitOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOperability.setDescription("Cisco Firepower compute:RackUnit:operability managed object property")
_CfprApComputeRackUnitOriginalUuid_Type = SnmpAdminString
_CfprApComputeRackUnitOriginalUuid_Object = MibTableColumn
cfprApComputeRackUnitOriginalUuid = _CfprApComputeRackUnitOriginalUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 48),
    _CfprApComputeRackUnitOriginalUuid_Type()
)
cfprApComputeRackUnitOriginalUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOriginalUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitOriginalUuid.setDescription("Cisco Firepower compute:RackUnit:originalUuid managed object property")
_CfprApComputeRackUnitPartNumber_Type = SnmpAdminString
_CfprApComputeRackUnitPartNumber_Object = MibTableColumn
cfprApComputeRackUnitPartNumber = _CfprApComputeRackUnitPartNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 49),
    _CfprApComputeRackUnitPartNumber_Type()
)
cfprApComputeRackUnitPartNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPartNumber.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPartNumber.setDescription("Cisco Firepower compute:RackUnit:partNumber managed object property")
_CfprApComputeRackUnitPolicyLevel_Type = Gauge32
_CfprApComputeRackUnitPolicyLevel_Object = MibTableColumn
cfprApComputeRackUnitPolicyLevel = _CfprApComputeRackUnitPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 50),
    _CfprApComputeRackUnitPolicyLevel_Type()
)
cfprApComputeRackUnitPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPolicyLevel.setDescription("Cisco Firepower compute:RackUnit:policyLevel managed object property")
_CfprApComputeRackUnitPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeRackUnitPolicyOwner_Object = MibTableColumn
cfprApComputeRackUnitPolicyOwner = _CfprApComputeRackUnitPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 51),
    _CfprApComputeRackUnitPolicyOwner_Type()
)
cfprApComputeRackUnitPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPolicyOwner.setDescription("Cisco Firepower compute:RackUnit:policyOwner managed object property")
_CfprApComputeRackUnitPresence_Type = CfprApEquipmentSlotStatus
_CfprApComputeRackUnitPresence_Object = MibTableColumn
cfprApComputeRackUnitPresence = _CfprApComputeRackUnitPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 52),
    _CfprApComputeRackUnitPresence_Type()
)
cfprApComputeRackUnitPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitPresence.setDescription("Cisco Firepower compute:RackUnit:presence managed object property")
_CfprApComputeRackUnitRevision_Type = SnmpAdminString
_CfprApComputeRackUnitRevision_Object = MibTableColumn
cfprApComputeRackUnitRevision = _CfprApComputeRackUnitRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 53),
    _CfprApComputeRackUnitRevision_Type()
)
cfprApComputeRackUnitRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitRevision.setDescription("Cisco Firepower compute:RackUnit:revision managed object property")
_CfprApComputeRackUnitSerial_Type = SnmpAdminString
_CfprApComputeRackUnitSerial_Object = MibTableColumn
cfprApComputeRackUnitSerial = _CfprApComputeRackUnitSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 54),
    _CfprApComputeRackUnitSerial_Type()
)
cfprApComputeRackUnitSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitSerial.setDescription("Cisco Firepower compute:RackUnit:serial managed object property")
_CfprApComputeRackUnitServerId_Type = SnmpAdminString
_CfprApComputeRackUnitServerId_Object = MibTableColumn
cfprApComputeRackUnitServerId = _CfprApComputeRackUnitServerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 55),
    _CfprApComputeRackUnitServerId_Type()
)
cfprApComputeRackUnitServerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitServerId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitServerId.setDescription("Cisco Firepower compute:RackUnit:serverId managed object property")
_CfprApComputeRackUnitTotalMemory_Type = Gauge32
_CfprApComputeRackUnitTotalMemory_Object = MibTableColumn
cfprApComputeRackUnitTotalMemory = _CfprApComputeRackUnitTotalMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 56),
    _CfprApComputeRackUnitTotalMemory_Type()
)
cfprApComputeRackUnitTotalMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitTotalMemory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitTotalMemory.setDescription("Cisco Firepower compute:RackUnit:totalMemory managed object property")
_CfprApComputeRackUnitUsrLbl_Type = SnmpAdminString
_CfprApComputeRackUnitUsrLbl_Object = MibTableColumn
cfprApComputeRackUnitUsrLbl = _CfprApComputeRackUnitUsrLbl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 57),
    _CfprApComputeRackUnitUsrLbl_Type()
)
cfprApComputeRackUnitUsrLbl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitUsrLbl.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitUsrLbl.setDescription("Cisco Firepower compute:RackUnit:usrLbl managed object property")
_CfprApComputeRackUnitUuid_Type = SnmpAdminString
_CfprApComputeRackUnitUuid_Object = MibTableColumn
cfprApComputeRackUnitUuid = _CfprApComputeRackUnitUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 58),
    _CfprApComputeRackUnitUuid_Type()
)
cfprApComputeRackUnitUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitUuid.setDescription("Cisco Firepower compute:RackUnit:uuid managed object property")
_CfprApComputeRackUnitVendor_Type = SnmpAdminString
_CfprApComputeRackUnitVendor_Object = MibTableColumn
cfprApComputeRackUnitVendor = _CfprApComputeRackUnitVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 59),
    _CfprApComputeRackUnitVendor_Type()
)
cfprApComputeRackUnitVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitVendor.setDescription("Cisco Firepower compute:RackUnit:vendor managed object property")
_CfprApComputeRackUnitVersionHolder_Type = TruthValue
_CfprApComputeRackUnitVersionHolder_Object = MibTableColumn
cfprApComputeRackUnitVersionHolder = _CfprApComputeRackUnitVersionHolder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 60),
    _CfprApComputeRackUnitVersionHolder_Type()
)
cfprApComputeRackUnitVersionHolder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitVersionHolder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitVersionHolder.setDescription("Cisco Firepower compute:RackUnit:versionHolder managed object property")
_CfprApComputeRackUnitVid_Type = SnmpAdminString
_CfprApComputeRackUnitVid_Object = MibTableColumn
cfprApComputeRackUnitVid = _CfprApComputeRackUnitVid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 53, 1, 61),
    _CfprApComputeRackUnitVid_Type()
)
cfprApComputeRackUnitVid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitVid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitVid.setDescription("Cisco Firepower compute:RackUnit:vid managed object property")
_CfprApComputeRackUnitFsmTable_Object = MibTable
cfprApComputeRackUnitFsmTable = _CfprApComputeRackUnitFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54)
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmTable.setDescription("Cisco Firepower compute:RackUnitFsm managed object table")
_CfprApComputeRackUnitFsmEntry_Object = MibTableRow
cfprApComputeRackUnitFsmEntry = _CfprApComputeRackUnitFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1)
)
cfprApComputeRackUnitFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeRackUnitFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmEntry.setDescription("Entry for the cfprApComputeRackUnitFsmTable table.")
_CfprApComputeRackUnitFsmInstanceId_Type = CfprApManagedObjectId
_CfprApComputeRackUnitFsmInstanceId_Object = MibTableColumn
cfprApComputeRackUnitFsmInstanceId = _CfprApComputeRackUnitFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 1),
    _CfprApComputeRackUnitFsmInstanceId_Type()
)
cfprApComputeRackUnitFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeRackUnitFsmDn_Type = CfprApManagedObjectDn
_CfprApComputeRackUnitFsmDn_Object = MibTableColumn
cfprApComputeRackUnitFsmDn = _CfprApComputeRackUnitFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 2),
    _CfprApComputeRackUnitFsmDn_Type()
)
cfprApComputeRackUnitFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmDn.setDescription("Cisco Firepower compute:RackUnitFsm:dn managed object property")
_CfprApComputeRackUnitFsmRn_Type = SnmpAdminString
_CfprApComputeRackUnitFsmRn_Object = MibTableColumn
cfprApComputeRackUnitFsmRn = _CfprApComputeRackUnitFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 3),
    _CfprApComputeRackUnitFsmRn_Type()
)
cfprApComputeRackUnitFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRn.setDescription("Cisco Firepower compute:RackUnitFsm:rn managed object property")
_CfprApComputeRackUnitFsmCompletionTime_Type = DateAndTime
_CfprApComputeRackUnitFsmCompletionTime_Object = MibTableColumn
cfprApComputeRackUnitFsmCompletionTime = _CfprApComputeRackUnitFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 4),
    _CfprApComputeRackUnitFsmCompletionTime_Type()
)
cfprApComputeRackUnitFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmCompletionTime.setDescription("Cisco Firepower compute:RackUnitFsm:completionTime managed object property")
_CfprApComputeRackUnitFsmCurrentFsm_Type = CfprApComputeRackUnitFsmCurrentFsm
_CfprApComputeRackUnitFsmCurrentFsm_Object = MibTableColumn
cfprApComputeRackUnitFsmCurrentFsm = _CfprApComputeRackUnitFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 5),
    _CfprApComputeRackUnitFsmCurrentFsm_Type()
)
cfprApComputeRackUnitFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmCurrentFsm.setDescription("Cisco Firepower compute:RackUnitFsm:currentFsm managed object property")
_CfprApComputeRackUnitFsmDescrData_Type = SnmpAdminString
_CfprApComputeRackUnitFsmDescrData_Object = MibTableColumn
cfprApComputeRackUnitFsmDescrData = _CfprApComputeRackUnitFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 6),
    _CfprApComputeRackUnitFsmDescrData_Type()
)
cfprApComputeRackUnitFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmDescrData.setDescription("Cisco Firepower compute:RackUnitFsm:descr managed object property")
_CfprApComputeRackUnitFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputeRackUnitFsmFsmStatus_Object = MibTableColumn
cfprApComputeRackUnitFsmFsmStatus = _CfprApComputeRackUnitFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 7),
    _CfprApComputeRackUnitFsmFsmStatus_Type()
)
cfprApComputeRackUnitFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmFsmStatus.setDescription("Cisco Firepower compute:RackUnitFsm:fsmStatus managed object property")
_CfprApComputeRackUnitFsmProgress_Type = Gauge32
_CfprApComputeRackUnitFsmProgress_Object = MibTableColumn
cfprApComputeRackUnitFsmProgress = _CfprApComputeRackUnitFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 8),
    _CfprApComputeRackUnitFsmProgress_Type()
)
cfprApComputeRackUnitFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmProgress.setDescription("Cisco Firepower compute:RackUnitFsm:progress managed object property")
_CfprApComputeRackUnitFsmRmtErrCode_Type = Gauge32
_CfprApComputeRackUnitFsmRmtErrCode_Object = MibTableColumn
cfprApComputeRackUnitFsmRmtErrCode = _CfprApComputeRackUnitFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 9),
    _CfprApComputeRackUnitFsmRmtErrCode_Type()
)
cfprApComputeRackUnitFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtErrCode.setDescription("Cisco Firepower compute:RackUnitFsm:rmtErrCode managed object property")
_CfprApComputeRackUnitFsmRmtErrDescr_Type = SnmpAdminString
_CfprApComputeRackUnitFsmRmtErrDescr_Object = MibTableColumn
cfprApComputeRackUnitFsmRmtErrDescr = _CfprApComputeRackUnitFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 10),
    _CfprApComputeRackUnitFsmRmtErrDescr_Type()
)
cfprApComputeRackUnitFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtErrDescr.setDescription("Cisco Firepower compute:RackUnitFsm:rmtErrDescr managed object property")
_CfprApComputeRackUnitFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApComputeRackUnitFsmRmtRslt_Object = MibTableColumn
cfprApComputeRackUnitFsmRmtRslt = _CfprApComputeRackUnitFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 54, 1, 11),
    _CfprApComputeRackUnitFsmRmtRslt_Type()
)
cfprApComputeRackUnitFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmRmtRslt.setDescription("Cisco Firepower compute:RackUnitFsm:rmtRslt managed object property")
_CfprApComputeRackUnitFsmStageTable_Object = MibTable
cfprApComputeRackUnitFsmStageTable = _CfprApComputeRackUnitFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55)
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageTable.setDescription("Cisco Firepower compute:RackUnitFsmStage managed object table")
_CfprApComputeRackUnitFsmStageEntry_Object = MibTableRow
cfprApComputeRackUnitFsmStageEntry = _CfprApComputeRackUnitFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1)
)
cfprApComputeRackUnitFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeRackUnitFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageEntry.setDescription("Entry for the cfprApComputeRackUnitFsmStageTable table.")
_CfprApComputeRackUnitFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApComputeRackUnitFsmStageInstanceId_Object = MibTableColumn
cfprApComputeRackUnitFsmStageInstanceId = _CfprApComputeRackUnitFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 1),
    _CfprApComputeRackUnitFsmStageInstanceId_Type()
)
cfprApComputeRackUnitFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeRackUnitFsmStageDn_Type = CfprApManagedObjectDn
_CfprApComputeRackUnitFsmStageDn_Object = MibTableColumn
cfprApComputeRackUnitFsmStageDn = _CfprApComputeRackUnitFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 2),
    _CfprApComputeRackUnitFsmStageDn_Type()
)
cfprApComputeRackUnitFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageDn.setDescription("Cisco Firepower compute:RackUnitFsmStage:dn managed object property")
_CfprApComputeRackUnitFsmStageRn_Type = SnmpAdminString
_CfprApComputeRackUnitFsmStageRn_Object = MibTableColumn
cfprApComputeRackUnitFsmStageRn = _CfprApComputeRackUnitFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 3),
    _CfprApComputeRackUnitFsmStageRn_Type()
)
cfprApComputeRackUnitFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageRn.setDescription("Cisco Firepower compute:RackUnitFsmStage:rn managed object property")
_CfprApComputeRackUnitFsmStageDescrData_Type = SnmpAdminString
_CfprApComputeRackUnitFsmStageDescrData_Object = MibTableColumn
cfprApComputeRackUnitFsmStageDescrData = _CfprApComputeRackUnitFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 4),
    _CfprApComputeRackUnitFsmStageDescrData_Type()
)
cfprApComputeRackUnitFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageDescrData.setDescription("Cisco Firepower compute:RackUnitFsmStage:descr managed object property")
_CfprApComputeRackUnitFsmStageLastUpdateTime_Type = DateAndTime
_CfprApComputeRackUnitFsmStageLastUpdateTime_Object = MibTableColumn
cfprApComputeRackUnitFsmStageLastUpdateTime = _CfprApComputeRackUnitFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 5),
    _CfprApComputeRackUnitFsmStageLastUpdateTime_Type()
)
cfprApComputeRackUnitFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageLastUpdateTime.setDescription("Cisco Firepower compute:RackUnitFsmStage:lastUpdateTime managed object property")
_CfprApComputeRackUnitFsmStageName_Type = CfprApComputeRackUnitFsmStageName
_CfprApComputeRackUnitFsmStageName_Object = MibTableColumn
cfprApComputeRackUnitFsmStageName = _CfprApComputeRackUnitFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 6),
    _CfprApComputeRackUnitFsmStageName_Type()
)
cfprApComputeRackUnitFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageName.setDescription("Cisco Firepower compute:RackUnitFsmStage:name managed object property")
_CfprApComputeRackUnitFsmStageOrder_Type = Gauge32
_CfprApComputeRackUnitFsmStageOrder_Object = MibTableColumn
cfprApComputeRackUnitFsmStageOrder = _CfprApComputeRackUnitFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 7),
    _CfprApComputeRackUnitFsmStageOrder_Type()
)
cfprApComputeRackUnitFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageOrder.setDescription("Cisco Firepower compute:RackUnitFsmStage:order managed object property")
_CfprApComputeRackUnitFsmStageRetry_Type = Gauge32
_CfprApComputeRackUnitFsmStageRetry_Object = MibTableColumn
cfprApComputeRackUnitFsmStageRetry = _CfprApComputeRackUnitFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 8),
    _CfprApComputeRackUnitFsmStageRetry_Type()
)
cfprApComputeRackUnitFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageRetry.setDescription("Cisco Firepower compute:RackUnitFsmStage:retry managed object property")
_CfprApComputeRackUnitFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputeRackUnitFsmStageStageStatus_Object = MibTableColumn
cfprApComputeRackUnitFsmStageStageStatus = _CfprApComputeRackUnitFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 55, 1, 9),
    _CfprApComputeRackUnitFsmStageStageStatus_Type()
)
cfprApComputeRackUnitFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitFsmStageStageStatus.setDescription("Cisco Firepower compute:RackUnitFsmStage:stageStatus managed object property")
_CfprApComputeRackUnitMbTempStatsTable_Object = MibTable
cfprApComputeRackUnitMbTempStatsTable = _CfprApComputeRackUnitMbTempStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56)
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsTable.setDescription("Cisco Firepower compute:RackUnitMbTempStats managed object table")
_CfprApComputeRackUnitMbTempStatsEntry_Object = MibTableRow
cfprApComputeRackUnitMbTempStatsEntry = _CfprApComputeRackUnitMbTempStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1)
)
cfprApComputeRackUnitMbTempStatsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeRackUnitMbTempStatsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsEntry.setDescription("Entry for the cfprApComputeRackUnitMbTempStatsTable table.")
_CfprApComputeRackUnitMbTempStatsInstanceId_Type = CfprApManagedObjectId
_CfprApComputeRackUnitMbTempStatsInstanceId_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsInstanceId = _CfprApComputeRackUnitMbTempStatsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 1),
    _CfprApComputeRackUnitMbTempStatsInstanceId_Type()
)
cfprApComputeRackUnitMbTempStatsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeRackUnitMbTempStatsDn_Type = CfprApManagedObjectDn
_CfprApComputeRackUnitMbTempStatsDn_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsDn = _CfprApComputeRackUnitMbTempStatsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 2),
    _CfprApComputeRackUnitMbTempStatsDn_Type()
)
cfprApComputeRackUnitMbTempStatsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsDn.setDescription("Cisco Firepower compute:RackUnitMbTempStats:dn managed object property")
_CfprApComputeRackUnitMbTempStatsRn_Type = SnmpAdminString
_CfprApComputeRackUnitMbTempStatsRn_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsRn = _CfprApComputeRackUnitMbTempStatsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 3),
    _CfprApComputeRackUnitMbTempStatsRn_Type()
)
cfprApComputeRackUnitMbTempStatsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRn.setDescription("Cisco Firepower compute:RackUnitMbTempStats:rn managed object property")
_CfprApComputeRackUnitMbTempStatsAmbientTemp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsAmbientTemp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsAmbientTemp = _CfprApComputeRackUnitMbTempStatsAmbientTemp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 4),
    _CfprApComputeRackUnitMbTempStatsAmbientTemp_Type()
)
cfprApComputeRackUnitMbTempStatsAmbientTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTemp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTemp.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ambientTemp managed object property")
_CfprApComputeRackUnitMbTempStatsAmbientTempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsAmbientTempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsAmbientTempAvg = _CfprApComputeRackUnitMbTempStatsAmbientTempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 5),
    _CfprApComputeRackUnitMbTempStatsAmbientTempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsAmbientTempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ambientTempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsAmbientTempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsAmbientTempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsAmbientTempMax = _CfprApComputeRackUnitMbTempStatsAmbientTempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 6),
    _CfprApComputeRackUnitMbTempStatsAmbientTempMax_Type()
)
cfprApComputeRackUnitMbTempStatsAmbientTempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ambientTempMax managed object property")
_CfprApComputeRackUnitMbTempStatsAmbientTempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsAmbientTempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsAmbientTempMin = _CfprApComputeRackUnitMbTempStatsAmbientTempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 7),
    _CfprApComputeRackUnitMbTempStatsAmbientTempMin_Type()
)
cfprApComputeRackUnitMbTempStatsAmbientTempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsAmbientTempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ambientTempMin managed object property")
_CfprApComputeRackUnitMbTempStatsFrontTemp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsFrontTemp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsFrontTemp = _CfprApComputeRackUnitMbTempStatsFrontTemp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 8),
    _CfprApComputeRackUnitMbTempStatsFrontTemp_Type()
)
cfprApComputeRackUnitMbTempStatsFrontTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTemp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTemp.setDescription("Cisco Firepower compute:RackUnitMbTempStats:frontTemp managed object property")
_CfprApComputeRackUnitMbTempStatsFrontTempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsFrontTempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsFrontTempAvg = _CfprApComputeRackUnitMbTempStatsFrontTempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 9),
    _CfprApComputeRackUnitMbTempStatsFrontTempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsFrontTempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStats:frontTempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsFrontTempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsFrontTempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsFrontTempMax = _CfprApComputeRackUnitMbTempStatsFrontTempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 10),
    _CfprApComputeRackUnitMbTempStatsFrontTempMax_Type()
)
cfprApComputeRackUnitMbTempStatsFrontTempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStats:frontTempMax managed object property")
_CfprApComputeRackUnitMbTempStatsFrontTempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsFrontTempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsFrontTempMin = _CfprApComputeRackUnitMbTempStatsFrontTempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 11),
    _CfprApComputeRackUnitMbTempStatsFrontTempMin_Type()
)
cfprApComputeRackUnitMbTempStatsFrontTempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsFrontTempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStats:frontTempMin managed object property")
_CfprApComputeRackUnitMbTempStatsIntervals_Type = Gauge32
_CfprApComputeRackUnitMbTempStatsIntervals_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIntervals = _CfprApComputeRackUnitMbTempStatsIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 12),
    _CfprApComputeRackUnitMbTempStatsIntervals_Type()
)
cfprApComputeRackUnitMbTempStatsIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIntervals.setDescription("Cisco Firepower compute:RackUnitMbTempStats:intervals managed object property")
_CfprApComputeRackUnitMbTempStatsIoh1Temp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh1Temp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh1Temp = _CfprApComputeRackUnitMbTempStatsIoh1Temp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 13),
    _CfprApComputeRackUnitMbTempStatsIoh1Temp_Type()
)
cfprApComputeRackUnitMbTempStatsIoh1Temp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1Temp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1Temp.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh1Temp managed object property")
_CfprApComputeRackUnitMbTempStatsIoh1TempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh1TempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh1TempAvg = _CfprApComputeRackUnitMbTempStatsIoh1TempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 14),
    _CfprApComputeRackUnitMbTempStatsIoh1TempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsIoh1TempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1TempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1TempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh1TempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsIoh1TempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh1TempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh1TempMax = _CfprApComputeRackUnitMbTempStatsIoh1TempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 15),
    _CfprApComputeRackUnitMbTempStatsIoh1TempMax_Type()
)
cfprApComputeRackUnitMbTempStatsIoh1TempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1TempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1TempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh1TempMax managed object property")
_CfprApComputeRackUnitMbTempStatsIoh1TempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh1TempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh1TempMin = _CfprApComputeRackUnitMbTempStatsIoh1TempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 16),
    _CfprApComputeRackUnitMbTempStatsIoh1TempMin_Type()
)
cfprApComputeRackUnitMbTempStatsIoh1TempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1TempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh1TempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh1TempMin managed object property")
_CfprApComputeRackUnitMbTempStatsIoh2Temp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh2Temp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh2Temp = _CfprApComputeRackUnitMbTempStatsIoh2Temp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 17),
    _CfprApComputeRackUnitMbTempStatsIoh2Temp_Type()
)
cfprApComputeRackUnitMbTempStatsIoh2Temp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2Temp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2Temp.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh2Temp managed object property")
_CfprApComputeRackUnitMbTempStatsIoh2TempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh2TempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh2TempAvg = _CfprApComputeRackUnitMbTempStatsIoh2TempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 18),
    _CfprApComputeRackUnitMbTempStatsIoh2TempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsIoh2TempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2TempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2TempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh2TempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsIoh2TempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh2TempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh2TempMax = _CfprApComputeRackUnitMbTempStatsIoh2TempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 19),
    _CfprApComputeRackUnitMbTempStatsIoh2TempMax_Type()
)
cfprApComputeRackUnitMbTempStatsIoh2TempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2TempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2TempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh2TempMax managed object property")
_CfprApComputeRackUnitMbTempStatsIoh2TempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsIoh2TempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsIoh2TempMin = _CfprApComputeRackUnitMbTempStatsIoh2TempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 20),
    _CfprApComputeRackUnitMbTempStatsIoh2TempMin_Type()
)
cfprApComputeRackUnitMbTempStatsIoh2TempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2TempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsIoh2TempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStats:ioh2TempMin managed object property")
_CfprApComputeRackUnitMbTempStatsRearTemp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsRearTemp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsRearTemp = _CfprApComputeRackUnitMbTempStatsRearTemp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 21),
    _CfprApComputeRackUnitMbTempStatsRearTemp_Type()
)
cfprApComputeRackUnitMbTempStatsRearTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTemp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTemp.setDescription("Cisco Firepower compute:RackUnitMbTempStats:rearTemp managed object property")
_CfprApComputeRackUnitMbTempStatsRearTempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsRearTempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsRearTempAvg = _CfprApComputeRackUnitMbTempStatsRearTempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 22),
    _CfprApComputeRackUnitMbTempStatsRearTempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsRearTempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStats:rearTempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsRearTempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsRearTempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsRearTempMax = _CfprApComputeRackUnitMbTempStatsRearTempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 23),
    _CfprApComputeRackUnitMbTempStatsRearTempMax_Type()
)
cfprApComputeRackUnitMbTempStatsRearTempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStats:rearTempMax managed object property")
_CfprApComputeRackUnitMbTempStatsRearTempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsRearTempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsRearTempMin = _CfprApComputeRackUnitMbTempStatsRearTempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 24),
    _CfprApComputeRackUnitMbTempStatsRearTempMin_Type()
)
cfprApComputeRackUnitMbTempStatsRearTempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsRearTempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStats:rearTempMin managed object property")
_CfprApComputeRackUnitMbTempStatsSuspect_Type = TruthValue
_CfprApComputeRackUnitMbTempStatsSuspect_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsSuspect = _CfprApComputeRackUnitMbTempStatsSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 25),
    _CfprApComputeRackUnitMbTempStatsSuspect_Type()
)
cfprApComputeRackUnitMbTempStatsSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsSuspect.setDescription("Cisco Firepower compute:RackUnitMbTempStats:suspect managed object property")
_CfprApComputeRackUnitMbTempStatsThresholded_Type = CfprApComputeRackUnitMbTempStatsThresholded
_CfprApComputeRackUnitMbTempStatsThresholded_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsThresholded = _CfprApComputeRackUnitMbTempStatsThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 26),
    _CfprApComputeRackUnitMbTempStatsThresholded_Type()
)
cfprApComputeRackUnitMbTempStatsThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsThresholded.setDescription("Cisco Firepower compute:RackUnitMbTempStats:thresholded managed object property")
_CfprApComputeRackUnitMbTempStatsTimeCollected_Type = DateAndTime
_CfprApComputeRackUnitMbTempStatsTimeCollected_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsTimeCollected = _CfprApComputeRackUnitMbTempStatsTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 27),
    _CfprApComputeRackUnitMbTempStatsTimeCollected_Type()
)
cfprApComputeRackUnitMbTempStatsTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsTimeCollected.setDescription("Cisco Firepower compute:RackUnitMbTempStats:timeCollected managed object property")
_CfprApComputeRackUnitMbTempStatsUpdate_Type = Gauge32
_CfprApComputeRackUnitMbTempStatsUpdate_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsUpdate = _CfprApComputeRackUnitMbTempStatsUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 56, 1, 28),
    _CfprApComputeRackUnitMbTempStatsUpdate_Type()
)
cfprApComputeRackUnitMbTempStatsUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsUpdate.setDescription("Cisco Firepower compute:RackUnitMbTempStats:update managed object property")
_CfprApComputeRackUnitMbTempStatsHistTable_Object = MibTable
cfprApComputeRackUnitMbTempStatsHistTable = _CfprApComputeRackUnitMbTempStatsHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57)
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistTable.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist managed object table")
_CfprApComputeRackUnitMbTempStatsHistEntry_Object = MibTableRow
cfprApComputeRackUnitMbTempStatsHistEntry = _CfprApComputeRackUnitMbTempStatsHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1)
)
cfprApComputeRackUnitMbTempStatsHistEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeRackUnitMbTempStatsHistInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistEntry.setDescription("Entry for the cfprApComputeRackUnitMbTempStatsHistTable table.")
_CfprApComputeRackUnitMbTempStatsHistInstanceId_Type = CfprApManagedObjectId
_CfprApComputeRackUnitMbTempStatsHistInstanceId_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistInstanceId = _CfprApComputeRackUnitMbTempStatsHistInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 1),
    _CfprApComputeRackUnitMbTempStatsHistInstanceId_Type()
)
cfprApComputeRackUnitMbTempStatsHistInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeRackUnitMbTempStatsHistDn_Type = CfprApManagedObjectDn
_CfprApComputeRackUnitMbTempStatsHistDn_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistDn = _CfprApComputeRackUnitMbTempStatsHistDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 2),
    _CfprApComputeRackUnitMbTempStatsHistDn_Type()
)
cfprApComputeRackUnitMbTempStatsHistDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistDn.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:dn managed object property")
_CfprApComputeRackUnitMbTempStatsHistRn_Type = SnmpAdminString
_CfprApComputeRackUnitMbTempStatsHistRn_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistRn = _CfprApComputeRackUnitMbTempStatsHistRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 3),
    _CfprApComputeRackUnitMbTempStatsHistRn_Type()
)
cfprApComputeRackUnitMbTempStatsHistRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRn.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:rn managed object property")
_CfprApComputeRackUnitMbTempStatsHistAmbientTemp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistAmbientTemp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistAmbientTemp = _CfprApComputeRackUnitMbTempStatsHistAmbientTemp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 4),
    _CfprApComputeRackUnitMbTempStatsHistAmbientTemp_Type()
)
cfprApComputeRackUnitMbTempStatsHistAmbientTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTemp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTemp.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ambientTemp managed object property")
_CfprApComputeRackUnitMbTempStatsHistAmbientTempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistAmbientTempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistAmbientTempAvg = _CfprApComputeRackUnitMbTempStatsHistAmbientTempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 5),
    _CfprApComputeRackUnitMbTempStatsHistAmbientTempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsHistAmbientTempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ambientTempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsHistAmbientTempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistAmbientTempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistAmbientTempMax = _CfprApComputeRackUnitMbTempStatsHistAmbientTempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 6),
    _CfprApComputeRackUnitMbTempStatsHistAmbientTempMax_Type()
)
cfprApComputeRackUnitMbTempStatsHistAmbientTempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ambientTempMax managed object property")
_CfprApComputeRackUnitMbTempStatsHistAmbientTempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistAmbientTempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistAmbientTempMin = _CfprApComputeRackUnitMbTempStatsHistAmbientTempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 7),
    _CfprApComputeRackUnitMbTempStatsHistAmbientTempMin_Type()
)
cfprApComputeRackUnitMbTempStatsHistAmbientTempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistAmbientTempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ambientTempMin managed object property")
_CfprApComputeRackUnitMbTempStatsHistFrontTemp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistFrontTemp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistFrontTemp = _CfprApComputeRackUnitMbTempStatsHistFrontTemp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 8),
    _CfprApComputeRackUnitMbTempStatsHistFrontTemp_Type()
)
cfprApComputeRackUnitMbTempStatsHistFrontTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTemp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTemp.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:frontTemp managed object property")
_CfprApComputeRackUnitMbTempStatsHistFrontTempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistFrontTempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistFrontTempAvg = _CfprApComputeRackUnitMbTempStatsHistFrontTempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 9),
    _CfprApComputeRackUnitMbTempStatsHistFrontTempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsHistFrontTempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:frontTempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsHistFrontTempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistFrontTempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistFrontTempMax = _CfprApComputeRackUnitMbTempStatsHistFrontTempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 10),
    _CfprApComputeRackUnitMbTempStatsHistFrontTempMax_Type()
)
cfprApComputeRackUnitMbTempStatsHistFrontTempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:frontTempMax managed object property")
_CfprApComputeRackUnitMbTempStatsHistFrontTempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistFrontTempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistFrontTempMin = _CfprApComputeRackUnitMbTempStatsHistFrontTempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 11),
    _CfprApComputeRackUnitMbTempStatsHistFrontTempMin_Type()
)
cfprApComputeRackUnitMbTempStatsHistFrontTempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistFrontTempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:frontTempMin managed object property")
_CfprApComputeRackUnitMbTempStatsHistId_Type = Unsigned64
_CfprApComputeRackUnitMbTempStatsHistId_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistId = _CfprApComputeRackUnitMbTempStatsHistId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 12),
    _CfprApComputeRackUnitMbTempStatsHistId_Type()
)
cfprApComputeRackUnitMbTempStatsHistId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistId.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:id managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh1Temp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh1Temp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh1Temp = _CfprApComputeRackUnitMbTempStatsHistIoh1Temp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 13),
    _CfprApComputeRackUnitMbTempStatsHistIoh1Temp_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh1Temp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1Temp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1Temp.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh1Temp managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh1TempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh1TempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh1TempAvg = _CfprApComputeRackUnitMbTempStatsHistIoh1TempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 14),
    _CfprApComputeRackUnitMbTempStatsHistIoh1TempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh1TempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1TempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1TempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh1TempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh1TempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh1TempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh1TempMax = _CfprApComputeRackUnitMbTempStatsHistIoh1TempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 15),
    _CfprApComputeRackUnitMbTempStatsHistIoh1TempMax_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh1TempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1TempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1TempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh1TempMax managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh1TempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh1TempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh1TempMin = _CfprApComputeRackUnitMbTempStatsHistIoh1TempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 16),
    _CfprApComputeRackUnitMbTempStatsHistIoh1TempMin_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh1TempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1TempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh1TempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh1TempMin managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh2Temp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh2Temp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh2Temp = _CfprApComputeRackUnitMbTempStatsHistIoh2Temp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 17),
    _CfprApComputeRackUnitMbTempStatsHistIoh2Temp_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh2Temp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2Temp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2Temp.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh2Temp managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh2TempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh2TempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh2TempAvg = _CfprApComputeRackUnitMbTempStatsHistIoh2TempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 18),
    _CfprApComputeRackUnitMbTempStatsHistIoh2TempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh2TempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2TempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2TempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh2TempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh2TempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh2TempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh2TempMax = _CfprApComputeRackUnitMbTempStatsHistIoh2TempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 19),
    _CfprApComputeRackUnitMbTempStatsHistIoh2TempMax_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh2TempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2TempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2TempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh2TempMax managed object property")
_CfprApComputeRackUnitMbTempStatsHistIoh2TempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistIoh2TempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistIoh2TempMin = _CfprApComputeRackUnitMbTempStatsHistIoh2TempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 20),
    _CfprApComputeRackUnitMbTempStatsHistIoh2TempMin_Type()
)
cfprApComputeRackUnitMbTempStatsHistIoh2TempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2TempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistIoh2TempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:ioh2TempMin managed object property")
_CfprApComputeRackUnitMbTempStatsHistMostRecent_Type = TruthValue
_CfprApComputeRackUnitMbTempStatsHistMostRecent_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistMostRecent = _CfprApComputeRackUnitMbTempStatsHistMostRecent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 21),
    _CfprApComputeRackUnitMbTempStatsHistMostRecent_Type()
)
cfprApComputeRackUnitMbTempStatsHistMostRecent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistMostRecent.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistMostRecent.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:mostRecent managed object property")
_CfprApComputeRackUnitMbTempStatsHistRearTemp_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistRearTemp_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistRearTemp = _CfprApComputeRackUnitMbTempStatsHistRearTemp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 22),
    _CfprApComputeRackUnitMbTempStatsHistRearTemp_Type()
)
cfprApComputeRackUnitMbTempStatsHistRearTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTemp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTemp.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:rearTemp managed object property")
_CfprApComputeRackUnitMbTempStatsHistRearTempAvg_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistRearTempAvg_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistRearTempAvg = _CfprApComputeRackUnitMbTempStatsHistRearTempAvg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 23),
    _CfprApComputeRackUnitMbTempStatsHistRearTempAvg_Type()
)
cfprApComputeRackUnitMbTempStatsHistRearTempAvg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTempAvg.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTempAvg.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:rearTempAvg managed object property")
_CfprApComputeRackUnitMbTempStatsHistRearTempMax_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistRearTempMax_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistRearTempMax = _CfprApComputeRackUnitMbTempStatsHistRearTempMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 24),
    _CfprApComputeRackUnitMbTempStatsHistRearTempMax_Type()
)
cfprApComputeRackUnitMbTempStatsHistRearTempMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTempMax.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTempMax.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:rearTempMax managed object property")
_CfprApComputeRackUnitMbTempStatsHistRearTempMin_Type = Integer32
_CfprApComputeRackUnitMbTempStatsHistRearTempMin_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistRearTempMin = _CfprApComputeRackUnitMbTempStatsHistRearTempMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 25),
    _CfprApComputeRackUnitMbTempStatsHistRearTempMin_Type()
)
cfprApComputeRackUnitMbTempStatsHistRearTempMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTempMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistRearTempMin.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:rearTempMin managed object property")
_CfprApComputeRackUnitMbTempStatsHistSuspect_Type = TruthValue
_CfprApComputeRackUnitMbTempStatsHistSuspect_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistSuspect = _CfprApComputeRackUnitMbTempStatsHistSuspect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 26),
    _CfprApComputeRackUnitMbTempStatsHistSuspect_Type()
)
cfprApComputeRackUnitMbTempStatsHistSuspect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistSuspect.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistSuspect.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:suspect managed object property")
_CfprApComputeRackUnitMbTempStatsHistThresholded_Type = CfprApComputeRackUnitMbTempStatsHistThresholded
_CfprApComputeRackUnitMbTempStatsHistThresholded_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistThresholded = _CfprApComputeRackUnitMbTempStatsHistThresholded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 27),
    _CfprApComputeRackUnitMbTempStatsHistThresholded_Type()
)
cfprApComputeRackUnitMbTempStatsHistThresholded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistThresholded.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistThresholded.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:thresholded managed object property")
_CfprApComputeRackUnitMbTempStatsHistTimeCollected_Type = DateAndTime
_CfprApComputeRackUnitMbTempStatsHistTimeCollected_Object = MibTableColumn
cfprApComputeRackUnitMbTempStatsHistTimeCollected = _CfprApComputeRackUnitMbTempStatsHistTimeCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 57, 1, 28),
    _CfprApComputeRackUnitMbTempStatsHistTimeCollected_Type()
)
cfprApComputeRackUnitMbTempStatsHistTimeCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistTimeCollected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRackUnitMbTempStatsHistTimeCollected.setDescription("Cisco Firepower compute:RackUnitMbTempStatsHist:timeCollected managed object property")
_CfprApComputeRtcBatteryTable_Object = MibTable
cfprApComputeRtcBatteryTable = _CfprApComputeRtcBatteryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58)
)
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryTable.setDescription("Cisco Firepower compute:RtcBattery managed object table")
_CfprApComputeRtcBatteryEntry_Object = MibTableRow
cfprApComputeRtcBatteryEntry = _CfprApComputeRtcBatteryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1)
)
cfprApComputeRtcBatteryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeRtcBatteryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryEntry.setDescription("Entry for the cfprApComputeRtcBatteryTable table.")
_CfprApComputeRtcBatteryInstanceId_Type = CfprApManagedObjectId
_CfprApComputeRtcBatteryInstanceId_Object = MibTableColumn
cfprApComputeRtcBatteryInstanceId = _CfprApComputeRtcBatteryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 1),
    _CfprApComputeRtcBatteryInstanceId_Type()
)
cfprApComputeRtcBatteryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeRtcBatteryDn_Type = CfprApManagedObjectDn
_CfprApComputeRtcBatteryDn_Object = MibTableColumn
cfprApComputeRtcBatteryDn = _CfprApComputeRtcBatteryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 2),
    _CfprApComputeRtcBatteryDn_Type()
)
cfprApComputeRtcBatteryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryDn.setDescription("Cisco Firepower compute:RtcBattery:dn managed object property")
_CfprApComputeRtcBatteryRn_Type = SnmpAdminString
_CfprApComputeRtcBatteryRn_Object = MibTableColumn
cfprApComputeRtcBatteryRn = _CfprApComputeRtcBatteryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 3),
    _CfprApComputeRtcBatteryRn_Type()
)
cfprApComputeRtcBatteryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryRn.setDescription("Cisco Firepower compute:RtcBattery:rn managed object property")
_CfprApComputeRtcBatteryId_Type = Gauge32
_CfprApComputeRtcBatteryId_Object = MibTableColumn
cfprApComputeRtcBatteryId = _CfprApComputeRtcBatteryId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 4),
    _CfprApComputeRtcBatteryId_Type()
)
cfprApComputeRtcBatteryId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryId.setDescription("Cisco Firepower compute:RtcBattery:id managed object property")
_CfprApComputeRtcBatteryLocationDn_Type = SnmpAdminString
_CfprApComputeRtcBatteryLocationDn_Object = MibTableColumn
cfprApComputeRtcBatteryLocationDn = _CfprApComputeRtcBatteryLocationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 5),
    _CfprApComputeRtcBatteryLocationDn_Type()
)
cfprApComputeRtcBatteryLocationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryLocationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryLocationDn.setDescription("Cisco Firepower compute:RtcBattery:locationDn managed object property")
_CfprApComputeRtcBatteryModel_Type = SnmpAdminString
_CfprApComputeRtcBatteryModel_Object = MibTableColumn
cfprApComputeRtcBatteryModel = _CfprApComputeRtcBatteryModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 6),
    _CfprApComputeRtcBatteryModel_Type()
)
cfprApComputeRtcBatteryModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryModel.setDescription("Cisco Firepower compute:RtcBattery:model managed object property")
_CfprApComputeRtcBatteryOperQualifierReason_Type = SnmpAdminString
_CfprApComputeRtcBatteryOperQualifierReason_Object = MibTableColumn
cfprApComputeRtcBatteryOperQualifierReason = _CfprApComputeRtcBatteryOperQualifierReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 7),
    _CfprApComputeRtcBatteryOperQualifierReason_Type()
)
cfprApComputeRtcBatteryOperQualifierReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryOperQualifierReason.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryOperQualifierReason.setDescription("Cisco Firepower compute:RtcBattery:operQualifierReason managed object property")
_CfprApComputeRtcBatteryOperState_Type = CfprApEquipmentOperability
_CfprApComputeRtcBatteryOperState_Object = MibTableColumn
cfprApComputeRtcBatteryOperState = _CfprApComputeRtcBatteryOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 8),
    _CfprApComputeRtcBatteryOperState_Type()
)
cfprApComputeRtcBatteryOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryOperState.setDescription("Cisco Firepower compute:RtcBattery:operState managed object property")
_CfprApComputeRtcBatteryOperability_Type = CfprApEquipmentOperability
_CfprApComputeRtcBatteryOperability_Object = MibTableColumn
cfprApComputeRtcBatteryOperability = _CfprApComputeRtcBatteryOperability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 9),
    _CfprApComputeRtcBatteryOperability_Type()
)
cfprApComputeRtcBatteryOperability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryOperability.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryOperability.setDescription("Cisco Firepower compute:RtcBattery:operability managed object property")
_CfprApComputeRtcBatteryPerf_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeRtcBatteryPerf_Object = MibTableColumn
cfprApComputeRtcBatteryPerf = _CfprApComputeRtcBatteryPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 10),
    _CfprApComputeRtcBatteryPerf_Type()
)
cfprApComputeRtcBatteryPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryPerf.setDescription("Cisco Firepower compute:RtcBattery:perf managed object property")
_CfprApComputeRtcBatteryPower_Type = CfprApEquipmentPowerState
_CfprApComputeRtcBatteryPower_Object = MibTableColumn
cfprApComputeRtcBatteryPower = _CfprApComputeRtcBatteryPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 11),
    _CfprApComputeRtcBatteryPower_Type()
)
cfprApComputeRtcBatteryPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryPower.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryPower.setDescription("Cisco Firepower compute:RtcBattery:power managed object property")
_CfprApComputeRtcBatteryPresence_Type = CfprApEquipmentPresence
_CfprApComputeRtcBatteryPresence_Object = MibTableColumn
cfprApComputeRtcBatteryPresence = _CfprApComputeRtcBatteryPresence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 12),
    _CfprApComputeRtcBatteryPresence_Type()
)
cfprApComputeRtcBatteryPresence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryPresence.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryPresence.setDescription("Cisco Firepower compute:RtcBattery:presence managed object property")
_CfprApComputeRtcBatteryRevision_Type = SnmpAdminString
_CfprApComputeRtcBatteryRevision_Object = MibTableColumn
cfprApComputeRtcBatteryRevision = _CfprApComputeRtcBatteryRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 13),
    _CfprApComputeRtcBatteryRevision_Type()
)
cfprApComputeRtcBatteryRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryRevision.setDescription("Cisco Firepower compute:RtcBattery:revision managed object property")
_CfprApComputeRtcBatterySerial_Type = SnmpAdminString
_CfprApComputeRtcBatterySerial_Object = MibTableColumn
cfprApComputeRtcBatterySerial = _CfprApComputeRtcBatterySerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 14),
    _CfprApComputeRtcBatterySerial_Type()
)
cfprApComputeRtcBatterySerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatterySerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatterySerial.setDescription("Cisco Firepower compute:RtcBattery:serial managed object property")
_CfprApComputeRtcBatteryThermal_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeRtcBatteryThermal_Object = MibTableColumn
cfprApComputeRtcBatteryThermal = _CfprApComputeRtcBatteryThermal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 15),
    _CfprApComputeRtcBatteryThermal_Type()
)
cfprApComputeRtcBatteryThermal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryThermal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryThermal.setDescription("Cisco Firepower compute:RtcBattery:thermal managed object property")
_CfprApComputeRtcBatteryVendor_Type = SnmpAdminString
_CfprApComputeRtcBatteryVendor_Object = MibTableColumn
cfprApComputeRtcBatteryVendor = _CfprApComputeRtcBatteryVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 16),
    _CfprApComputeRtcBatteryVendor_Type()
)
cfprApComputeRtcBatteryVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryVendor.setDescription("Cisco Firepower compute:RtcBattery:vendor managed object property")
_CfprApComputeRtcBatteryVoltage_Type = CfprApEquipmentSensorThresholdStatus
_CfprApComputeRtcBatteryVoltage_Object = MibTableColumn
cfprApComputeRtcBatteryVoltage = _CfprApComputeRtcBatteryVoltage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 58, 1, 17),
    _CfprApComputeRtcBatteryVoltage_Type()
)
cfprApComputeRtcBatteryVoltage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryVoltage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeRtcBatteryVoltage.setDescription("Cisco Firepower compute:RtcBattery:voltage managed object property")
_CfprApComputeScrubPolicyTable_Object = MibTable
cfprApComputeScrubPolicyTable = _CfprApComputeScrubPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59)
)
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyTable.setDescription("Cisco Firepower compute:ScrubPolicy managed object table")
_CfprApComputeScrubPolicyEntry_Object = MibTableRow
cfprApComputeScrubPolicyEntry = _CfprApComputeScrubPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1)
)
cfprApComputeScrubPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeScrubPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyEntry.setDescription("Entry for the cfprApComputeScrubPolicyTable table.")
_CfprApComputeScrubPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeScrubPolicyInstanceId_Object = MibTableColumn
cfprApComputeScrubPolicyInstanceId = _CfprApComputeScrubPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 1),
    _CfprApComputeScrubPolicyInstanceId_Type()
)
cfprApComputeScrubPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeScrubPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeScrubPolicyDn_Object = MibTableColumn
cfprApComputeScrubPolicyDn = _CfprApComputeScrubPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 2),
    _CfprApComputeScrubPolicyDn_Type()
)
cfprApComputeScrubPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyDn.setDescription("Cisco Firepower compute:ScrubPolicy:dn managed object property")
_CfprApComputeScrubPolicyRn_Type = SnmpAdminString
_CfprApComputeScrubPolicyRn_Object = MibTableColumn
cfprApComputeScrubPolicyRn = _CfprApComputeScrubPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 3),
    _CfprApComputeScrubPolicyRn_Type()
)
cfprApComputeScrubPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyRn.setDescription("Cisco Firepower compute:ScrubPolicy:rn managed object property")
_CfprApComputeScrubPolicyBiosSettingsScrub_Type = CfprApComputeScrubAction
_CfprApComputeScrubPolicyBiosSettingsScrub_Object = MibTableColumn
cfprApComputeScrubPolicyBiosSettingsScrub = _CfprApComputeScrubPolicyBiosSettingsScrub_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 4),
    _CfprApComputeScrubPolicyBiosSettingsScrub_Type()
)
cfprApComputeScrubPolicyBiosSettingsScrub.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyBiosSettingsScrub.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyBiosSettingsScrub.setDescription("Cisco Firepower compute:ScrubPolicy:biosSettingsScrub managed object property")
_CfprApComputeScrubPolicyDescr_Type = SnmpAdminString
_CfprApComputeScrubPolicyDescr_Object = MibTableColumn
cfprApComputeScrubPolicyDescr = _CfprApComputeScrubPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 5),
    _CfprApComputeScrubPolicyDescr_Type()
)
cfprApComputeScrubPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyDescr.setDescription("Cisco Firepower compute:ScrubPolicy:descr managed object property")
_CfprApComputeScrubPolicyDiskScrub_Type = CfprApComputeScrubAction
_CfprApComputeScrubPolicyDiskScrub_Object = MibTableColumn
cfprApComputeScrubPolicyDiskScrub = _CfprApComputeScrubPolicyDiskScrub_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 6),
    _CfprApComputeScrubPolicyDiskScrub_Type()
)
cfprApComputeScrubPolicyDiskScrub.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyDiskScrub.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyDiskScrub.setDescription("Cisco Firepower compute:ScrubPolicy:diskScrub managed object property")
_CfprApComputeScrubPolicyFlexFlashScrub_Type = CfprApComputeScrubAction
_CfprApComputeScrubPolicyFlexFlashScrub_Object = MibTableColumn
cfprApComputeScrubPolicyFlexFlashScrub = _CfprApComputeScrubPolicyFlexFlashScrub_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 7),
    _CfprApComputeScrubPolicyFlexFlashScrub_Type()
)
cfprApComputeScrubPolicyFlexFlashScrub.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyFlexFlashScrub.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyFlexFlashScrub.setDescription("Cisco Firepower compute:ScrubPolicy:flexFlashScrub managed object property")
_CfprApComputeScrubPolicyIntId_Type = SnmpAdminString
_CfprApComputeScrubPolicyIntId_Object = MibTableColumn
cfprApComputeScrubPolicyIntId = _CfprApComputeScrubPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 8),
    _CfprApComputeScrubPolicyIntId_Type()
)
cfprApComputeScrubPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyIntId.setDescription("Cisco Firepower compute:ScrubPolicy:intId managed object property")
_CfprApComputeScrubPolicyName_Type = SnmpAdminString
_CfprApComputeScrubPolicyName_Object = MibTableColumn
cfprApComputeScrubPolicyName = _CfprApComputeScrubPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 9),
    _CfprApComputeScrubPolicyName_Type()
)
cfprApComputeScrubPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyName.setDescription("Cisco Firepower compute:ScrubPolicy:name managed object property")
_CfprApComputeScrubPolicyPolicyLevel_Type = Gauge32
_CfprApComputeScrubPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeScrubPolicyPolicyLevel = _CfprApComputeScrubPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 10),
    _CfprApComputeScrubPolicyPolicyLevel_Type()
)
cfprApComputeScrubPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyPolicyLevel.setDescription("Cisco Firepower compute:ScrubPolicy:policyLevel managed object property")
_CfprApComputeScrubPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeScrubPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeScrubPolicyPolicyOwner = _CfprApComputeScrubPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 59, 1, 11),
    _CfprApComputeScrubPolicyPolicyOwner_Type()
)
cfprApComputeScrubPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeScrubPolicyPolicyOwner.setDescription("Cisco Firepower compute:ScrubPolicy:policyOwner managed object property")
_CfprApComputeServerDiscPolicyTable_Object = MibTable
cfprApComputeServerDiscPolicyTable = _CfprApComputeServerDiscPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60)
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyTable.setDescription("Cisco Firepower compute:ServerDiscPolicy managed object table")
_CfprApComputeServerDiscPolicyEntry_Object = MibTableRow
cfprApComputeServerDiscPolicyEntry = _CfprApComputeServerDiscPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1)
)
cfprApComputeServerDiscPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeServerDiscPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyEntry.setDescription("Entry for the cfprApComputeServerDiscPolicyTable table.")
_CfprApComputeServerDiscPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeServerDiscPolicyInstanceId_Object = MibTableColumn
cfprApComputeServerDiscPolicyInstanceId = _CfprApComputeServerDiscPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 1),
    _CfprApComputeServerDiscPolicyInstanceId_Type()
)
cfprApComputeServerDiscPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeServerDiscPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeServerDiscPolicyDn_Object = MibTableColumn
cfprApComputeServerDiscPolicyDn = _CfprApComputeServerDiscPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 2),
    _CfprApComputeServerDiscPolicyDn_Type()
)
cfprApComputeServerDiscPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyDn.setDescription("Cisco Firepower compute:ServerDiscPolicy:dn managed object property")
_CfprApComputeServerDiscPolicyRn_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyRn_Object = MibTableColumn
cfprApComputeServerDiscPolicyRn = _CfprApComputeServerDiscPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 3),
    _CfprApComputeServerDiscPolicyRn_Type()
)
cfprApComputeServerDiscPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyRn.setDescription("Cisco Firepower compute:ServerDiscPolicy:rn managed object property")
_CfprApComputeServerDiscPolicyAction_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyAction_Object = MibTableColumn
cfprApComputeServerDiscPolicyAction = _CfprApComputeServerDiscPolicyAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 4),
    _CfprApComputeServerDiscPolicyAction_Type()
)
cfprApComputeServerDiscPolicyAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyAction.setDescription("Cisco Firepower compute:ServerDiscPolicy:action managed object property")
_CfprApComputeServerDiscPolicyDescr_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyDescr_Object = MibTableColumn
cfprApComputeServerDiscPolicyDescr = _CfprApComputeServerDiscPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 5),
    _CfprApComputeServerDiscPolicyDescr_Type()
)
cfprApComputeServerDiscPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyDescr.setDescription("Cisco Firepower compute:ServerDiscPolicy:descr managed object property")
_CfprApComputeServerDiscPolicyFsmDescr_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmDescr_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmDescr = _CfprApComputeServerDiscPolicyFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 6),
    _CfprApComputeServerDiscPolicyFsmDescr_Type()
)
cfprApComputeServerDiscPolicyFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmDescr.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmDescr managed object property")
_CfprApComputeServerDiscPolicyFsmPrev_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmPrev_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmPrev = _CfprApComputeServerDiscPolicyFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 7),
    _CfprApComputeServerDiscPolicyFsmPrev_Type()
)
cfprApComputeServerDiscPolicyFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmPrev.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmPrev managed object property")
_CfprApComputeServerDiscPolicyFsmProgr_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmProgr_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmProgr = _CfprApComputeServerDiscPolicyFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 8),
    _CfprApComputeServerDiscPolicyFsmProgr_Type()
)
cfprApComputeServerDiscPolicyFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmProgr.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmProgr managed object property")
_CfprApComputeServerDiscPolicyFsmRmtInvErrCode_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmRmtInvErrCode_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmRmtInvErrCode = _CfprApComputeServerDiscPolicyFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 9),
    _CfprApComputeServerDiscPolicyFsmRmtInvErrCode_Type()
)
cfprApComputeServerDiscPolicyFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtInvErrCode.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmRmtInvErrCode managed object property")
_CfprApComputeServerDiscPolicyFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmRmtInvErrDescr_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmRmtInvErrDescr = _CfprApComputeServerDiscPolicyFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 10),
    _CfprApComputeServerDiscPolicyFsmRmtInvErrDescr_Type()
)
cfprApComputeServerDiscPolicyFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtInvErrDescr.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmRmtInvErrDescr managed object property")
_CfprApComputeServerDiscPolicyFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApComputeServerDiscPolicyFsmRmtInvRslt_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmRmtInvRslt = _CfprApComputeServerDiscPolicyFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 11),
    _CfprApComputeServerDiscPolicyFsmRmtInvRslt_Type()
)
cfprApComputeServerDiscPolicyFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtInvRslt.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmRmtInvRslt managed object property")
_CfprApComputeServerDiscPolicyFsmStageDescr_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmStageDescr_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageDescr = _CfprApComputeServerDiscPolicyFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 12),
    _CfprApComputeServerDiscPolicyFsmStageDescr_Type()
)
cfprApComputeServerDiscPolicyFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageDescr.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmStageDescr managed object property")
_CfprApComputeServerDiscPolicyFsmStamp_Type = DateAndTime
_CfprApComputeServerDiscPolicyFsmStamp_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStamp = _CfprApComputeServerDiscPolicyFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 13),
    _CfprApComputeServerDiscPolicyFsmStamp_Type()
)
cfprApComputeServerDiscPolicyFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStamp.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmStamp managed object property")
_CfprApComputeServerDiscPolicyFsmStatus_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmStatus_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStatus = _CfprApComputeServerDiscPolicyFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 14),
    _CfprApComputeServerDiscPolicyFsmStatus_Type()
)
cfprApComputeServerDiscPolicyFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStatus.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmStatus managed object property")
_CfprApComputeServerDiscPolicyFsmTry_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmTry_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTry = _CfprApComputeServerDiscPolicyFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 15),
    _CfprApComputeServerDiscPolicyFsmTry_Type()
)
cfprApComputeServerDiscPolicyFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTry.setDescription("Cisco Firepower compute:ServerDiscPolicy:fsmTry managed object property")
_CfprApComputeServerDiscPolicyIntId_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyIntId_Object = MibTableColumn
cfprApComputeServerDiscPolicyIntId = _CfprApComputeServerDiscPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 16),
    _CfprApComputeServerDiscPolicyIntId_Type()
)
cfprApComputeServerDiscPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyIntId.setDescription("Cisco Firepower compute:ServerDiscPolicy:intId managed object property")
_CfprApComputeServerDiscPolicyName_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyName_Object = MibTableColumn
cfprApComputeServerDiscPolicyName = _CfprApComputeServerDiscPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 17),
    _CfprApComputeServerDiscPolicyName_Type()
)
cfprApComputeServerDiscPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyName.setDescription("Cisco Firepower compute:ServerDiscPolicy:name managed object property")
_CfprApComputeServerDiscPolicyPolicyLevel_Type = Gauge32
_CfprApComputeServerDiscPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeServerDiscPolicyPolicyLevel = _CfprApComputeServerDiscPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 18),
    _CfprApComputeServerDiscPolicyPolicyLevel_Type()
)
cfprApComputeServerDiscPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyPolicyLevel.setDescription("Cisco Firepower compute:ServerDiscPolicy:policyLevel managed object property")
_CfprApComputeServerDiscPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeServerDiscPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeServerDiscPolicyPolicyOwner = _CfprApComputeServerDiscPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 19),
    _CfprApComputeServerDiscPolicyPolicyOwner_Type()
)
cfprApComputeServerDiscPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyPolicyOwner.setDescription("Cisco Firepower compute:ServerDiscPolicy:policyOwner managed object property")
_CfprApComputeServerDiscPolicyQualifier_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyQualifier_Object = MibTableColumn
cfprApComputeServerDiscPolicyQualifier = _CfprApComputeServerDiscPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 20),
    _CfprApComputeServerDiscPolicyQualifier_Type()
)
cfprApComputeServerDiscPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyQualifier.setDescription("Cisco Firepower compute:ServerDiscPolicy:qualifier managed object property")
_CfprApComputeServerDiscPolicyScrubPolicyName_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyScrubPolicyName_Object = MibTableColumn
cfprApComputeServerDiscPolicyScrubPolicyName = _CfprApComputeServerDiscPolicyScrubPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 60, 1, 21),
    _CfprApComputeServerDiscPolicyScrubPolicyName_Type()
)
cfprApComputeServerDiscPolicyScrubPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyScrubPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyScrubPolicyName.setDescription("Cisco Firepower compute:ServerDiscPolicy:scrubPolicyName managed object property")
_CfprApComputeServerDiscPolicyFsmTable_Object = MibTable
cfprApComputeServerDiscPolicyFsmTable = _CfprApComputeServerDiscPolicyFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61)
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTable.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm managed object table")
_CfprApComputeServerDiscPolicyFsmEntry_Object = MibTableRow
cfprApComputeServerDiscPolicyFsmEntry = _CfprApComputeServerDiscPolicyFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1)
)
cfprApComputeServerDiscPolicyFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeServerDiscPolicyFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmEntry.setDescription("Entry for the cfprApComputeServerDiscPolicyFsmTable table.")
_CfprApComputeServerDiscPolicyFsmInstanceId_Type = CfprApManagedObjectId
_CfprApComputeServerDiscPolicyFsmInstanceId_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmInstanceId = _CfprApComputeServerDiscPolicyFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 1),
    _CfprApComputeServerDiscPolicyFsmInstanceId_Type()
)
cfprApComputeServerDiscPolicyFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeServerDiscPolicyFsmDn_Type = CfprApManagedObjectDn
_CfprApComputeServerDiscPolicyFsmDn_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmDn = _CfprApComputeServerDiscPolicyFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 2),
    _CfprApComputeServerDiscPolicyFsmDn_Type()
)
cfprApComputeServerDiscPolicyFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmDn.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:dn managed object property")
_CfprApComputeServerDiscPolicyFsmRn_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmRn_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmRn = _CfprApComputeServerDiscPolicyFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 3),
    _CfprApComputeServerDiscPolicyFsmRn_Type()
)
cfprApComputeServerDiscPolicyFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRn.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:rn managed object property")
_CfprApComputeServerDiscPolicyFsmCompletionTime_Type = DateAndTime
_CfprApComputeServerDiscPolicyFsmCompletionTime_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmCompletionTime = _CfprApComputeServerDiscPolicyFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 4),
    _CfprApComputeServerDiscPolicyFsmCompletionTime_Type()
)
cfprApComputeServerDiscPolicyFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmCompletionTime.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:completionTime managed object property")
_CfprApComputeServerDiscPolicyFsmCurrentFsm_Type = CfprApComputeServerDiscPolicyFsmCurrentFsm
_CfprApComputeServerDiscPolicyFsmCurrentFsm_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmCurrentFsm = _CfprApComputeServerDiscPolicyFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 5),
    _CfprApComputeServerDiscPolicyFsmCurrentFsm_Type()
)
cfprApComputeServerDiscPolicyFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmCurrentFsm.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:currentFsm managed object property")
_CfprApComputeServerDiscPolicyFsmDescrData_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmDescrData_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmDescrData = _CfprApComputeServerDiscPolicyFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 6),
    _CfprApComputeServerDiscPolicyFsmDescrData_Type()
)
cfprApComputeServerDiscPolicyFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmDescrData.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:descr managed object property")
_CfprApComputeServerDiscPolicyFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputeServerDiscPolicyFsmFsmStatus_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmFsmStatus = _CfprApComputeServerDiscPolicyFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 7),
    _CfprApComputeServerDiscPolicyFsmFsmStatus_Type()
)
cfprApComputeServerDiscPolicyFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmFsmStatus.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:fsmStatus managed object property")
_CfprApComputeServerDiscPolicyFsmProgress_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmProgress_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmProgress = _CfprApComputeServerDiscPolicyFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 8),
    _CfprApComputeServerDiscPolicyFsmProgress_Type()
)
cfprApComputeServerDiscPolicyFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmProgress.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:progress managed object property")
_CfprApComputeServerDiscPolicyFsmRmtErrCode_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmRmtErrCode_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmRmtErrCode = _CfprApComputeServerDiscPolicyFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 9),
    _CfprApComputeServerDiscPolicyFsmRmtErrCode_Type()
)
cfprApComputeServerDiscPolicyFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtErrCode.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:rmtErrCode managed object property")
_CfprApComputeServerDiscPolicyFsmRmtErrDescr_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmRmtErrDescr_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmRmtErrDescr = _CfprApComputeServerDiscPolicyFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 10),
    _CfprApComputeServerDiscPolicyFsmRmtErrDescr_Type()
)
cfprApComputeServerDiscPolicyFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtErrDescr.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:rmtErrDescr managed object property")
_CfprApComputeServerDiscPolicyFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApComputeServerDiscPolicyFsmRmtRslt_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmRmtRslt = _CfprApComputeServerDiscPolicyFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 61, 1, 11),
    _CfprApComputeServerDiscPolicyFsmRmtRslt_Type()
)
cfprApComputeServerDiscPolicyFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmRmtRslt.setDescription("Cisco Firepower compute:ServerDiscPolicyFsm:rmtRslt managed object property")
_CfprApComputeServerDiscPolicyFsmStageTable_Object = MibTable
cfprApComputeServerDiscPolicyFsmStageTable = _CfprApComputeServerDiscPolicyFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62)
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageTable.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage managed object table")
_CfprApComputeServerDiscPolicyFsmStageEntry_Object = MibTableRow
cfprApComputeServerDiscPolicyFsmStageEntry = _CfprApComputeServerDiscPolicyFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1)
)
cfprApComputeServerDiscPolicyFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeServerDiscPolicyFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageEntry.setDescription("Entry for the cfprApComputeServerDiscPolicyFsmStageTable table.")
_CfprApComputeServerDiscPolicyFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApComputeServerDiscPolicyFsmStageInstanceId_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageInstanceId = _CfprApComputeServerDiscPolicyFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 1),
    _CfprApComputeServerDiscPolicyFsmStageInstanceId_Type()
)
cfprApComputeServerDiscPolicyFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeServerDiscPolicyFsmStageDn_Type = CfprApManagedObjectDn
_CfprApComputeServerDiscPolicyFsmStageDn_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageDn = _CfprApComputeServerDiscPolicyFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 2),
    _CfprApComputeServerDiscPolicyFsmStageDn_Type()
)
cfprApComputeServerDiscPolicyFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageDn.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:dn managed object property")
_CfprApComputeServerDiscPolicyFsmStageRn_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmStageRn_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageRn = _CfprApComputeServerDiscPolicyFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 3),
    _CfprApComputeServerDiscPolicyFsmStageRn_Type()
)
cfprApComputeServerDiscPolicyFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageRn.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:rn managed object property")
_CfprApComputeServerDiscPolicyFsmStageDescrData_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmStageDescrData_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageDescrData = _CfprApComputeServerDiscPolicyFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 4),
    _CfprApComputeServerDiscPolicyFsmStageDescrData_Type()
)
cfprApComputeServerDiscPolicyFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageDescrData.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:descr managed object property")
_CfprApComputeServerDiscPolicyFsmStageLastUpdateTime_Type = DateAndTime
_CfprApComputeServerDiscPolicyFsmStageLastUpdateTime_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageLastUpdateTime = _CfprApComputeServerDiscPolicyFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 5),
    _CfprApComputeServerDiscPolicyFsmStageLastUpdateTime_Type()
)
cfprApComputeServerDiscPolicyFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageLastUpdateTime.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:lastUpdateTime managed object property")
_CfprApComputeServerDiscPolicyFsmStageName_Type = CfprApComputeServerDiscPolicyFsmStageName
_CfprApComputeServerDiscPolicyFsmStageName_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageName = _CfprApComputeServerDiscPolicyFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 6),
    _CfprApComputeServerDiscPolicyFsmStageName_Type()
)
cfprApComputeServerDiscPolicyFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageName.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:name managed object property")
_CfprApComputeServerDiscPolicyFsmStageOrder_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmStageOrder_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageOrder = _CfprApComputeServerDiscPolicyFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 7),
    _CfprApComputeServerDiscPolicyFsmStageOrder_Type()
)
cfprApComputeServerDiscPolicyFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageOrder.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:order managed object property")
_CfprApComputeServerDiscPolicyFsmStageRetry_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmStageRetry_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageRetry = _CfprApComputeServerDiscPolicyFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 8),
    _CfprApComputeServerDiscPolicyFsmStageRetry_Type()
)
cfprApComputeServerDiscPolicyFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageRetry.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:retry managed object property")
_CfprApComputeServerDiscPolicyFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApComputeServerDiscPolicyFsmStageStageStatus_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmStageStageStatus = _CfprApComputeServerDiscPolicyFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 62, 1, 9),
    _CfprApComputeServerDiscPolicyFsmStageStageStatus_Type()
)
cfprApComputeServerDiscPolicyFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmStageStageStatus.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmStage:stageStatus managed object property")
_CfprApComputeServerDiscPolicyFsmTaskTable_Object = MibTable
cfprApComputeServerDiscPolicyFsmTaskTable = _CfprApComputeServerDiscPolicyFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63)
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskTable.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmTask managed object table")
_CfprApComputeServerDiscPolicyFsmTaskEntry_Object = MibTableRow
cfprApComputeServerDiscPolicyFsmTaskEntry = _CfprApComputeServerDiscPolicyFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1)
)
cfprApComputeServerDiscPolicyFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeServerDiscPolicyFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskEntry.setDescription("Entry for the cfprApComputeServerDiscPolicyFsmTaskTable table.")
_CfprApComputeServerDiscPolicyFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApComputeServerDiscPolicyFsmTaskInstanceId_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTaskInstanceId = _CfprApComputeServerDiscPolicyFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1, 1),
    _CfprApComputeServerDiscPolicyFsmTaskInstanceId_Type()
)
cfprApComputeServerDiscPolicyFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeServerDiscPolicyFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApComputeServerDiscPolicyFsmTaskDn_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTaskDn = _CfprApComputeServerDiscPolicyFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1, 2),
    _CfprApComputeServerDiscPolicyFsmTaskDn_Type()
)
cfprApComputeServerDiscPolicyFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskDn.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmTask:dn managed object property")
_CfprApComputeServerDiscPolicyFsmTaskRn_Type = SnmpAdminString
_CfprApComputeServerDiscPolicyFsmTaskRn_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTaskRn = _CfprApComputeServerDiscPolicyFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1, 3),
    _CfprApComputeServerDiscPolicyFsmTaskRn_Type()
)
cfprApComputeServerDiscPolicyFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskRn.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmTask:rn managed object property")
_CfprApComputeServerDiscPolicyFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApComputeServerDiscPolicyFsmTaskCompletion_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTaskCompletion = _CfprApComputeServerDiscPolicyFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1, 4),
    _CfprApComputeServerDiscPolicyFsmTaskCompletion_Type()
)
cfprApComputeServerDiscPolicyFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskCompletion.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmTask:completion managed object property")
_CfprApComputeServerDiscPolicyFsmTaskFlags_Type = CfprApFsmFlags
_CfprApComputeServerDiscPolicyFsmTaskFlags_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTaskFlags = _CfprApComputeServerDiscPolicyFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1, 5),
    _CfprApComputeServerDiscPolicyFsmTaskFlags_Type()
)
cfprApComputeServerDiscPolicyFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskFlags.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmTask:flags managed object property")
_CfprApComputeServerDiscPolicyFsmTaskItem_Type = CfprApComputeServerDiscPolicyFsmTaskItem
_CfprApComputeServerDiscPolicyFsmTaskItem_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTaskItem = _CfprApComputeServerDiscPolicyFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1, 6),
    _CfprApComputeServerDiscPolicyFsmTaskItem_Type()
)
cfprApComputeServerDiscPolicyFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskItem.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmTask:item managed object property")
_CfprApComputeServerDiscPolicyFsmTaskSeqId_Type = Gauge32
_CfprApComputeServerDiscPolicyFsmTaskSeqId_Object = MibTableColumn
cfprApComputeServerDiscPolicyFsmTaskSeqId = _CfprApComputeServerDiscPolicyFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 63, 1, 7),
    _CfprApComputeServerDiscPolicyFsmTaskSeqId_Type()
)
cfprApComputeServerDiscPolicyFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerDiscPolicyFsmTaskSeqId.setDescription("Cisco Firepower compute:ServerDiscPolicyFsmTask:seqId managed object property")
_CfprApComputeServerMgmtPolicyTable_Object = MibTable
cfprApComputeServerMgmtPolicyTable = _CfprApComputeServerMgmtPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64)
)
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyTable.setDescription("Cisco Firepower compute:ServerMgmtPolicy managed object table")
_CfprApComputeServerMgmtPolicyEntry_Object = MibTableRow
cfprApComputeServerMgmtPolicyEntry = _CfprApComputeServerMgmtPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1)
)
cfprApComputeServerMgmtPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeServerMgmtPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyEntry.setDescription("Entry for the cfprApComputeServerMgmtPolicyTable table.")
_CfprApComputeServerMgmtPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApComputeServerMgmtPolicyInstanceId_Object = MibTableColumn
cfprApComputeServerMgmtPolicyInstanceId = _CfprApComputeServerMgmtPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 1),
    _CfprApComputeServerMgmtPolicyInstanceId_Type()
)
cfprApComputeServerMgmtPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeServerMgmtPolicyDn_Type = CfprApManagedObjectDn
_CfprApComputeServerMgmtPolicyDn_Object = MibTableColumn
cfprApComputeServerMgmtPolicyDn = _CfprApComputeServerMgmtPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 2),
    _CfprApComputeServerMgmtPolicyDn_Type()
)
cfprApComputeServerMgmtPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyDn.setDescription("Cisco Firepower compute:ServerMgmtPolicy:dn managed object property")
_CfprApComputeServerMgmtPolicyRn_Type = SnmpAdminString
_CfprApComputeServerMgmtPolicyRn_Object = MibTableColumn
cfprApComputeServerMgmtPolicyRn = _CfprApComputeServerMgmtPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 3),
    _CfprApComputeServerMgmtPolicyRn_Type()
)
cfprApComputeServerMgmtPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyRn.setDescription("Cisco Firepower compute:ServerMgmtPolicy:rn managed object property")
_CfprApComputeServerMgmtPolicyAction_Type = CfprApComputeServerMgmtDiscAction
_CfprApComputeServerMgmtPolicyAction_Object = MibTableColumn
cfprApComputeServerMgmtPolicyAction = _CfprApComputeServerMgmtPolicyAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 4),
    _CfprApComputeServerMgmtPolicyAction_Type()
)
cfprApComputeServerMgmtPolicyAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyAction.setDescription("Cisco Firepower compute:ServerMgmtPolicy:action managed object property")
_CfprApComputeServerMgmtPolicyDescr_Type = SnmpAdminString
_CfprApComputeServerMgmtPolicyDescr_Object = MibTableColumn
cfprApComputeServerMgmtPolicyDescr = _CfprApComputeServerMgmtPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 5),
    _CfprApComputeServerMgmtPolicyDescr_Type()
)
cfprApComputeServerMgmtPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyDescr.setDescription("Cisco Firepower compute:ServerMgmtPolicy:descr managed object property")
_CfprApComputeServerMgmtPolicyIntId_Type = SnmpAdminString
_CfprApComputeServerMgmtPolicyIntId_Object = MibTableColumn
cfprApComputeServerMgmtPolicyIntId = _CfprApComputeServerMgmtPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 6),
    _CfprApComputeServerMgmtPolicyIntId_Type()
)
cfprApComputeServerMgmtPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyIntId.setDescription("Cisco Firepower compute:ServerMgmtPolicy:intId managed object property")
_CfprApComputeServerMgmtPolicyName_Type = SnmpAdminString
_CfprApComputeServerMgmtPolicyName_Object = MibTableColumn
cfprApComputeServerMgmtPolicyName = _CfprApComputeServerMgmtPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 7),
    _CfprApComputeServerMgmtPolicyName_Type()
)
cfprApComputeServerMgmtPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyName.setDescription("Cisco Firepower compute:ServerMgmtPolicy:name managed object property")
_CfprApComputeServerMgmtPolicyPolicyLevel_Type = Gauge32
_CfprApComputeServerMgmtPolicyPolicyLevel_Object = MibTableColumn
cfprApComputeServerMgmtPolicyPolicyLevel = _CfprApComputeServerMgmtPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 8),
    _CfprApComputeServerMgmtPolicyPolicyLevel_Type()
)
cfprApComputeServerMgmtPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyPolicyLevel.setDescription("Cisco Firepower compute:ServerMgmtPolicy:policyLevel managed object property")
_CfprApComputeServerMgmtPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApComputeServerMgmtPolicyPolicyOwner_Object = MibTableColumn
cfprApComputeServerMgmtPolicyPolicyOwner = _CfprApComputeServerMgmtPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 9),
    _CfprApComputeServerMgmtPolicyPolicyOwner_Type()
)
cfprApComputeServerMgmtPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyPolicyOwner.setDescription("Cisco Firepower compute:ServerMgmtPolicy:policyOwner managed object property")
_CfprApComputeServerMgmtPolicyQualifier_Type = SnmpAdminString
_CfprApComputeServerMgmtPolicyQualifier_Object = MibTableColumn
cfprApComputeServerMgmtPolicyQualifier = _CfprApComputeServerMgmtPolicyQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 64, 1, 10),
    _CfprApComputeServerMgmtPolicyQualifier_Type()
)
cfprApComputeServerMgmtPolicyQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeServerMgmtPolicyQualifier.setDescription("Cisco Firepower compute:ServerMgmtPolicy:qualifier managed object property")
_CfprApComputeSlotQualTable_Object = MibTable
cfprApComputeSlotQualTable = _CfprApComputeSlotQualTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 65)
)
if mibBuilder.loadTexts:
    cfprApComputeSlotQualTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualTable.setDescription("Cisco Firepower compute:SlotQual managed object table")
_CfprApComputeSlotQualEntry_Object = MibTableRow
cfprApComputeSlotQualEntry = _CfprApComputeSlotQualEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 65, 1)
)
cfprApComputeSlotQualEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMPUTE-MIB", "cfprApComputeSlotQualInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApComputeSlotQualEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualEntry.setDescription("Entry for the cfprApComputeSlotQualTable table.")
_CfprApComputeSlotQualInstanceId_Type = CfprApManagedObjectId
_CfprApComputeSlotQualInstanceId_Object = MibTableColumn
cfprApComputeSlotQualInstanceId = _CfprApComputeSlotQualInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 65, 1, 1),
    _CfprApComputeSlotQualInstanceId_Type()
)
cfprApComputeSlotQualInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApComputeSlotQualDn_Type = CfprApManagedObjectDn
_CfprApComputeSlotQualDn_Object = MibTableColumn
cfprApComputeSlotQualDn = _CfprApComputeSlotQualDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 65, 1, 2),
    _CfprApComputeSlotQualDn_Type()
)
cfprApComputeSlotQualDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualDn.setDescription("Cisco Firepower compute:SlotQual:dn managed object property")
_CfprApComputeSlotQualRn_Type = SnmpAdminString
_CfprApComputeSlotQualRn_Object = MibTableColumn
cfprApComputeSlotQualRn = _CfprApComputeSlotQualRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 65, 1, 3),
    _CfprApComputeSlotQualRn_Type()
)
cfprApComputeSlotQualRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualRn.setDescription("Cisco Firepower compute:SlotQual:rn managed object property")
_CfprApComputeSlotQualMaxId_Type = CfprApComputeSlotQualMaxId
_CfprApComputeSlotQualMaxId_Object = MibTableColumn
cfprApComputeSlotQualMaxId = _CfprApComputeSlotQualMaxId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 65, 1, 4),
    _CfprApComputeSlotQualMaxId_Type()
)
cfprApComputeSlotQualMaxId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualMaxId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualMaxId.setDescription("Cisco Firepower compute:SlotQual:maxId managed object property")
_CfprApComputeSlotQualMinId_Type = CfprApComputeSlotQualMinId
_CfprApComputeSlotQualMinId_Object = MibTableColumn
cfprApComputeSlotQualMinId = _CfprApComputeSlotQualMinId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 12, 65, 1, 5),
    _CfprApComputeSlotQualMinId_Type()
)
cfprApComputeSlotQualMinId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualMinId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApComputeSlotQualMinId.setDescription("Cisco Firepower compute:SlotQual:minId managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-COMPUTE-MIB",
    **{"cfprApComputeObjects": cfprApComputeObjects,
       "cfprApComputeAutoconfigPolicyTable": cfprApComputeAutoconfigPolicyTable,
       "cfprApComputeAutoconfigPolicyEntry": cfprApComputeAutoconfigPolicyEntry,
       "cfprApComputeAutoconfigPolicyInstanceId": cfprApComputeAutoconfigPolicyInstanceId,
       "cfprApComputeAutoconfigPolicyDn": cfprApComputeAutoconfigPolicyDn,
       "cfprApComputeAutoconfigPolicyRn": cfprApComputeAutoconfigPolicyRn,
       "cfprApComputeAutoconfigPolicyDescr": cfprApComputeAutoconfigPolicyDescr,
       "cfprApComputeAutoconfigPolicyDstDn": cfprApComputeAutoconfigPolicyDstDn,
       "cfprApComputeAutoconfigPolicyIntId": cfprApComputeAutoconfigPolicyIntId,
       "cfprApComputeAutoconfigPolicyName": cfprApComputeAutoconfigPolicyName,
       "cfprApComputeAutoconfigPolicyPolicyLevel": cfprApComputeAutoconfigPolicyPolicyLevel,
       "cfprApComputeAutoconfigPolicyPolicyOwner": cfprApComputeAutoconfigPolicyPolicyOwner,
       "cfprApComputeAutoconfigPolicyQualifier": cfprApComputeAutoconfigPolicyQualifier,
       "cfprApComputeAutoconfigPolicySrcTemplName": cfprApComputeAutoconfigPolicySrcTemplName,
       "cfprApComputeBladeTable": cfprApComputeBladeTable,
       "cfprApComputeBladeEntry": cfprApComputeBladeEntry,
       "cfprApComputeBladeInstanceId": cfprApComputeBladeInstanceId,
       "cfprApComputeBladeDn": cfprApComputeBladeDn,
       "cfprApComputeBladeRn": cfprApComputeBladeRn,
       "cfprApComputeBladeAdminPower": cfprApComputeBladeAdminPower,
       "cfprApComputeBladeAdminState": cfprApComputeBladeAdminState,
       "cfprApComputeBladeAssignedToDn": cfprApComputeBladeAssignedToDn,
       "cfprApComputeBladeAssociation": cfprApComputeBladeAssociation,
       "cfprApComputeBladeAvailability": cfprApComputeBladeAvailability,
       "cfprApComputeBladeAvailableMemory": cfprApComputeBladeAvailableMemory,
       "cfprApComputeBladeChassisId": cfprApComputeBladeChassisId,
       "cfprApComputeBladeCheckPoint": cfprApComputeBladeCheckPoint,
       "cfprApComputeBladeConnPath": cfprApComputeBladeConnPath,
       "cfprApComputeBladeConnStatus": cfprApComputeBladeConnStatus,
       "cfprApComputeBladeDescr": cfprApComputeBladeDescr,
       "cfprApComputeBladeDiscovery": cfprApComputeBladeDiscovery,
       "cfprApComputeBladeFltAggr": cfprApComputeBladeFltAggr,
       "cfprApComputeBladeFsmDescr": cfprApComputeBladeFsmDescr,
       "cfprApComputeBladeFsmFlags": cfprApComputeBladeFsmFlags,
       "cfprApComputeBladeFsmPrev": cfprApComputeBladeFsmPrev,
       "cfprApComputeBladeFsmProgr": cfprApComputeBladeFsmProgr,
       "cfprApComputeBladeFsmRmtInvErrCode": cfprApComputeBladeFsmRmtInvErrCode,
       "cfprApComputeBladeFsmRmtInvErrDescr": cfprApComputeBladeFsmRmtInvErrDescr,
       "cfprApComputeBladeFsmRmtInvRslt": cfprApComputeBladeFsmRmtInvRslt,
       "cfprApComputeBladeFsmStageDescr": cfprApComputeBladeFsmStageDescr,
       "cfprApComputeBladeFsmStamp": cfprApComputeBladeFsmStamp,
       "cfprApComputeBladeFsmStatus": cfprApComputeBladeFsmStatus,
       "cfprApComputeBladeFsmTry": cfprApComputeBladeFsmTry,
       "cfprApComputeBladeIntId": cfprApComputeBladeIntId,
       "cfprApComputeBladeLc": cfprApComputeBladeLc,
       "cfprApComputeBladeLcTs": cfprApComputeBladeLcTs,
       "cfprApComputeBladeLocalId": cfprApComputeBladeLocalId,
       "cfprApComputeBladeLowVoltageMemory": cfprApComputeBladeLowVoltageMemory,
       "cfprApComputeBladeManagingInst": cfprApComputeBladeManagingInst,
       "cfprApComputeBladeMemorySpeed": cfprApComputeBladeMemorySpeed,
       "cfprApComputeBladeMfgTime": cfprApComputeBladeMfgTime,
       "cfprApComputeBladeModel": cfprApComputeBladeModel,
       "cfprApComputeBladeName": cfprApComputeBladeName,
       "cfprApComputeBladeNumOfAdaptors": cfprApComputeBladeNumOfAdaptors,
       "cfprApComputeBladeNumOfCores": cfprApComputeBladeNumOfCores,
       "cfprApComputeBladeNumOfCoresEnabled": cfprApComputeBladeNumOfCoresEnabled,
       "cfprApComputeBladeNumOfCpus": cfprApComputeBladeNumOfCpus,
       "cfprApComputeBladeNumOfEthHostIfs": cfprApComputeBladeNumOfEthHostIfs,
       "cfprApComputeBladeNumOfFcHostIfs": cfprApComputeBladeNumOfFcHostIfs,
       "cfprApComputeBladeNumOfThreads": cfprApComputeBladeNumOfThreads,
       "cfprApComputeBladeOperPower": cfprApComputeBladeOperPower,
       "cfprApComputeBladeOperQualifier": cfprApComputeBladeOperQualifier,
       "cfprApComputeBladeOperState": cfprApComputeBladeOperState,
       "cfprApComputeBladeOperability": cfprApComputeBladeOperability,
       "cfprApComputeBladeOriginalUuid": cfprApComputeBladeOriginalUuid,
       "cfprApComputeBladePartNumber": cfprApComputeBladePartNumber,
       "cfprApComputeBladePolicyLevel": cfprApComputeBladePolicyLevel,
       "cfprApComputeBladePolicyOwner": cfprApComputeBladePolicyOwner,
       "cfprApComputeBladePresence": cfprApComputeBladePresence,
       "cfprApComputeBladeRevision": cfprApComputeBladeRevision,
       "cfprApComputeBladeScaledMode": cfprApComputeBladeScaledMode,
       "cfprApComputeBladeSerial": cfprApComputeBladeSerial,
       "cfprApComputeBladeServerId": cfprApComputeBladeServerId,
       "cfprApComputeBladeSlotId": cfprApComputeBladeSlotId,
       "cfprApComputeBladeTotalMemory": cfprApComputeBladeTotalMemory,
       "cfprApComputeBladeUpgradeScenario": cfprApComputeBladeUpgradeScenario,
       "cfprApComputeBladeUsrLbl": cfprApComputeBladeUsrLbl,
       "cfprApComputeBladeUuid": cfprApComputeBladeUuid,
       "cfprApComputeBladeVendor": cfprApComputeBladeVendor,
       "cfprApComputeBladeVid": cfprApComputeBladeVid,
       "cfprApComputeBladeDiscPolicyTable": cfprApComputeBladeDiscPolicyTable,
       "cfprApComputeBladeDiscPolicyEntry": cfprApComputeBladeDiscPolicyEntry,
       "cfprApComputeBladeDiscPolicyInstanceId": cfprApComputeBladeDiscPolicyInstanceId,
       "cfprApComputeBladeDiscPolicyDn": cfprApComputeBladeDiscPolicyDn,
       "cfprApComputeBladeDiscPolicyRn": cfprApComputeBladeDiscPolicyRn,
       "cfprApComputeBladeDiscPolicyAction": cfprApComputeBladeDiscPolicyAction,
       "cfprApComputeBladeDiscPolicyDescr": cfprApComputeBladeDiscPolicyDescr,
       "cfprApComputeBladeDiscPolicyIntId": cfprApComputeBladeDiscPolicyIntId,
       "cfprApComputeBladeDiscPolicyName": cfprApComputeBladeDiscPolicyName,
       "cfprApComputeBladeDiscPolicyPolicyLevel": cfprApComputeBladeDiscPolicyPolicyLevel,
       "cfprApComputeBladeDiscPolicyPolicyOwner": cfprApComputeBladeDiscPolicyPolicyOwner,
       "cfprApComputeBladeDiscPolicyQualifier": cfprApComputeBladeDiscPolicyQualifier,
       "cfprApComputeBladeDiscPolicyScrubPolicyName": cfprApComputeBladeDiscPolicyScrubPolicyName,
       "cfprApComputeBladeFsmTable": cfprApComputeBladeFsmTable,
       "cfprApComputeBladeFsmEntry": cfprApComputeBladeFsmEntry,
       "cfprApComputeBladeFsmInstanceId": cfprApComputeBladeFsmInstanceId,
       "cfprApComputeBladeFsmDn": cfprApComputeBladeFsmDn,
       "cfprApComputeBladeFsmRn": cfprApComputeBladeFsmRn,
       "cfprApComputeBladeFsmCompletionTime": cfprApComputeBladeFsmCompletionTime,
       "cfprApComputeBladeFsmCurrentFsm": cfprApComputeBladeFsmCurrentFsm,
       "cfprApComputeBladeFsmDescrData": cfprApComputeBladeFsmDescrData,
       "cfprApComputeBladeFsmFsmStatus": cfprApComputeBladeFsmFsmStatus,
       "cfprApComputeBladeFsmProgress": cfprApComputeBladeFsmProgress,
       "cfprApComputeBladeFsmRmtErrCode": cfprApComputeBladeFsmRmtErrCode,
       "cfprApComputeBladeFsmRmtErrDescr": cfprApComputeBladeFsmRmtErrDescr,
       "cfprApComputeBladeFsmRmtRslt": cfprApComputeBladeFsmRmtRslt,
       "cfprApComputeBladeFsmStageTable": cfprApComputeBladeFsmStageTable,
       "cfprApComputeBladeFsmStageEntry": cfprApComputeBladeFsmStageEntry,
       "cfprApComputeBladeFsmStageInstanceId": cfprApComputeBladeFsmStageInstanceId,
       "cfprApComputeBladeFsmStageDn": cfprApComputeBladeFsmStageDn,
       "cfprApComputeBladeFsmStageRn": cfprApComputeBladeFsmStageRn,
       "cfprApComputeBladeFsmStageDescrData": cfprApComputeBladeFsmStageDescrData,
       "cfprApComputeBladeFsmStageLastUpdateTime": cfprApComputeBladeFsmStageLastUpdateTime,
       "cfprApComputeBladeFsmStageName": cfprApComputeBladeFsmStageName,
       "cfprApComputeBladeFsmStageOrder": cfprApComputeBladeFsmStageOrder,
       "cfprApComputeBladeFsmStageRetry": cfprApComputeBladeFsmStageRetry,
       "cfprApComputeBladeFsmStageStageStatus": cfprApComputeBladeFsmStageStageStatus,
       "cfprApComputeBladeFsmTaskTable": cfprApComputeBladeFsmTaskTable,
       "cfprApComputeBladeFsmTaskEntry": cfprApComputeBladeFsmTaskEntry,
       "cfprApComputeBladeFsmTaskInstanceId": cfprApComputeBladeFsmTaskInstanceId,
       "cfprApComputeBladeFsmTaskDn": cfprApComputeBladeFsmTaskDn,
       "cfprApComputeBladeFsmTaskRn": cfprApComputeBladeFsmTaskRn,
       "cfprApComputeBladeFsmTaskCompletion": cfprApComputeBladeFsmTaskCompletion,
       "cfprApComputeBladeFsmTaskFlags": cfprApComputeBladeFsmTaskFlags,
       "cfprApComputeBladeFsmTaskItem": cfprApComputeBladeFsmTaskItem,
       "cfprApComputeBladeFsmTaskSeqId": cfprApComputeBladeFsmTaskSeqId,
       "cfprApComputeBladeInheritPolicyTable": cfprApComputeBladeInheritPolicyTable,
       "cfprApComputeBladeInheritPolicyEntry": cfprApComputeBladeInheritPolicyEntry,
       "cfprApComputeBladeInheritPolicyInstanceId": cfprApComputeBladeInheritPolicyInstanceId,
       "cfprApComputeBladeInheritPolicyDn": cfprApComputeBladeInheritPolicyDn,
       "cfprApComputeBladeInheritPolicyRn": cfprApComputeBladeInheritPolicyRn,
       "cfprApComputeBladeInheritPolicyDescr": cfprApComputeBladeInheritPolicyDescr,
       "cfprApComputeBladeInheritPolicyDstDn": cfprApComputeBladeInheritPolicyDstDn,
       "cfprApComputeBladeInheritPolicyIntId": cfprApComputeBladeInheritPolicyIntId,
       "cfprApComputeBladeInheritPolicyName": cfprApComputeBladeInheritPolicyName,
       "cfprApComputeBladeInheritPolicyPolicyLevel": cfprApComputeBladeInheritPolicyPolicyLevel,
       "cfprApComputeBladeInheritPolicyPolicyOwner": cfprApComputeBladeInheritPolicyPolicyOwner,
       "cfprApComputeBladeInheritPolicyQualifier": cfprApComputeBladeInheritPolicyQualifier,
       "cfprApComputeBoardTable": cfprApComputeBoardTable,
       "cfprApComputeBoardEntry": cfprApComputeBoardEntry,
       "cfprApComputeBoardInstanceId": cfprApComputeBoardInstanceId,
       "cfprApComputeBoardDn": cfprApComputeBoardDn,
       "cfprApComputeBoardRn": cfprApComputeBoardRn,
       "cfprApComputeBoardCmosVoltage": cfprApComputeBoardCmosVoltage,
       "cfprApComputeBoardCpuType": cfprApComputeBoardCpuType,
       "cfprApComputeBoardFaultQualifier": cfprApComputeBoardFaultQualifier,
       "cfprApComputeBoardId": cfprApComputeBoardId,
       "cfprApComputeBoardLocationDn": cfprApComputeBoardLocationDn,
       "cfprApComputeBoardModel": cfprApComputeBoardModel,
       "cfprApComputeBoardOperPower": cfprApComputeBoardOperPower,
       "cfprApComputeBoardOperQualifierReason": cfprApComputeBoardOperQualifierReason,
       "cfprApComputeBoardOperState": cfprApComputeBoardOperState,
       "cfprApComputeBoardOperability": cfprApComputeBoardOperability,
       "cfprApComputeBoardPerf": cfprApComputeBoardPerf,
       "cfprApComputeBoardPower": cfprApComputeBoardPower,
       "cfprApComputeBoardPowerUsage": cfprApComputeBoardPowerUsage,
       "cfprApComputeBoardPresence": cfprApComputeBoardPresence,
       "cfprApComputeBoardRevision": cfprApComputeBoardRevision,
       "cfprApComputeBoardSerial": cfprApComputeBoardSerial,
       "cfprApComputeBoardThermal": cfprApComputeBoardThermal,
       "cfprApComputeBoardVendor": cfprApComputeBoardVendor,
       "cfprApComputeBoardVoltage": cfprApComputeBoardVoltage,
       "cfprApComputeBoardConnectorTable": cfprApComputeBoardConnectorTable,
       "cfprApComputeBoardConnectorEntry": cfprApComputeBoardConnectorEntry,
       "cfprApComputeBoardConnectorInstanceId": cfprApComputeBoardConnectorInstanceId,
       "cfprApComputeBoardConnectorDn": cfprApComputeBoardConnectorDn,
       "cfprApComputeBoardConnectorRn": cfprApComputeBoardConnectorRn,
       "cfprApComputeBoardConnectorBoardConnectorType": cfprApComputeBoardConnectorBoardConnectorType,
       "cfprApComputeBoardConnectorMasterSlotId": cfprApComputeBoardConnectorMasterSlotId,
       "cfprApComputeBoardConnectorSlaveSlotId": cfprApComputeBoardConnectorSlaveSlotId,
       "cfprApComputeBoardControllerTable": cfprApComputeBoardControllerTable,
       "cfprApComputeBoardControllerEntry": cfprApComputeBoardControllerEntry,
       "cfprApComputeBoardControllerInstanceId": cfprApComputeBoardControllerInstanceId,
       "cfprApComputeBoardControllerDn": cfprApComputeBoardControllerDn,
       "cfprApComputeBoardControllerRn": cfprApComputeBoardControllerRn,
       "cfprApComputeBoardControllerId": cfprApComputeBoardControllerId,
       "cfprApComputeBoardControllerLocationDn": cfprApComputeBoardControllerLocationDn,
       "cfprApComputeBoardControllerModel": cfprApComputeBoardControllerModel,
       "cfprApComputeBoardControllerOperQualifierReason": cfprApComputeBoardControllerOperQualifierReason,
       "cfprApComputeBoardControllerOperState": cfprApComputeBoardControllerOperState,
       "cfprApComputeBoardControllerOperability": cfprApComputeBoardControllerOperability,
       "cfprApComputeBoardControllerPerf": cfprApComputeBoardControllerPerf,
       "cfprApComputeBoardControllerPower": cfprApComputeBoardControllerPower,
       "cfprApComputeBoardControllerPresence": cfprApComputeBoardControllerPresence,
       "cfprApComputeBoardControllerRevision": cfprApComputeBoardControllerRevision,
       "cfprApComputeBoardControllerSerial": cfprApComputeBoardControllerSerial,
       "cfprApComputeBoardControllerThermal": cfprApComputeBoardControllerThermal,
       "cfprApComputeBoardControllerVendor": cfprApComputeBoardControllerVendor,
       "cfprApComputeBoardControllerVoltage": cfprApComputeBoardControllerVoltage,
       "cfprApComputeChassisConnPolicyTable": cfprApComputeChassisConnPolicyTable,
       "cfprApComputeChassisConnPolicyEntry": cfprApComputeChassisConnPolicyEntry,
       "cfprApComputeChassisConnPolicyInstanceId": cfprApComputeChassisConnPolicyInstanceId,
       "cfprApComputeChassisConnPolicyDn": cfprApComputeChassisConnPolicyDn,
       "cfprApComputeChassisConnPolicyRn": cfprApComputeChassisConnPolicyRn,
       "cfprApComputeChassisConnPolicyAdminState": cfprApComputeChassisConnPolicyAdminState,
       "cfprApComputeChassisConnPolicyChassisId": cfprApComputeChassisConnPolicyChassisId,
       "cfprApComputeChassisConnPolicyDescr": cfprApComputeChassisConnPolicyDescr,
       "cfprApComputeChassisConnPolicyIntId": cfprApComputeChassisConnPolicyIntId,
       "cfprApComputeChassisConnPolicyName": cfprApComputeChassisConnPolicyName,
       "cfprApComputeChassisConnPolicyPolicyLevel": cfprApComputeChassisConnPolicyPolicyLevel,
       "cfprApComputeChassisConnPolicyPolicyOwner": cfprApComputeChassisConnPolicyPolicyOwner,
       "cfprApComputeChassisConnPolicyQualifier": cfprApComputeChassisConnPolicyQualifier,
       "cfprApComputeChassisConnPolicySwitchId": cfprApComputeChassisConnPolicySwitchId,
       "cfprApComputeChassisDiscPolicyTable": cfprApComputeChassisDiscPolicyTable,
       "cfprApComputeChassisDiscPolicyEntry": cfprApComputeChassisDiscPolicyEntry,
       "cfprApComputeChassisDiscPolicyInstanceId": cfprApComputeChassisDiscPolicyInstanceId,
       "cfprApComputeChassisDiscPolicyDn": cfprApComputeChassisDiscPolicyDn,
       "cfprApComputeChassisDiscPolicyRn": cfprApComputeChassisDiscPolicyRn,
       "cfprApComputeChassisDiscPolicyAction": cfprApComputeChassisDiscPolicyAction,
       "cfprApComputeChassisDiscPolicyDescr": cfprApComputeChassisDiscPolicyDescr,
       "cfprApComputeChassisDiscPolicyIntId": cfprApComputeChassisDiscPolicyIntId,
       "cfprApComputeChassisDiscPolicyLinkAggregationPref": cfprApComputeChassisDiscPolicyLinkAggregationPref,
       "cfprApComputeChassisDiscPolicyName": cfprApComputeChassisDiscPolicyName,
       "cfprApComputeChassisDiscPolicyPolicyLevel": cfprApComputeChassisDiscPolicyPolicyLevel,
       "cfprApComputeChassisDiscPolicyPolicyOwner": cfprApComputeChassisDiscPolicyPolicyOwner,
       "cfprApComputeChassisDiscPolicyQualifier": cfprApComputeChassisDiscPolicyQualifier,
       "cfprApComputeChassisDiscPolicyRebalance": cfprApComputeChassisDiscPolicyRebalance,
       "cfprApComputeChassisQualTable": cfprApComputeChassisQualTable,
       "cfprApComputeChassisQualEntry": cfprApComputeChassisQualEntry,
       "cfprApComputeChassisQualInstanceId": cfprApComputeChassisQualInstanceId,
       "cfprApComputeChassisQualDn": cfprApComputeChassisQualDn,
       "cfprApComputeChassisQualRn": cfprApComputeChassisQualRn,
       "cfprApComputeChassisQualMaxId": cfprApComputeChassisQualMaxId,
       "cfprApComputeChassisQualMinId": cfprApComputeChassisQualMinId,
       "cfprApComputeDefaultsTable": cfprApComputeDefaultsTable,
       "cfprApComputeDefaultsEntry": cfprApComputeDefaultsEntry,
       "cfprApComputeDefaultsInstanceId": cfprApComputeDefaultsInstanceId,
       "cfprApComputeDefaultsDn": cfprApComputeDefaultsDn,
       "cfprApComputeDefaultsRn": cfprApComputeDefaultsRn,
       "cfprApComputeExtBoardTable": cfprApComputeExtBoardTable,
       "cfprApComputeExtBoardEntry": cfprApComputeExtBoardEntry,
       "cfprApComputeExtBoardInstanceId": cfprApComputeExtBoardInstanceId,
       "cfprApComputeExtBoardDn": cfprApComputeExtBoardDn,
       "cfprApComputeExtBoardRn": cfprApComputeExtBoardRn,
       "cfprApComputeExtBoardBoardAggregationRole": cfprApComputeExtBoardBoardAggregationRole,
       "cfprApComputeExtBoardChassisId": cfprApComputeExtBoardChassisId,
       "cfprApComputeExtBoardCmosVoltage": cfprApComputeExtBoardCmosVoltage,
       "cfprApComputeExtBoardConnPath": cfprApComputeExtBoardConnPath,
       "cfprApComputeExtBoardConnStatus": cfprApComputeExtBoardConnStatus,
       "cfprApComputeExtBoardFaultQualifier": cfprApComputeExtBoardFaultQualifier,
       "cfprApComputeExtBoardId": cfprApComputeExtBoardId,
       "cfprApComputeExtBoardLocationDn": cfprApComputeExtBoardLocationDn,
       "cfprApComputeExtBoardManagingInst": cfprApComputeExtBoardManagingInst,
       "cfprApComputeExtBoardModel": cfprApComputeExtBoardModel,
       "cfprApComputeExtBoardOperPower": cfprApComputeExtBoardOperPower,
       "cfprApComputeExtBoardOperQualifierReason": cfprApComputeExtBoardOperQualifierReason,
       "cfprApComputeExtBoardOperState": cfprApComputeExtBoardOperState,
       "cfprApComputeExtBoardOperability": cfprApComputeExtBoardOperability,
       "cfprApComputeExtBoardPerf": cfprApComputeExtBoardPerf,
       "cfprApComputeExtBoardPower": cfprApComputeExtBoardPower,
       "cfprApComputeExtBoardPowerUsage": cfprApComputeExtBoardPowerUsage,
       "cfprApComputeExtBoardPresence": cfprApComputeExtBoardPresence,
       "cfprApComputeExtBoardRevision": cfprApComputeExtBoardRevision,
       "cfprApComputeExtBoardSerial": cfprApComputeExtBoardSerial,
       "cfprApComputeExtBoardSlotId": cfprApComputeExtBoardSlotId,
       "cfprApComputeExtBoardThermal": cfprApComputeExtBoardThermal,
       "cfprApComputeExtBoardVendor": cfprApComputeExtBoardVendor,
       "cfprApComputeExtBoardVoltage": cfprApComputeExtBoardVoltage,
       "cfprApComputeFwSyncAckTable": cfprApComputeFwSyncAckTable,
       "cfprApComputeFwSyncAckEntry": cfprApComputeFwSyncAckEntry,
       "cfprApComputeFwSyncAckInstanceId": cfprApComputeFwSyncAckInstanceId,
       "cfprApComputeFwSyncAckDn": cfprApComputeFwSyncAckDn,
       "cfprApComputeFwSyncAckRn": cfprApComputeFwSyncAckRn,
       "cfprApComputeFwSyncAckAcked": cfprApComputeFwSyncAckAcked,
       "cfprApComputeFwSyncAckAckedBy": cfprApComputeFwSyncAckAckedBy,
       "cfprApComputeFwSyncAckAdminState": cfprApComputeFwSyncAckAdminState,
       "cfprApComputeFwSyncAckAutoDelete": cfprApComputeFwSyncAckAutoDelete,
       "cfprApComputeFwSyncAckChangeBy": cfprApComputeFwSyncAckChangeBy,
       "cfprApComputeFwSyncAckChangeDetails": cfprApComputeFwSyncAckChangeDetails,
       "cfprApComputeFwSyncAckChanges": cfprApComputeFwSyncAckChanges,
       "cfprApComputeFwSyncAckDescr": cfprApComputeFwSyncAckDescr,
       "cfprApComputeFwSyncAckDisr": cfprApComputeFwSyncAckDisr,
       "cfprApComputeFwSyncAckIgnoreCap": cfprApComputeFwSyncAckIgnoreCap,
       "cfprApComputeFwSyncAckIntId": cfprApComputeFwSyncAckIntId,
       "cfprApComputeFwSyncAckModified": cfprApComputeFwSyncAckModified,
       "cfprApComputeFwSyncAckName": cfprApComputeFwSyncAckName,
       "cfprApComputeFwSyncAckOperScheduler": cfprApComputeFwSyncAckOperScheduler,
       "cfprApComputeFwSyncAckOperState": cfprApComputeFwSyncAckOperState,
       "cfprApComputeFwSyncAckPolicyLevel": cfprApComputeFwSyncAckPolicyLevel,
       "cfprApComputeFwSyncAckPolicyOwner": cfprApComputeFwSyncAckPolicyOwner,
       "cfprApComputeFwSyncAckPrevOperState": cfprApComputeFwSyncAckPrevOperState,
       "cfprApComputeFwSyncAckScheduler": cfprApComputeFwSyncAckScheduler,
       "cfprApComputeHealthLedSensorAlarmTable": cfprApComputeHealthLedSensorAlarmTable,
       "cfprApComputeHealthLedSensorAlarmEntry": cfprApComputeHealthLedSensorAlarmEntry,
       "cfprApComputeHealthLedSensorAlarmInstanceId": cfprApComputeHealthLedSensorAlarmInstanceId,
       "cfprApComputeHealthLedSensorAlarmDn": cfprApComputeHealthLedSensorAlarmDn,
       "cfprApComputeHealthLedSensorAlarmRn": cfprApComputeHealthLedSensorAlarmRn,
       "cfprApComputeHealthLedSensorAlarmAlarmDesc": cfprApComputeHealthLedSensorAlarmAlarmDesc,
       "cfprApComputeHealthLedSensorAlarmAlarmSeverity": cfprApComputeHealthLedSensorAlarmAlarmSeverity,
       "cfprApComputeHealthLedSensorAlarmSensorId": cfprApComputeHealthLedSensorAlarmSensorId,
       "cfprApComputeHealthLedSensorAlarmSensorName": cfprApComputeHealthLedSensorAlarmSensorName,
       "cfprApComputeIOHubTable": cfprApComputeIOHubTable,
       "cfprApComputeIOHubEntry": cfprApComputeIOHubEntry,
       "cfprApComputeIOHubInstanceId": cfprApComputeIOHubInstanceId,
       "cfprApComputeIOHubDn": cfprApComputeIOHubDn,
       "cfprApComputeIOHubRn": cfprApComputeIOHubRn,
       "cfprApComputeIOHubId": cfprApComputeIOHubId,
       "cfprApComputeIOHubLocationDn": cfprApComputeIOHubLocationDn,
       "cfprApComputeIOHubModel": cfprApComputeIOHubModel,
       "cfprApComputeIOHubOperQualifierReason": cfprApComputeIOHubOperQualifierReason,
       "cfprApComputeIOHubOperState": cfprApComputeIOHubOperState,
       "cfprApComputeIOHubOperability": cfprApComputeIOHubOperability,
       "cfprApComputeIOHubPerf": cfprApComputeIOHubPerf,
       "cfprApComputeIOHubPower": cfprApComputeIOHubPower,
       "cfprApComputeIOHubPresence": cfprApComputeIOHubPresence,
       "cfprApComputeIOHubRevision": cfprApComputeIOHubRevision,
       "cfprApComputeIOHubSerial": cfprApComputeIOHubSerial,
       "cfprApComputeIOHubThermal": cfprApComputeIOHubThermal,
       "cfprApComputeIOHubVendor": cfprApComputeIOHubVendor,
       "cfprApComputeIOHubVoltage": cfprApComputeIOHubVoltage,
       "cfprApComputeIOHubEnvStatsTable": cfprApComputeIOHubEnvStatsTable,
       "cfprApComputeIOHubEnvStatsEntry": cfprApComputeIOHubEnvStatsEntry,
       "cfprApComputeIOHubEnvStatsInstanceId": cfprApComputeIOHubEnvStatsInstanceId,
       "cfprApComputeIOHubEnvStatsDn": cfprApComputeIOHubEnvStatsDn,
       "cfprApComputeIOHubEnvStatsRn": cfprApComputeIOHubEnvStatsRn,
       "cfprApComputeIOHubEnvStatsIntervals": cfprApComputeIOHubEnvStatsIntervals,
       "cfprApComputeIOHubEnvStatsSuspect": cfprApComputeIOHubEnvStatsSuspect,
       "cfprApComputeIOHubEnvStatsTemperature": cfprApComputeIOHubEnvStatsTemperature,
       "cfprApComputeIOHubEnvStatsTemperatureAvg": cfprApComputeIOHubEnvStatsTemperatureAvg,
       "cfprApComputeIOHubEnvStatsTemperatureMax": cfprApComputeIOHubEnvStatsTemperatureMax,
       "cfprApComputeIOHubEnvStatsTemperatureMin": cfprApComputeIOHubEnvStatsTemperatureMin,
       "cfprApComputeIOHubEnvStatsThresholded": cfprApComputeIOHubEnvStatsThresholded,
       "cfprApComputeIOHubEnvStatsTimeCollected": cfprApComputeIOHubEnvStatsTimeCollected,
       "cfprApComputeIOHubEnvStatsUpdate": cfprApComputeIOHubEnvStatsUpdate,
       "cfprApComputeIOHubEnvStatsHistTable": cfprApComputeIOHubEnvStatsHistTable,
       "cfprApComputeIOHubEnvStatsHistEntry": cfprApComputeIOHubEnvStatsHistEntry,
       "cfprApComputeIOHubEnvStatsHistInstanceId": cfprApComputeIOHubEnvStatsHistInstanceId,
       "cfprApComputeIOHubEnvStatsHistDn": cfprApComputeIOHubEnvStatsHistDn,
       "cfprApComputeIOHubEnvStatsHistRn": cfprApComputeIOHubEnvStatsHistRn,
       "cfprApComputeIOHubEnvStatsHistId": cfprApComputeIOHubEnvStatsHistId,
       "cfprApComputeIOHubEnvStatsHistMostRecent": cfprApComputeIOHubEnvStatsHistMostRecent,
       "cfprApComputeIOHubEnvStatsHistSuspect": cfprApComputeIOHubEnvStatsHistSuspect,
       "cfprApComputeIOHubEnvStatsHistTemperature": cfprApComputeIOHubEnvStatsHistTemperature,
       "cfprApComputeIOHubEnvStatsHistTemperatureAvg": cfprApComputeIOHubEnvStatsHistTemperatureAvg,
       "cfprApComputeIOHubEnvStatsHistTemperatureMax": cfprApComputeIOHubEnvStatsHistTemperatureMax,
       "cfprApComputeIOHubEnvStatsHistTemperatureMin": cfprApComputeIOHubEnvStatsHistTemperatureMin,
       "cfprApComputeIOHubEnvStatsHistThresholded": cfprApComputeIOHubEnvStatsHistThresholded,
       "cfprApComputeIOHubEnvStatsHistTimeCollected": cfprApComputeIOHubEnvStatsHistTimeCollected,
       "cfprApComputeMbPowerStatsTable": cfprApComputeMbPowerStatsTable,
       "cfprApComputeMbPowerStatsEntry": cfprApComputeMbPowerStatsEntry,
       "cfprApComputeMbPowerStatsInstanceId": cfprApComputeMbPowerStatsInstanceId,
       "cfprApComputeMbPowerStatsDn": cfprApComputeMbPowerStatsDn,
       "cfprApComputeMbPowerStatsRn": cfprApComputeMbPowerStatsRn,
       "cfprApComputeMbPowerStatsConsumedPower": cfprApComputeMbPowerStatsConsumedPower,
       "cfprApComputeMbPowerStatsConsumedPowerAvg": cfprApComputeMbPowerStatsConsumedPowerAvg,
       "cfprApComputeMbPowerStatsConsumedPowerMax": cfprApComputeMbPowerStatsConsumedPowerMax,
       "cfprApComputeMbPowerStatsConsumedPowerMin": cfprApComputeMbPowerStatsConsumedPowerMin,
       "cfprApComputeMbPowerStatsInputCurrent": cfprApComputeMbPowerStatsInputCurrent,
       "cfprApComputeMbPowerStatsInputCurrentAvg": cfprApComputeMbPowerStatsInputCurrentAvg,
       "cfprApComputeMbPowerStatsInputCurrentMax": cfprApComputeMbPowerStatsInputCurrentMax,
       "cfprApComputeMbPowerStatsInputCurrentMin": cfprApComputeMbPowerStatsInputCurrentMin,
       "cfprApComputeMbPowerStatsInputVoltage": cfprApComputeMbPowerStatsInputVoltage,
       "cfprApComputeMbPowerStatsInputVoltageAvg": cfprApComputeMbPowerStatsInputVoltageAvg,
       "cfprApComputeMbPowerStatsInputVoltageMax": cfprApComputeMbPowerStatsInputVoltageMax,
       "cfprApComputeMbPowerStatsInputVoltageMin": cfprApComputeMbPowerStatsInputVoltageMin,
       "cfprApComputeMbPowerStatsIntervals": cfprApComputeMbPowerStatsIntervals,
       "cfprApComputeMbPowerStatsSuspect": cfprApComputeMbPowerStatsSuspect,
       "cfprApComputeMbPowerStatsThresholded": cfprApComputeMbPowerStatsThresholded,
       "cfprApComputeMbPowerStatsTimeCollected": cfprApComputeMbPowerStatsTimeCollected,
       "cfprApComputeMbPowerStatsUpdate": cfprApComputeMbPowerStatsUpdate,
       "cfprApComputeMbPowerStatsHistTable": cfprApComputeMbPowerStatsHistTable,
       "cfprApComputeMbPowerStatsHistEntry": cfprApComputeMbPowerStatsHistEntry,
       "cfprApComputeMbPowerStatsHistInstanceId": cfprApComputeMbPowerStatsHistInstanceId,
       "cfprApComputeMbPowerStatsHistDn": cfprApComputeMbPowerStatsHistDn,
       "cfprApComputeMbPowerStatsHistRn": cfprApComputeMbPowerStatsHistRn,
       "cfprApComputeMbPowerStatsHistConsumedPower": cfprApComputeMbPowerStatsHistConsumedPower,
       "cfprApComputeMbPowerStatsHistConsumedPowerAvg": cfprApComputeMbPowerStatsHistConsumedPowerAvg,
       "cfprApComputeMbPowerStatsHistConsumedPowerMax": cfprApComputeMbPowerStatsHistConsumedPowerMax,
       "cfprApComputeMbPowerStatsHistConsumedPowerMin": cfprApComputeMbPowerStatsHistConsumedPowerMin,
       "cfprApComputeMbPowerStatsHistId": cfprApComputeMbPowerStatsHistId,
       "cfprApComputeMbPowerStatsHistInputCurrent": cfprApComputeMbPowerStatsHistInputCurrent,
       "cfprApComputeMbPowerStatsHistInputCurrentAvg": cfprApComputeMbPowerStatsHistInputCurrentAvg,
       "cfprApComputeMbPowerStatsHistInputCurrentMax": cfprApComputeMbPowerStatsHistInputCurrentMax,
       "cfprApComputeMbPowerStatsHistInputCurrentMin": cfprApComputeMbPowerStatsHistInputCurrentMin,
       "cfprApComputeMbPowerStatsHistInputVoltage": cfprApComputeMbPowerStatsHistInputVoltage,
       "cfprApComputeMbPowerStatsHistInputVoltageAvg": cfprApComputeMbPowerStatsHistInputVoltageAvg,
       "cfprApComputeMbPowerStatsHistInputVoltageMax": cfprApComputeMbPowerStatsHistInputVoltageMax,
       "cfprApComputeMbPowerStatsHistInputVoltageMin": cfprApComputeMbPowerStatsHistInputVoltageMin,
       "cfprApComputeMbPowerStatsHistMostRecent": cfprApComputeMbPowerStatsHistMostRecent,
       "cfprApComputeMbPowerStatsHistSuspect": cfprApComputeMbPowerStatsHistSuspect,
       "cfprApComputeMbPowerStatsHistThresholded": cfprApComputeMbPowerStatsHistThresholded,
       "cfprApComputeMbPowerStatsHistTimeCollected": cfprApComputeMbPowerStatsHistTimeCollected,
       "cfprApComputeMbTempStatsTable": cfprApComputeMbTempStatsTable,
       "cfprApComputeMbTempStatsEntry": cfprApComputeMbTempStatsEntry,
       "cfprApComputeMbTempStatsInstanceId": cfprApComputeMbTempStatsInstanceId,
       "cfprApComputeMbTempStatsDn": cfprApComputeMbTempStatsDn,
       "cfprApComputeMbTempStatsRn": cfprApComputeMbTempStatsRn,
       "cfprApComputeMbTempStatsFmTempSenIo": cfprApComputeMbTempStatsFmTempSenIo,
       "cfprApComputeMbTempStatsFmTempSenIoAvg": cfprApComputeMbTempStatsFmTempSenIoAvg,
       "cfprApComputeMbTempStatsFmTempSenIoMax": cfprApComputeMbTempStatsFmTempSenIoMax,
       "cfprApComputeMbTempStatsFmTempSenIoMin": cfprApComputeMbTempStatsFmTempSenIoMin,
       "cfprApComputeMbTempStatsFmTempSenRear": cfprApComputeMbTempStatsFmTempSenRear,
       "cfprApComputeMbTempStatsFmTempSenRearAvg": cfprApComputeMbTempStatsFmTempSenRearAvg,
       "cfprApComputeMbTempStatsFmTempSenRearL": cfprApComputeMbTempStatsFmTempSenRearL,
       "cfprApComputeMbTempStatsFmTempSenRearLAvg": cfprApComputeMbTempStatsFmTempSenRearLAvg,
       "cfprApComputeMbTempStatsFmTempSenRearLMax": cfprApComputeMbTempStatsFmTempSenRearLMax,
       "cfprApComputeMbTempStatsFmTempSenRearLMin": cfprApComputeMbTempStatsFmTempSenRearLMin,
       "cfprApComputeMbTempStatsFmTempSenRearMax": cfprApComputeMbTempStatsFmTempSenRearMax,
       "cfprApComputeMbTempStatsFmTempSenRearMin": cfprApComputeMbTempStatsFmTempSenRearMin,
       "cfprApComputeMbTempStatsFmTempSenRearR": cfprApComputeMbTempStatsFmTempSenRearR,
       "cfprApComputeMbTempStatsFmTempSenRearRAvg": cfprApComputeMbTempStatsFmTempSenRearRAvg,
       "cfprApComputeMbTempStatsFmTempSenRearRMax": cfprApComputeMbTempStatsFmTempSenRearRMax,
       "cfprApComputeMbTempStatsFmTempSenRearRMin": cfprApComputeMbTempStatsFmTempSenRearRMin,
       "cfprApComputeMbTempStatsIntervals": cfprApComputeMbTempStatsIntervals,
       "cfprApComputeMbTempStatsSuspect": cfprApComputeMbTempStatsSuspect,
       "cfprApComputeMbTempStatsThresholded": cfprApComputeMbTempStatsThresholded,
       "cfprApComputeMbTempStatsTimeCollected": cfprApComputeMbTempStatsTimeCollected,
       "cfprApComputeMbTempStatsUpdate": cfprApComputeMbTempStatsUpdate,
       "cfprApComputeMbTempStatsHistTable": cfprApComputeMbTempStatsHistTable,
       "cfprApComputeMbTempStatsHistEntry": cfprApComputeMbTempStatsHistEntry,
       "cfprApComputeMbTempStatsHistInstanceId": cfprApComputeMbTempStatsHistInstanceId,
       "cfprApComputeMbTempStatsHistDn": cfprApComputeMbTempStatsHistDn,
       "cfprApComputeMbTempStatsHistRn": cfprApComputeMbTempStatsHistRn,
       "cfprApComputeMbTempStatsHistFmTempSenIo": cfprApComputeMbTempStatsHistFmTempSenIo,
       "cfprApComputeMbTempStatsHistFmTempSenIoAvg": cfprApComputeMbTempStatsHistFmTempSenIoAvg,
       "cfprApComputeMbTempStatsHistFmTempSenIoMax": cfprApComputeMbTempStatsHistFmTempSenIoMax,
       "cfprApComputeMbTempStatsHistFmTempSenIoMin": cfprApComputeMbTempStatsHistFmTempSenIoMin,
       "cfprApComputeMbTempStatsHistFmTempSenRear": cfprApComputeMbTempStatsHistFmTempSenRear,
       "cfprApComputeMbTempStatsHistFmTempSenRearAvg": cfprApComputeMbTempStatsHistFmTempSenRearAvg,
       "cfprApComputeMbTempStatsHistFmTempSenRearL": cfprApComputeMbTempStatsHistFmTempSenRearL,
       "cfprApComputeMbTempStatsHistFmTempSenRearLAvg": cfprApComputeMbTempStatsHistFmTempSenRearLAvg,
       "cfprApComputeMbTempStatsHistFmTempSenRearLMax": cfprApComputeMbTempStatsHistFmTempSenRearLMax,
       "cfprApComputeMbTempStatsHistFmTempSenRearLMin": cfprApComputeMbTempStatsHistFmTempSenRearLMin,
       "cfprApComputeMbTempStatsHistFmTempSenRearMax": cfprApComputeMbTempStatsHistFmTempSenRearMax,
       "cfprApComputeMbTempStatsHistFmTempSenRearMin": cfprApComputeMbTempStatsHistFmTempSenRearMin,
       "cfprApComputeMbTempStatsHistFmTempSenRearR": cfprApComputeMbTempStatsHistFmTempSenRearR,
       "cfprApComputeMbTempStatsHistFmTempSenRearRAvg": cfprApComputeMbTempStatsHistFmTempSenRearRAvg,
       "cfprApComputeMbTempStatsHistFmTempSenRearRMax": cfprApComputeMbTempStatsHistFmTempSenRearRMax,
       "cfprApComputeMbTempStatsHistFmTempSenRearRMin": cfprApComputeMbTempStatsHistFmTempSenRearRMin,
       "cfprApComputeMbTempStatsHistId": cfprApComputeMbTempStatsHistId,
       "cfprApComputeMbTempStatsHistMostRecent": cfprApComputeMbTempStatsHistMostRecent,
       "cfprApComputeMbTempStatsHistSuspect": cfprApComputeMbTempStatsHistSuspect,
       "cfprApComputeMbTempStatsHistThresholded": cfprApComputeMbTempStatsHistThresholded,
       "cfprApComputeMbTempStatsHistTimeCollected": cfprApComputeMbTempStatsHistTimeCollected,
       "cfprApComputeMemoryConfigPolicyTable": cfprApComputeMemoryConfigPolicyTable,
       "cfprApComputeMemoryConfigPolicyEntry": cfprApComputeMemoryConfigPolicyEntry,
       "cfprApComputeMemoryConfigPolicyInstanceId": cfprApComputeMemoryConfigPolicyInstanceId,
       "cfprApComputeMemoryConfigPolicyDn": cfprApComputeMemoryConfigPolicyDn,
       "cfprApComputeMemoryConfigPolicyRn": cfprApComputeMemoryConfigPolicyRn,
       "cfprApComputeMemoryConfigPolicyBlackListing": cfprApComputeMemoryConfigPolicyBlackListing,
       "cfprApComputeMemoryConfigPolicyDescr": cfprApComputeMemoryConfigPolicyDescr,
       "cfprApComputeMemoryConfigPolicyIntId": cfprApComputeMemoryConfigPolicyIntId,
       "cfprApComputeMemoryConfigPolicyName": cfprApComputeMemoryConfigPolicyName,
       "cfprApComputeMemoryConfigPolicyPolicyLevel": cfprApComputeMemoryConfigPolicyPolicyLevel,
       "cfprApComputeMemoryConfigPolicyPolicyOwner": cfprApComputeMemoryConfigPolicyPolicyOwner,
       "cfprApComputeMemoryConfigurationTable": cfprApComputeMemoryConfigurationTable,
       "cfprApComputeMemoryConfigurationEntry": cfprApComputeMemoryConfigurationEntry,
       "cfprApComputeMemoryConfigurationInstanceId": cfprApComputeMemoryConfigurationInstanceId,
       "cfprApComputeMemoryConfigurationDn": cfprApComputeMemoryConfigurationDn,
       "cfprApComputeMemoryConfigurationRn": cfprApComputeMemoryConfigurationRn,
       "cfprApComputeMemoryConfigurationAdminMemoryState": cfprApComputeMemoryConfigurationAdminMemoryState,
       "cfprApComputeMemoryConfigurationBlackListing": cfprApComputeMemoryConfigurationBlackListing,
       "cfprApComputeMemoryUnitConstraintDefTable": cfprApComputeMemoryUnitConstraintDefTable,
       "cfprApComputeMemoryUnitConstraintDefEntry": cfprApComputeMemoryUnitConstraintDefEntry,
       "cfprApComputeMemoryUnitConstraintDefInstanceId": cfprApComputeMemoryUnitConstraintDefInstanceId,
       "cfprApComputeMemoryUnitConstraintDefDn": cfprApComputeMemoryUnitConstraintDefDn,
       "cfprApComputeMemoryUnitConstraintDefRn": cfprApComputeMemoryUnitConstraintDefRn,
       "cfprApComputeMemoryUnitConstraintDefDescr": cfprApComputeMemoryUnitConstraintDefDescr,
       "cfprApComputeMemoryUnitConstraintDefIntId": cfprApComputeMemoryUnitConstraintDefIntId,
       "cfprApComputeMemoryUnitConstraintDefName": cfprApComputeMemoryUnitConstraintDefName,
       "cfprApComputeMemoryUnitConstraintDefPolicyLevel": cfprApComputeMemoryUnitConstraintDefPolicyLevel,
       "cfprApComputeMemoryUnitConstraintDefPolicyOwner": cfprApComputeMemoryUnitConstraintDefPolicyOwner,
       "cfprApComputeMemoryUnitConstraintDefRevisionModifier": cfprApComputeMemoryUnitConstraintDefRevisionModifier,
       "cfprApComputeMemoryUnitConstraintDefType": cfprApComputeMemoryUnitConstraintDefType,
       "cfprApComputeNpuTable": cfprApComputeNpuTable,
       "cfprApComputeNpuEntry": cfprApComputeNpuEntry,
       "cfprApComputeNpuInstanceId": cfprApComputeNpuInstanceId,
       "cfprApComputeNpuDn": cfprApComputeNpuDn,
       "cfprApComputeNpuRn": cfprApComputeNpuRn,
       "cfprApComputeNpuId": cfprApComputeNpuId,
       "cfprApComputeNpuLocationDn": cfprApComputeNpuLocationDn,
       "cfprApComputeNpuModel": cfprApComputeNpuModel,
       "cfprApComputeNpuOperQualifierReason": cfprApComputeNpuOperQualifierReason,
       "cfprApComputeNpuOperState": cfprApComputeNpuOperState,
       "cfprApComputeNpuOperability": cfprApComputeNpuOperability,
       "cfprApComputeNpuPerf": cfprApComputeNpuPerf,
       "cfprApComputeNpuPower": cfprApComputeNpuPower,
       "cfprApComputeNpuPresence": cfprApComputeNpuPresence,
       "cfprApComputeNpuRevision": cfprApComputeNpuRevision,
       "cfprApComputeNpuSerial": cfprApComputeNpuSerial,
       "cfprApComputeNpuThermal": cfprApComputeNpuThermal,
       "cfprApComputeNpuVendor": cfprApComputeNpuVendor,
       "cfprApComputeNpuVoltage": cfprApComputeNpuVoltage,
       "cfprApComputePCIeFatalCompletionStatsTable": cfprApComputePCIeFatalCompletionStatsTable,
       "cfprApComputePCIeFatalCompletionStatsEntry": cfprApComputePCIeFatalCompletionStatsEntry,
       "cfprApComputePCIeFatalCompletionStatsInstanceId": cfprApComputePCIeFatalCompletionStatsInstanceId,
       "cfprApComputePCIeFatalCompletionStatsDn": cfprApComputePCIeFatalCompletionStatsDn,
       "cfprApComputePCIeFatalCompletionStatsRn": cfprApComputePCIeFatalCompletionStatsRn,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors": cfprApComputePCIeFatalCompletionStatsAbortErrors,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors15Min": cfprApComputePCIeFatalCompletionStatsAbortErrors15Min,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors15MinH": cfprApComputePCIeFatalCompletionStatsAbortErrors15MinH,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors1Day": cfprApComputePCIeFatalCompletionStatsAbortErrors1Day,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors1DayH": cfprApComputePCIeFatalCompletionStatsAbortErrors1DayH,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors1Hour": cfprApComputePCIeFatalCompletionStatsAbortErrors1Hour,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors1HourH": cfprApComputePCIeFatalCompletionStatsAbortErrors1HourH,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors1Week": cfprApComputePCIeFatalCompletionStatsAbortErrors1Week,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH": cfprApComputePCIeFatalCompletionStatsAbortErrors1WeekH,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks": cfprApComputePCIeFatalCompletionStatsAbortErrors2Weeks,
       "cfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH": cfprApComputePCIeFatalCompletionStatsAbortErrors2WeeksH,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors": cfprApComputePCIeFatalCompletionStatsTimeoutErrors,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min": cfprApComputePCIeFatalCompletionStatsTimeoutErrors15Min,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH": cfprApComputePCIeFatalCompletionStatsTimeoutErrors15MinH,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day": cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Day,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH": cfprApComputePCIeFatalCompletionStatsTimeoutErrors1DayH,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour": cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Hour,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH": cfprApComputePCIeFatalCompletionStatsTimeoutErrors1HourH,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week": cfprApComputePCIeFatalCompletionStatsTimeoutErrors1Week,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH": cfprApComputePCIeFatalCompletionStatsTimeoutErrors1WeekH,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks": cfprApComputePCIeFatalCompletionStatsTimeoutErrors2Weeks,
       "cfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH": cfprApComputePCIeFatalCompletionStatsTimeoutErrors2WeeksH,
       "cfprApComputePCIeFatalCompletionStatsIntervals": cfprApComputePCIeFatalCompletionStatsIntervals,
       "cfprApComputePCIeFatalCompletionStatsSuspect": cfprApComputePCIeFatalCompletionStatsSuspect,
       "cfprApComputePCIeFatalCompletionStatsThresholded": cfprApComputePCIeFatalCompletionStatsThresholded,
       "cfprApComputePCIeFatalCompletionStatsTimeCollected": cfprApComputePCIeFatalCompletionStatsTimeCollected,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15Min,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors15MinH,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Day,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1DayH,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Hour,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1HourH,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1Week,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors1WeekH,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2Weeks,
       "cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH": cfprApComputePCIeFatalCompletionStatsUnexpectedErrors2WeeksH,
       "cfprApComputePCIeFatalCompletionStatsUpdate": cfprApComputePCIeFatalCompletionStatsUpdate,
       "cfprApComputePCIeFatalProtocolStatsTable": cfprApComputePCIeFatalProtocolStatsTable,
       "cfprApComputePCIeFatalProtocolStatsEntry": cfprApComputePCIeFatalProtocolStatsEntry,
       "cfprApComputePCIeFatalProtocolStatsInstanceId": cfprApComputePCIeFatalProtocolStatsInstanceId,
       "cfprApComputePCIeFatalProtocolStatsDn": cfprApComputePCIeFatalProtocolStatsDn,
       "cfprApComputePCIeFatalProtocolStatsRn": cfprApComputePCIeFatalProtocolStatsRn,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors": cfprApComputePCIeFatalProtocolStatsDllpErrors,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors15Min": cfprApComputePCIeFatalProtocolStatsDllpErrors15Min,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors15MinH": cfprApComputePCIeFatalProtocolStatsDllpErrors15MinH,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors1Day": cfprApComputePCIeFatalProtocolStatsDllpErrors1Day,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors1DayH": cfprApComputePCIeFatalProtocolStatsDllpErrors1DayH,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors1Hour": cfprApComputePCIeFatalProtocolStatsDllpErrors1Hour,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors1HourH": cfprApComputePCIeFatalProtocolStatsDllpErrors1HourH,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors1Week": cfprApComputePCIeFatalProtocolStatsDllpErrors1Week,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH": cfprApComputePCIeFatalProtocolStatsDllpErrors1WeekH,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks": cfprApComputePCIeFatalProtocolStatsDllpErrors2Weeks,
       "cfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH": cfprApComputePCIeFatalProtocolStatsDllpErrors2WeeksH,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors": cfprApComputePCIeFatalProtocolStatsFlowControlErrors,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min": cfprApComputePCIeFatalProtocolStatsFlowControlErrors15Min,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH": cfprApComputePCIeFatalProtocolStatsFlowControlErrors15MinH,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day": cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Day,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH": cfprApComputePCIeFatalProtocolStatsFlowControlErrors1DayH,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour": cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Hour,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH": cfprApComputePCIeFatalProtocolStatsFlowControlErrors1HourH,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week": cfprApComputePCIeFatalProtocolStatsFlowControlErrors1Week,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH": cfprApComputePCIeFatalProtocolStatsFlowControlErrors1WeekH,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks": cfprApComputePCIeFatalProtocolStatsFlowControlErrors2Weeks,
       "cfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH": cfprApComputePCIeFatalProtocolStatsFlowControlErrors2WeeksH,
       "cfprApComputePCIeFatalProtocolStatsIntervals": cfprApComputePCIeFatalProtocolStatsIntervals,
       "cfprApComputePCIeFatalProtocolStatsSuspect": cfprApComputePCIeFatalProtocolStatsSuspect,
       "cfprApComputePCIeFatalProtocolStatsThresholded": cfprApComputePCIeFatalProtocolStatsThresholded,
       "cfprApComputePCIeFatalProtocolStatsTimeCollected": cfprApComputePCIeFatalProtocolStatsTimeCollected,
       "cfprApComputePCIeFatalProtocolStatsUpdate": cfprApComputePCIeFatalProtocolStatsUpdate,
       "cfprApComputePCIeFatalReceiveStatsTable": cfprApComputePCIeFatalReceiveStatsTable,
       "cfprApComputePCIeFatalReceiveStatsEntry": cfprApComputePCIeFatalReceiveStatsEntry,
       "cfprApComputePCIeFatalReceiveStatsInstanceId": cfprApComputePCIeFatalReceiveStatsInstanceId,
       "cfprApComputePCIeFatalReceiveStatsDn": cfprApComputePCIeFatalReceiveStatsDn,
       "cfprApComputePCIeFatalReceiveStatsRn": cfprApComputePCIeFatalReceiveStatsRn,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15Min,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors15MinH,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Day,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1DayH,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Hour,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1HourH,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1Week,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors1WeekH,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2Weeks,
       "cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH": cfprApComputePCIeFatalReceiveStatsBufferOverflowErrors2WeeksH,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors": cfprApComputePCIeFatalReceiveStatsErrFatalErrors,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min": cfprApComputePCIeFatalReceiveStatsErrFatalErrors15Min,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH": cfprApComputePCIeFatalReceiveStatsErrFatalErrors15MinH,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day": cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Day,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH": cfprApComputePCIeFatalReceiveStatsErrFatalErrors1DayH,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour": cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Hour,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH": cfprApComputePCIeFatalReceiveStatsErrFatalErrors1HourH,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week": cfprApComputePCIeFatalReceiveStatsErrFatalErrors1Week,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH": cfprApComputePCIeFatalReceiveStatsErrFatalErrors1WeekH,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks": cfprApComputePCIeFatalReceiveStatsErrFatalErrors2Weeks,
       "cfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH": cfprApComputePCIeFatalReceiveStatsErrFatalErrors2WeeksH,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15Min,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors15MinH,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Day,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1DayH,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Hour,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1HourH,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1Week,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors1WeekH,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2Weeks,
       "cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH": cfprApComputePCIeFatalReceiveStatsErrNonFatalErrors2WeeksH,
       "cfprApComputePCIeFatalReceiveStatsIntervals": cfprApComputePCIeFatalReceiveStatsIntervals,
       "cfprApComputePCIeFatalReceiveStatsSuspect": cfprApComputePCIeFatalReceiveStatsSuspect,
       "cfprApComputePCIeFatalReceiveStatsThresholded": cfprApComputePCIeFatalReceiveStatsThresholded,
       "cfprApComputePCIeFatalReceiveStatsTimeCollected": cfprApComputePCIeFatalReceiveStatsTimeCollected,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15Min,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors15MinH,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Day,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1DayH,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Hour,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1HourH,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1Week,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors1WeekH,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2Weeks,
       "cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH": cfprApComputePCIeFatalReceiveStatsUnsupportedRequestErrors2WeeksH,
       "cfprApComputePCIeFatalReceiveStatsUpdate": cfprApComputePCIeFatalReceiveStatsUpdate,
       "cfprApComputePCIeFatalStatsTable": cfprApComputePCIeFatalStatsTable,
       "cfprApComputePCIeFatalStatsEntry": cfprApComputePCIeFatalStatsEntry,
       "cfprApComputePCIeFatalStatsInstanceId": cfprApComputePCIeFatalStatsInstanceId,
       "cfprApComputePCIeFatalStatsDn": cfprApComputePCIeFatalStatsDn,
       "cfprApComputePCIeFatalStatsRn": cfprApComputePCIeFatalStatsRn,
       "cfprApComputePCIeFatalStatsAcsViolationErrors": cfprApComputePCIeFatalStatsAcsViolationErrors,
       "cfprApComputePCIeFatalStatsAcsViolationErrors15Min": cfprApComputePCIeFatalStatsAcsViolationErrors15Min,
       "cfprApComputePCIeFatalStatsAcsViolationErrors15MinH": cfprApComputePCIeFatalStatsAcsViolationErrors15MinH,
       "cfprApComputePCIeFatalStatsAcsViolationErrors1Day": cfprApComputePCIeFatalStatsAcsViolationErrors1Day,
       "cfprApComputePCIeFatalStatsAcsViolationErrors1DayH": cfprApComputePCIeFatalStatsAcsViolationErrors1DayH,
       "cfprApComputePCIeFatalStatsAcsViolationErrors1Hour": cfprApComputePCIeFatalStatsAcsViolationErrors1Hour,
       "cfprApComputePCIeFatalStatsAcsViolationErrors1HourH": cfprApComputePCIeFatalStatsAcsViolationErrors1HourH,
       "cfprApComputePCIeFatalStatsAcsViolationErrors1Week": cfprApComputePCIeFatalStatsAcsViolationErrors1Week,
       "cfprApComputePCIeFatalStatsAcsViolationErrors1WeekH": cfprApComputePCIeFatalStatsAcsViolationErrors1WeekH,
       "cfprApComputePCIeFatalStatsAcsViolationErrors2Weeks": cfprApComputePCIeFatalStatsAcsViolationErrors2Weeks,
       "cfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH": cfprApComputePCIeFatalStatsAcsViolationErrors2WeeksH,
       "cfprApComputePCIeFatalStatsIntervals": cfprApComputePCIeFatalStatsIntervals,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors": cfprApComputePCIeFatalStatsMalformedTLPErrors,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors15Min": cfprApComputePCIeFatalStatsMalformedTLPErrors15Min,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors15MinH": cfprApComputePCIeFatalStatsMalformedTLPErrors15MinH,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors1Day": cfprApComputePCIeFatalStatsMalformedTLPErrors1Day,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors1DayH": cfprApComputePCIeFatalStatsMalformedTLPErrors1DayH,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors1Hour": cfprApComputePCIeFatalStatsMalformedTLPErrors1Hour,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors1HourH": cfprApComputePCIeFatalStatsMalformedTLPErrors1HourH,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors1Week": cfprApComputePCIeFatalStatsMalformedTLPErrors1Week,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH": cfprApComputePCIeFatalStatsMalformedTLPErrors1WeekH,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks": cfprApComputePCIeFatalStatsMalformedTLPErrors2Weeks,
       "cfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH": cfprApComputePCIeFatalStatsMalformedTLPErrors2WeeksH,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors": cfprApComputePCIeFatalStatsPoisonedTLPErrors,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors15Min": cfprApComputePCIeFatalStatsPoisonedTLPErrors15Min,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH": cfprApComputePCIeFatalStatsPoisonedTLPErrors15MinH,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors1Day": cfprApComputePCIeFatalStatsPoisonedTLPErrors1Day,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH": cfprApComputePCIeFatalStatsPoisonedTLPErrors1DayH,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour": cfprApComputePCIeFatalStatsPoisonedTLPErrors1Hour,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH": cfprApComputePCIeFatalStatsPoisonedTLPErrors1HourH,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors1Week": cfprApComputePCIeFatalStatsPoisonedTLPErrors1Week,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH": cfprApComputePCIeFatalStatsPoisonedTLPErrors1WeekH,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks": cfprApComputePCIeFatalStatsPoisonedTLPErrors2Weeks,
       "cfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH": cfprApComputePCIeFatalStatsPoisonedTLPErrors2WeeksH,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15Min,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors15MinH,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Day,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1DayH,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Hour,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1HourH,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1Week,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors1WeekH,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2Weeks,
       "cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH": cfprApComputePCIeFatalStatsSurpriseLinkDownErrors2WeeksH,
       "cfprApComputePCIeFatalStatsSuspect": cfprApComputePCIeFatalStatsSuspect,
       "cfprApComputePCIeFatalStatsThresholded": cfprApComputePCIeFatalStatsThresholded,
       "cfprApComputePCIeFatalStatsTimeCollected": cfprApComputePCIeFatalStatsTimeCollected,
       "cfprApComputePCIeFatalStatsUpdate": cfprApComputePCIeFatalStatsUpdate,
       "cfprApComputePciCapTable": cfprApComputePciCapTable,
       "cfprApComputePciCapEntry": cfprApComputePciCapEntry,
       "cfprApComputePciCapInstanceId": cfprApComputePciCapInstanceId,
       "cfprApComputePciCapDn": cfprApComputePciCapDn,
       "cfprApComputePciCapRn": cfprApComputePciCapRn,
       "cfprApComputePciCapMaxBusIdPerSlot": cfprApComputePciCapMaxBusIdPerSlot,
       "cfprApComputePciCapNumOfPhysSlots": cfprApComputePciCapNumOfPhysSlots,
       "cfprApComputePciCapOrder": cfprApComputePciCapOrder,
       "cfprApComputePciCapStartsWith": cfprApComputePciCapStartsWith,
       "cfprApComputePciSlotScanDefTable": cfprApComputePciSlotScanDefTable,
       "cfprApComputePciSlotScanDefEntry": cfprApComputePciSlotScanDefEntry,
       "cfprApComputePciSlotScanDefInstanceId": cfprApComputePciSlotScanDefInstanceId,
       "cfprApComputePciSlotScanDefDn": cfprApComputePciSlotScanDefDn,
       "cfprApComputePciSlotScanDefRn": cfprApComputePciSlotScanDefRn,
       "cfprApComputePciSlotScanDefDescr": cfprApComputePciSlotScanDefDescr,
       "cfprApComputePciSlotScanDefIntId": cfprApComputePciSlotScanDefIntId,
       "cfprApComputePciSlotScanDefName": cfprApComputePciSlotScanDefName,
       "cfprApComputePciSlotScanDefPolicyLevel": cfprApComputePciSlotScanDefPolicyLevel,
       "cfprApComputePciSlotScanDefPolicyOwner": cfprApComputePciSlotScanDefPolicyOwner,
       "cfprApComputePciSlotScanDefScanOrder": cfprApComputePciSlotScanDefScanOrder,
       "cfprApComputePciSlotScanDefSlotId": cfprApComputePciSlotScanDefSlotId,
       "cfprApComputePhysicalAssocCtxTable": cfprApComputePhysicalAssocCtxTable,
       "cfprApComputePhysicalAssocCtxEntry": cfprApComputePhysicalAssocCtxEntry,
       "cfprApComputePhysicalAssocCtxInstanceId": cfprApComputePhysicalAssocCtxInstanceId,
       "cfprApComputePhysicalAssocCtxDn": cfprApComputePhysicalAssocCtxDn,
       "cfprApComputePhysicalAssocCtxRn": cfprApComputePhysicalAssocCtxRn,
       "cfprApComputePhysicalAssocCtxFruCapDn": cfprApComputePhysicalAssocCtxFruCapDn,
       "cfprApComputePhysicalFsmTable": cfprApComputePhysicalFsmTable,
       "cfprApComputePhysicalFsmEntry": cfprApComputePhysicalFsmEntry,
       "cfprApComputePhysicalFsmInstanceId": cfprApComputePhysicalFsmInstanceId,
       "cfprApComputePhysicalFsmDn": cfprApComputePhysicalFsmDn,
       "cfprApComputePhysicalFsmRn": cfprApComputePhysicalFsmRn,
       "cfprApComputePhysicalFsmCompletionTime": cfprApComputePhysicalFsmCompletionTime,
       "cfprApComputePhysicalFsmCurrentFsm": cfprApComputePhysicalFsmCurrentFsm,
       "cfprApComputePhysicalFsmDescr": cfprApComputePhysicalFsmDescr,
       "cfprApComputePhysicalFsmFsmStatus": cfprApComputePhysicalFsmFsmStatus,
       "cfprApComputePhysicalFsmProgress": cfprApComputePhysicalFsmProgress,
       "cfprApComputePhysicalFsmRmtErrCode": cfprApComputePhysicalFsmRmtErrCode,
       "cfprApComputePhysicalFsmRmtErrDescr": cfprApComputePhysicalFsmRmtErrDescr,
       "cfprApComputePhysicalFsmRmtRslt": cfprApComputePhysicalFsmRmtRslt,
       "cfprApComputePhysicalFsmStageTable": cfprApComputePhysicalFsmStageTable,
       "cfprApComputePhysicalFsmStageEntry": cfprApComputePhysicalFsmStageEntry,
       "cfprApComputePhysicalFsmStageInstanceId": cfprApComputePhysicalFsmStageInstanceId,
       "cfprApComputePhysicalFsmStageDn": cfprApComputePhysicalFsmStageDn,
       "cfprApComputePhysicalFsmStageRn": cfprApComputePhysicalFsmStageRn,
       "cfprApComputePhysicalFsmStageDescr": cfprApComputePhysicalFsmStageDescr,
       "cfprApComputePhysicalFsmStageLastUpdateTime": cfprApComputePhysicalFsmStageLastUpdateTime,
       "cfprApComputePhysicalFsmStageName": cfprApComputePhysicalFsmStageName,
       "cfprApComputePhysicalFsmStageOrder": cfprApComputePhysicalFsmStageOrder,
       "cfprApComputePhysicalFsmStageRetry": cfprApComputePhysicalFsmStageRetry,
       "cfprApComputePhysicalFsmStageStageStatus": cfprApComputePhysicalFsmStageStageStatus,
       "cfprApComputePhysicalFsmTaskTable": cfprApComputePhysicalFsmTaskTable,
       "cfprApComputePhysicalFsmTaskEntry": cfprApComputePhysicalFsmTaskEntry,
       "cfprApComputePhysicalFsmTaskInstanceId": cfprApComputePhysicalFsmTaskInstanceId,
       "cfprApComputePhysicalFsmTaskDn": cfprApComputePhysicalFsmTaskDn,
       "cfprApComputePhysicalFsmTaskRn": cfprApComputePhysicalFsmTaskRn,
       "cfprApComputePhysicalFsmTaskCompletion": cfprApComputePhysicalFsmTaskCompletion,
       "cfprApComputePhysicalFsmTaskFlags": cfprApComputePhysicalFsmTaskFlags,
       "cfprApComputePhysicalFsmTaskItem": cfprApComputePhysicalFsmTaskItem,
       "cfprApComputePhysicalFsmTaskSeqId": cfprApComputePhysicalFsmTaskSeqId,
       "cfprApComputePhysicalQualTable": cfprApComputePhysicalQualTable,
       "cfprApComputePhysicalQualEntry": cfprApComputePhysicalQualEntry,
       "cfprApComputePhysicalQualInstanceId": cfprApComputePhysicalQualInstanceId,
       "cfprApComputePhysicalQualDn": cfprApComputePhysicalQualDn,
       "cfprApComputePhysicalQualRn": cfprApComputePhysicalQualRn,
       "cfprApComputePhysicalQualModel": cfprApComputePhysicalQualModel,
       "cfprApComputePlatformTable": cfprApComputePlatformTable,
       "cfprApComputePlatformEntry": cfprApComputePlatformEntry,
       "cfprApComputePlatformInstanceId": cfprApComputePlatformInstanceId,
       "cfprApComputePlatformDn": cfprApComputePlatformDn,
       "cfprApComputePlatformRn": cfprApComputePlatformRn,
       "cfprApComputePlatformModel": cfprApComputePlatformModel,
       "cfprApComputePlatformProductName": cfprApComputePlatformProductName,
       "cfprApComputePlatformRevision": cfprApComputePlatformRevision,
       "cfprApComputePlatformVendor": cfprApComputePlatformVendor,
       "cfprApComputePnuOSImageTable": cfprApComputePnuOSImageTable,
       "cfprApComputePnuOSImageEntry": cfprApComputePnuOSImageEntry,
       "cfprApComputePnuOSImageInstanceId": cfprApComputePnuOSImageInstanceId,
       "cfprApComputePnuOSImageDn": cfprApComputePnuOSImageDn,
       "cfprApComputePnuOSImageRn": cfprApComputePnuOSImageRn,
       "cfprApComputePnuOSImageImgLFBFFName": cfprApComputePnuOSImageImgLFBFFName,
       "cfprApComputePnuOSImageImgLoc": cfprApComputePnuOSImageImgLoc,
       "cfprApComputePnuOSImageImgName": cfprApComputePnuOSImageImgName,
       "cfprApComputePoolTable": cfprApComputePoolTable,
       "cfprApComputePoolEntry": cfprApComputePoolEntry,
       "cfprApComputePoolInstanceId": cfprApComputePoolInstanceId,
       "cfprApComputePoolDn": cfprApComputePoolDn,
       "cfprApComputePoolRn": cfprApComputePoolRn,
       "cfprApComputePoolAssigned": cfprApComputePoolAssigned,
       "cfprApComputePoolAssignmentOrder": cfprApComputePoolAssignmentOrder,
       "cfprApComputePoolDescr": cfprApComputePoolDescr,
       "cfprApComputePoolIntId": cfprApComputePoolIntId,
       "cfprApComputePoolName": cfprApComputePoolName,
       "cfprApComputePoolPolicyLevel": cfprApComputePoolPolicyLevel,
       "cfprApComputePoolPolicyOwner": cfprApComputePoolPolicyOwner,
       "cfprApComputePoolSize": cfprApComputePoolSize,
       "cfprApComputePoolPolicyRefTable": cfprApComputePoolPolicyRefTable,
       "cfprApComputePoolPolicyRefEntry": cfprApComputePoolPolicyRefEntry,
       "cfprApComputePoolPolicyRefInstanceId": cfprApComputePoolPolicyRefInstanceId,
       "cfprApComputePoolPolicyRefDn": cfprApComputePoolPolicyRefDn,
       "cfprApComputePoolPolicyRefRn": cfprApComputePoolPolicyRefRn,
       "cfprApComputePoolPolicyRefId": cfprApComputePoolPolicyRefId,
       "cfprApComputePoolPolicyRefPolicyDn": cfprApComputePoolPolicyRefPolicyDn,
       "cfprApComputePoolableTable": cfprApComputePoolableTable,
       "cfprApComputePoolableEntry": cfprApComputePoolableEntry,
       "cfprApComputePoolableInstanceId": cfprApComputePoolableInstanceId,
       "cfprApComputePoolableDn": cfprApComputePoolableDn,
       "cfprApComputePoolableRn": cfprApComputePoolableRn,
       "cfprApComputePoolableId": cfprApComputePoolableId,
       "cfprApComputePoolablePoolDn": cfprApComputePoolablePoolDn,
       "cfprApComputePooledRackUnitTable": cfprApComputePooledRackUnitTable,
       "cfprApComputePooledRackUnitEntry": cfprApComputePooledRackUnitEntry,
       "cfprApComputePooledRackUnitInstanceId": cfprApComputePooledRackUnitInstanceId,
       "cfprApComputePooledRackUnitDn": cfprApComputePooledRackUnitDn,
       "cfprApComputePooledRackUnitRn": cfprApComputePooledRackUnitRn,
       "cfprApComputePooledRackUnitAssigned": cfprApComputePooledRackUnitAssigned,
       "cfprApComputePooledRackUnitAssignedToDn": cfprApComputePooledRackUnitAssignedToDn,
       "cfprApComputePooledRackUnitId": cfprApComputePooledRackUnitId,
       "cfprApComputePooledRackUnitOwner": cfprApComputePooledRackUnitOwner,
       "cfprApComputePooledRackUnitPoolableDn": cfprApComputePooledRackUnitPoolableDn,
       "cfprApComputePooledRackUnitPrevAssignedToDn": cfprApComputePooledRackUnitPrevAssignedToDn,
       "cfprApComputePooledSlotTable": cfprApComputePooledSlotTable,
       "cfprApComputePooledSlotEntry": cfprApComputePooledSlotEntry,
       "cfprApComputePooledSlotInstanceId": cfprApComputePooledSlotInstanceId,
       "cfprApComputePooledSlotDn": cfprApComputePooledSlotDn,
       "cfprApComputePooledSlotRn": cfprApComputePooledSlotRn,
       "cfprApComputePooledSlotAssigned": cfprApComputePooledSlotAssigned,
       "cfprApComputePooledSlotAssignedToDn": cfprApComputePooledSlotAssignedToDn,
       "cfprApComputePooledSlotChassisId": cfprApComputePooledSlotChassisId,
       "cfprApComputePooledSlotOwner": cfprApComputePooledSlotOwner,
       "cfprApComputePooledSlotPoolableDn": cfprApComputePooledSlotPoolableDn,
       "cfprApComputePooledSlotPrevAssignedToDn": cfprApComputePooledSlotPrevAssignedToDn,
       "cfprApComputePooledSlotSlotId": cfprApComputePooledSlotSlotId,
       "cfprApComputePoolingPolicyTable": cfprApComputePoolingPolicyTable,
       "cfprApComputePoolingPolicyEntry": cfprApComputePoolingPolicyEntry,
       "cfprApComputePoolingPolicyInstanceId": cfprApComputePoolingPolicyInstanceId,
       "cfprApComputePoolingPolicyDn": cfprApComputePoolingPolicyDn,
       "cfprApComputePoolingPolicyRn": cfprApComputePoolingPolicyRn,
       "cfprApComputePoolingPolicyDescr": cfprApComputePoolingPolicyDescr,
       "cfprApComputePoolingPolicyIntId": cfprApComputePoolingPolicyIntId,
       "cfprApComputePoolingPolicyName": cfprApComputePoolingPolicyName,
       "cfprApComputePoolingPolicyPolicyLevel": cfprApComputePoolingPolicyPolicyLevel,
       "cfprApComputePoolingPolicyPolicyOwner": cfprApComputePoolingPolicyPolicyOwner,
       "cfprApComputePoolingPolicyPoolDn": cfprApComputePoolingPolicyPoolDn,
       "cfprApComputePoolingPolicyQualifier": cfprApComputePoolingPolicyQualifier,
       "cfprApComputePsuControlTable": cfprApComputePsuControlTable,
       "cfprApComputePsuControlEntry": cfprApComputePsuControlEntry,
       "cfprApComputePsuControlInstanceId": cfprApComputePsuControlInstanceId,
       "cfprApComputePsuControlDn": cfprApComputePsuControlDn,
       "cfprApComputePsuControlRn": cfprApComputePsuControlRn,
       "cfprApComputePsuControlClusterState": cfprApComputePsuControlClusterState,
       "cfprApComputePsuControlDescr": cfprApComputePsuControlDescr,
       "cfprApComputePsuControlInputPowerState": cfprApComputePsuControlInputPowerState,
       "cfprApComputePsuControlIntId": cfprApComputePsuControlIntId,
       "cfprApComputePsuControlName": cfprApComputePsuControlName,
       "cfprApComputePsuControlOperQualifier": cfprApComputePsuControlOperQualifier,
       "cfprApComputePsuControlOperState": cfprApComputePsuControlOperState,
       "cfprApComputePsuControlOutputPowerState": cfprApComputePsuControlOutputPowerState,
       "cfprApComputePsuControlPolicyLevel": cfprApComputePsuControlPolicyLevel,
       "cfprApComputePsuControlPolicyOwner": cfprApComputePsuControlPolicyOwner,
       "cfprApComputePsuControlRedundancy": cfprApComputePsuControlRedundancy,
       "cfprApComputePsuPolicyTable": cfprApComputePsuPolicyTable,
       "cfprApComputePsuPolicyEntry": cfprApComputePsuPolicyEntry,
       "cfprApComputePsuPolicyInstanceId": cfprApComputePsuPolicyInstanceId,
       "cfprApComputePsuPolicyDn": cfprApComputePsuPolicyDn,
       "cfprApComputePsuPolicyRn": cfprApComputePsuPolicyRn,
       "cfprApComputePsuPolicyDescr": cfprApComputePsuPolicyDescr,
       "cfprApComputePsuPolicyIntId": cfprApComputePsuPolicyIntId,
       "cfprApComputePsuPolicyName": cfprApComputePsuPolicyName,
       "cfprApComputePsuPolicyPolicyLevel": cfprApComputePsuPolicyPolicyLevel,
       "cfprApComputePsuPolicyPolicyOwner": cfprApComputePsuPolicyPolicyOwner,
       "cfprApComputePsuPolicyRedundancy": cfprApComputePsuPolicyRedundancy,
       "cfprApComputeQualTable": cfprApComputeQualTable,
       "cfprApComputeQualEntry": cfprApComputeQualEntry,
       "cfprApComputeQualInstanceId": cfprApComputeQualInstanceId,
       "cfprApComputeQualDn": cfprApComputeQualDn,
       "cfprApComputeQualRn": cfprApComputeQualRn,
       "cfprApComputeQualDescr": cfprApComputeQualDescr,
       "cfprApComputeQualIntId": cfprApComputeQualIntId,
       "cfprApComputeQualName": cfprApComputeQualName,
       "cfprApComputeQualPolicyLevel": cfprApComputeQualPolicyLevel,
       "cfprApComputeQualPolicyOwner": cfprApComputeQualPolicyOwner,
       "cfprApComputeRackQualTable": cfprApComputeRackQualTable,
       "cfprApComputeRackQualEntry": cfprApComputeRackQualEntry,
       "cfprApComputeRackQualInstanceId": cfprApComputeRackQualInstanceId,
       "cfprApComputeRackQualDn": cfprApComputeRackQualDn,
       "cfprApComputeRackQualRn": cfprApComputeRackQualRn,
       "cfprApComputeRackQualMaxId": cfprApComputeRackQualMaxId,
       "cfprApComputeRackQualMinId": cfprApComputeRackQualMinId,
       "cfprApComputeRackUnitTable": cfprApComputeRackUnitTable,
       "cfprApComputeRackUnitEntry": cfprApComputeRackUnitEntry,
       "cfprApComputeRackUnitInstanceId": cfprApComputeRackUnitInstanceId,
       "cfprApComputeRackUnitDn": cfprApComputeRackUnitDn,
       "cfprApComputeRackUnitRn": cfprApComputeRackUnitRn,
       "cfprApComputeRackUnitAdminPower": cfprApComputeRackUnitAdminPower,
       "cfprApComputeRackUnitAdminState": cfprApComputeRackUnitAdminState,
       "cfprApComputeRackUnitAssignedToDn": cfprApComputeRackUnitAssignedToDn,
       "cfprApComputeRackUnitAssociation": cfprApComputeRackUnitAssociation,
       "cfprApComputeRackUnitAvailability": cfprApComputeRackUnitAvailability,
       "cfprApComputeRackUnitAvailableMemory": cfprApComputeRackUnitAvailableMemory,
       "cfprApComputeRackUnitCheckPoint": cfprApComputeRackUnitCheckPoint,
       "cfprApComputeRackUnitConnPath": cfprApComputeRackUnitConnPath,
       "cfprApComputeRackUnitConnStatus": cfprApComputeRackUnitConnStatus,
       "cfprApComputeRackUnitDescr": cfprApComputeRackUnitDescr,
       "cfprApComputeRackUnitDiscovery": cfprApComputeRackUnitDiscovery,
       "cfprApComputeRackUnitFltAggr": cfprApComputeRackUnitFltAggr,
       "cfprApComputeRackUnitFsmDescr": cfprApComputeRackUnitFsmDescr,
       "cfprApComputeRackUnitFsmPrev": cfprApComputeRackUnitFsmPrev,
       "cfprApComputeRackUnitFsmProgr": cfprApComputeRackUnitFsmProgr,
       "cfprApComputeRackUnitFsmRmtInvErrCode": cfprApComputeRackUnitFsmRmtInvErrCode,
       "cfprApComputeRackUnitFsmRmtInvErrDescr": cfprApComputeRackUnitFsmRmtInvErrDescr,
       "cfprApComputeRackUnitFsmRmtInvRslt": cfprApComputeRackUnitFsmRmtInvRslt,
       "cfprApComputeRackUnitFsmStageDescr": cfprApComputeRackUnitFsmStageDescr,
       "cfprApComputeRackUnitFsmStamp": cfprApComputeRackUnitFsmStamp,
       "cfprApComputeRackUnitFsmStatus": cfprApComputeRackUnitFsmStatus,
       "cfprApComputeRackUnitFsmTry": cfprApComputeRackUnitFsmTry,
       "cfprApComputeRackUnitId": cfprApComputeRackUnitId,
       "cfprApComputeRackUnitIntId": cfprApComputeRackUnitIntId,
       "cfprApComputeRackUnitLc": cfprApComputeRackUnitLc,
       "cfprApComputeRackUnitLcTs": cfprApComputeRackUnitLcTs,
       "cfprApComputeRackUnitLocalId": cfprApComputeRackUnitLocalId,
       "cfprApComputeRackUnitLowVoltageMemory": cfprApComputeRackUnitLowVoltageMemory,
       "cfprApComputeRackUnitManagingInst": cfprApComputeRackUnitManagingInst,
       "cfprApComputeRackUnitMemorySpeed": cfprApComputeRackUnitMemorySpeed,
       "cfprApComputeRackUnitMfgTime": cfprApComputeRackUnitMfgTime,
       "cfprApComputeRackUnitModel": cfprApComputeRackUnitModel,
       "cfprApComputeRackUnitName": cfprApComputeRackUnitName,
       "cfprApComputeRackUnitNumOfAdaptors": cfprApComputeRackUnitNumOfAdaptors,
       "cfprApComputeRackUnitNumOfCores": cfprApComputeRackUnitNumOfCores,
       "cfprApComputeRackUnitNumOfCoresEnabled": cfprApComputeRackUnitNumOfCoresEnabled,
       "cfprApComputeRackUnitNumOfCpus": cfprApComputeRackUnitNumOfCpus,
       "cfprApComputeRackUnitNumOfEthHostIfs": cfprApComputeRackUnitNumOfEthHostIfs,
       "cfprApComputeRackUnitNumOfFcHostIfs": cfprApComputeRackUnitNumOfFcHostIfs,
       "cfprApComputeRackUnitNumOfThreads": cfprApComputeRackUnitNumOfThreads,
       "cfprApComputeRackUnitOperPower": cfprApComputeRackUnitOperPower,
       "cfprApComputeRackUnitOperQualifier": cfprApComputeRackUnitOperQualifier,
       "cfprApComputeRackUnitOperState": cfprApComputeRackUnitOperState,
       "cfprApComputeRackUnitOperability": cfprApComputeRackUnitOperability,
       "cfprApComputeRackUnitOriginalUuid": cfprApComputeRackUnitOriginalUuid,
       "cfprApComputeRackUnitPartNumber": cfprApComputeRackUnitPartNumber,
       "cfprApComputeRackUnitPolicyLevel": cfprApComputeRackUnitPolicyLevel,
       "cfprApComputeRackUnitPolicyOwner": cfprApComputeRackUnitPolicyOwner,
       "cfprApComputeRackUnitPresence": cfprApComputeRackUnitPresence,
       "cfprApComputeRackUnitRevision": cfprApComputeRackUnitRevision,
       "cfprApComputeRackUnitSerial": cfprApComputeRackUnitSerial,
       "cfprApComputeRackUnitServerId": cfprApComputeRackUnitServerId,
       "cfprApComputeRackUnitTotalMemory": cfprApComputeRackUnitTotalMemory,
       "cfprApComputeRackUnitUsrLbl": cfprApComputeRackUnitUsrLbl,
       "cfprApComputeRackUnitUuid": cfprApComputeRackUnitUuid,
       "cfprApComputeRackUnitVendor": cfprApComputeRackUnitVendor,
       "cfprApComputeRackUnitVersionHolder": cfprApComputeRackUnitVersionHolder,
       "cfprApComputeRackUnitVid": cfprApComputeRackUnitVid,
       "cfprApComputeRackUnitFsmTable": cfprApComputeRackUnitFsmTable,
       "cfprApComputeRackUnitFsmEntry": cfprApComputeRackUnitFsmEntry,
       "cfprApComputeRackUnitFsmInstanceId": cfprApComputeRackUnitFsmInstanceId,
       "cfprApComputeRackUnitFsmDn": cfprApComputeRackUnitFsmDn,
       "cfprApComputeRackUnitFsmRn": cfprApComputeRackUnitFsmRn,
       "cfprApComputeRackUnitFsmCompletionTime": cfprApComputeRackUnitFsmCompletionTime,
       "cfprApComputeRackUnitFsmCurrentFsm": cfprApComputeRackUnitFsmCurrentFsm,
       "cfprApComputeRackUnitFsmDescrData": cfprApComputeRackUnitFsmDescrData,
       "cfprApComputeRackUnitFsmFsmStatus": cfprApComputeRackUnitFsmFsmStatus,
       "cfprApComputeRackUnitFsmProgress": cfprApComputeRackUnitFsmProgress,
       "cfprApComputeRackUnitFsmRmtErrCode": cfprApComputeRackUnitFsmRmtErrCode,
       "cfprApComputeRackUnitFsmRmtErrDescr": cfprApComputeRackUnitFsmRmtErrDescr,
       "cfprApComputeRackUnitFsmRmtRslt": cfprApComputeRackUnitFsmRmtRslt,
       "cfprApComputeRackUnitFsmStageTable": cfprApComputeRackUnitFsmStageTable,
       "cfprApComputeRackUnitFsmStageEntry": cfprApComputeRackUnitFsmStageEntry,
       "cfprApComputeRackUnitFsmStageInstanceId": cfprApComputeRackUnitFsmStageInstanceId,
       "cfprApComputeRackUnitFsmStageDn": cfprApComputeRackUnitFsmStageDn,
       "cfprApComputeRackUnitFsmStageRn": cfprApComputeRackUnitFsmStageRn,
       "cfprApComputeRackUnitFsmStageDescrData": cfprApComputeRackUnitFsmStageDescrData,
       "cfprApComputeRackUnitFsmStageLastUpdateTime": cfprApComputeRackUnitFsmStageLastUpdateTime,
       "cfprApComputeRackUnitFsmStageName": cfprApComputeRackUnitFsmStageName,
       "cfprApComputeRackUnitFsmStageOrder": cfprApComputeRackUnitFsmStageOrder,
       "cfprApComputeRackUnitFsmStageRetry": cfprApComputeRackUnitFsmStageRetry,
       "cfprApComputeRackUnitFsmStageStageStatus": cfprApComputeRackUnitFsmStageStageStatus,
       "cfprApComputeRackUnitMbTempStatsTable": cfprApComputeRackUnitMbTempStatsTable,
       "cfprApComputeRackUnitMbTempStatsEntry": cfprApComputeRackUnitMbTempStatsEntry,
       "cfprApComputeRackUnitMbTempStatsInstanceId": cfprApComputeRackUnitMbTempStatsInstanceId,
       "cfprApComputeRackUnitMbTempStatsDn": cfprApComputeRackUnitMbTempStatsDn,
       "cfprApComputeRackUnitMbTempStatsRn": cfprApComputeRackUnitMbTempStatsRn,
       "cfprApComputeRackUnitMbTempStatsAmbientTemp": cfprApComputeRackUnitMbTempStatsAmbientTemp,
       "cfprApComputeRackUnitMbTempStatsAmbientTempAvg": cfprApComputeRackUnitMbTempStatsAmbientTempAvg,
       "cfprApComputeRackUnitMbTempStatsAmbientTempMax": cfprApComputeRackUnitMbTempStatsAmbientTempMax,
       "cfprApComputeRackUnitMbTempStatsAmbientTempMin": cfprApComputeRackUnitMbTempStatsAmbientTempMin,
       "cfprApComputeRackUnitMbTempStatsFrontTemp": cfprApComputeRackUnitMbTempStatsFrontTemp,
       "cfprApComputeRackUnitMbTempStatsFrontTempAvg": cfprApComputeRackUnitMbTempStatsFrontTempAvg,
       "cfprApComputeRackUnitMbTempStatsFrontTempMax": cfprApComputeRackUnitMbTempStatsFrontTempMax,
       "cfprApComputeRackUnitMbTempStatsFrontTempMin": cfprApComputeRackUnitMbTempStatsFrontTempMin,
       "cfprApComputeRackUnitMbTempStatsIntervals": cfprApComputeRackUnitMbTempStatsIntervals,
       "cfprApComputeRackUnitMbTempStatsIoh1Temp": cfprApComputeRackUnitMbTempStatsIoh1Temp,
       "cfprApComputeRackUnitMbTempStatsIoh1TempAvg": cfprApComputeRackUnitMbTempStatsIoh1TempAvg,
       "cfprApComputeRackUnitMbTempStatsIoh1TempMax": cfprApComputeRackUnitMbTempStatsIoh1TempMax,
       "cfprApComputeRackUnitMbTempStatsIoh1TempMin": cfprApComputeRackUnitMbTempStatsIoh1TempMin,
       "cfprApComputeRackUnitMbTempStatsIoh2Temp": cfprApComputeRackUnitMbTempStatsIoh2Temp,
       "cfprApComputeRackUnitMbTempStatsIoh2TempAvg": cfprApComputeRackUnitMbTempStatsIoh2TempAvg,
       "cfprApComputeRackUnitMbTempStatsIoh2TempMax": cfprApComputeRackUnitMbTempStatsIoh2TempMax,
       "cfprApComputeRackUnitMbTempStatsIoh2TempMin": cfprApComputeRackUnitMbTempStatsIoh2TempMin,
       "cfprApComputeRackUnitMbTempStatsRearTemp": cfprApComputeRackUnitMbTempStatsRearTemp,
       "cfprApComputeRackUnitMbTempStatsRearTempAvg": cfprApComputeRackUnitMbTempStatsRearTempAvg,
       "cfprApComputeRackUnitMbTempStatsRearTempMax": cfprApComputeRackUnitMbTempStatsRearTempMax,
       "cfprApComputeRackUnitMbTempStatsRearTempMin": cfprApComputeRackUnitMbTempStatsRearTempMin,
       "cfprApComputeRackUnitMbTempStatsSuspect": cfprApComputeRackUnitMbTempStatsSuspect,
       "cfprApComputeRackUnitMbTempStatsThresholded": cfprApComputeRackUnitMbTempStatsThresholded,
       "cfprApComputeRackUnitMbTempStatsTimeCollected": cfprApComputeRackUnitMbTempStatsTimeCollected,
       "cfprApComputeRackUnitMbTempStatsUpdate": cfprApComputeRackUnitMbTempStatsUpdate,
       "cfprApComputeRackUnitMbTempStatsHistTable": cfprApComputeRackUnitMbTempStatsHistTable,
       "cfprApComputeRackUnitMbTempStatsHistEntry": cfprApComputeRackUnitMbTempStatsHistEntry,
       "cfprApComputeRackUnitMbTempStatsHistInstanceId": cfprApComputeRackUnitMbTempStatsHistInstanceId,
       "cfprApComputeRackUnitMbTempStatsHistDn": cfprApComputeRackUnitMbTempStatsHistDn,
       "cfprApComputeRackUnitMbTempStatsHistRn": cfprApComputeRackUnitMbTempStatsHistRn,
       "cfprApComputeRackUnitMbTempStatsHistAmbientTemp": cfprApComputeRackUnitMbTempStatsHistAmbientTemp,
       "cfprApComputeRackUnitMbTempStatsHistAmbientTempAvg": cfprApComputeRackUnitMbTempStatsHistAmbientTempAvg,
       "cfprApComputeRackUnitMbTempStatsHistAmbientTempMax": cfprApComputeRackUnitMbTempStatsHistAmbientTempMax,
       "cfprApComputeRackUnitMbTempStatsHistAmbientTempMin": cfprApComputeRackUnitMbTempStatsHistAmbientTempMin,
       "cfprApComputeRackUnitMbTempStatsHistFrontTemp": cfprApComputeRackUnitMbTempStatsHistFrontTemp,
       "cfprApComputeRackUnitMbTempStatsHistFrontTempAvg": cfprApComputeRackUnitMbTempStatsHistFrontTempAvg,
       "cfprApComputeRackUnitMbTempStatsHistFrontTempMax": cfprApComputeRackUnitMbTempStatsHistFrontTempMax,
       "cfprApComputeRackUnitMbTempStatsHistFrontTempMin": cfprApComputeRackUnitMbTempStatsHistFrontTempMin,
       "cfprApComputeRackUnitMbTempStatsHistId": cfprApComputeRackUnitMbTempStatsHistId,
       "cfprApComputeRackUnitMbTempStatsHistIoh1Temp": cfprApComputeRackUnitMbTempStatsHistIoh1Temp,
       "cfprApComputeRackUnitMbTempStatsHistIoh1TempAvg": cfprApComputeRackUnitMbTempStatsHistIoh1TempAvg,
       "cfprApComputeRackUnitMbTempStatsHistIoh1TempMax": cfprApComputeRackUnitMbTempStatsHistIoh1TempMax,
       "cfprApComputeRackUnitMbTempStatsHistIoh1TempMin": cfprApComputeRackUnitMbTempStatsHistIoh1TempMin,
       "cfprApComputeRackUnitMbTempStatsHistIoh2Temp": cfprApComputeRackUnitMbTempStatsHistIoh2Temp,
       "cfprApComputeRackUnitMbTempStatsHistIoh2TempAvg": cfprApComputeRackUnitMbTempStatsHistIoh2TempAvg,
       "cfprApComputeRackUnitMbTempStatsHistIoh2TempMax": cfprApComputeRackUnitMbTempStatsHistIoh2TempMax,
       "cfprApComputeRackUnitMbTempStatsHistIoh2TempMin": cfprApComputeRackUnitMbTempStatsHistIoh2TempMin,
       "cfprApComputeRackUnitMbTempStatsHistMostRecent": cfprApComputeRackUnitMbTempStatsHistMostRecent,
       "cfprApComputeRackUnitMbTempStatsHistRearTemp": cfprApComputeRackUnitMbTempStatsHistRearTemp,
       "cfprApComputeRackUnitMbTempStatsHistRearTempAvg": cfprApComputeRackUnitMbTempStatsHistRearTempAvg,
       "cfprApComputeRackUnitMbTempStatsHistRearTempMax": cfprApComputeRackUnitMbTempStatsHistRearTempMax,
       "cfprApComputeRackUnitMbTempStatsHistRearTempMin": cfprApComputeRackUnitMbTempStatsHistRearTempMin,
       "cfprApComputeRackUnitMbTempStatsHistSuspect": cfprApComputeRackUnitMbTempStatsHistSuspect,
       "cfprApComputeRackUnitMbTempStatsHistThresholded": cfprApComputeRackUnitMbTempStatsHistThresholded,
       "cfprApComputeRackUnitMbTempStatsHistTimeCollected": cfprApComputeRackUnitMbTempStatsHistTimeCollected,
       "cfprApComputeRtcBatteryTable": cfprApComputeRtcBatteryTable,
       "cfprApComputeRtcBatteryEntry": cfprApComputeRtcBatteryEntry,
       "cfprApComputeRtcBatteryInstanceId": cfprApComputeRtcBatteryInstanceId,
       "cfprApComputeRtcBatteryDn": cfprApComputeRtcBatteryDn,
       "cfprApComputeRtcBatteryRn": cfprApComputeRtcBatteryRn,
       "cfprApComputeRtcBatteryId": cfprApComputeRtcBatteryId,
       "cfprApComputeRtcBatteryLocationDn": cfprApComputeRtcBatteryLocationDn,
       "cfprApComputeRtcBatteryModel": cfprApComputeRtcBatteryModel,
       "cfprApComputeRtcBatteryOperQualifierReason": cfprApComputeRtcBatteryOperQualifierReason,
       "cfprApComputeRtcBatteryOperState": cfprApComputeRtcBatteryOperState,
       "cfprApComputeRtcBatteryOperability": cfprApComputeRtcBatteryOperability,
       "cfprApComputeRtcBatteryPerf": cfprApComputeRtcBatteryPerf,
       "cfprApComputeRtcBatteryPower": cfprApComputeRtcBatteryPower,
       "cfprApComputeRtcBatteryPresence": cfprApComputeRtcBatteryPresence,
       "cfprApComputeRtcBatteryRevision": cfprApComputeRtcBatteryRevision,
       "cfprApComputeRtcBatterySerial": cfprApComputeRtcBatterySerial,
       "cfprApComputeRtcBatteryThermal": cfprApComputeRtcBatteryThermal,
       "cfprApComputeRtcBatteryVendor": cfprApComputeRtcBatteryVendor,
       "cfprApComputeRtcBatteryVoltage": cfprApComputeRtcBatteryVoltage,
       "cfprApComputeScrubPolicyTable": cfprApComputeScrubPolicyTable,
       "cfprApComputeScrubPolicyEntry": cfprApComputeScrubPolicyEntry,
       "cfprApComputeScrubPolicyInstanceId": cfprApComputeScrubPolicyInstanceId,
       "cfprApComputeScrubPolicyDn": cfprApComputeScrubPolicyDn,
       "cfprApComputeScrubPolicyRn": cfprApComputeScrubPolicyRn,
       "cfprApComputeScrubPolicyBiosSettingsScrub": cfprApComputeScrubPolicyBiosSettingsScrub,
       "cfprApComputeScrubPolicyDescr": cfprApComputeScrubPolicyDescr,
       "cfprApComputeScrubPolicyDiskScrub": cfprApComputeScrubPolicyDiskScrub,
       "cfprApComputeScrubPolicyFlexFlashScrub": cfprApComputeScrubPolicyFlexFlashScrub,
       "cfprApComputeScrubPolicyIntId": cfprApComputeScrubPolicyIntId,
       "cfprApComputeScrubPolicyName": cfprApComputeScrubPolicyName,
       "cfprApComputeScrubPolicyPolicyLevel": cfprApComputeScrubPolicyPolicyLevel,
       "cfprApComputeScrubPolicyPolicyOwner": cfprApComputeScrubPolicyPolicyOwner,
       "cfprApComputeServerDiscPolicyTable": cfprApComputeServerDiscPolicyTable,
       "cfprApComputeServerDiscPolicyEntry": cfprApComputeServerDiscPolicyEntry,
       "cfprApComputeServerDiscPolicyInstanceId": cfprApComputeServerDiscPolicyInstanceId,
       "cfprApComputeServerDiscPolicyDn": cfprApComputeServerDiscPolicyDn,
       "cfprApComputeServerDiscPolicyRn": cfprApComputeServerDiscPolicyRn,
       "cfprApComputeServerDiscPolicyAction": cfprApComputeServerDiscPolicyAction,
       "cfprApComputeServerDiscPolicyDescr": cfprApComputeServerDiscPolicyDescr,
       "cfprApComputeServerDiscPolicyFsmDescr": cfprApComputeServerDiscPolicyFsmDescr,
       "cfprApComputeServerDiscPolicyFsmPrev": cfprApComputeServerDiscPolicyFsmPrev,
       "cfprApComputeServerDiscPolicyFsmProgr": cfprApComputeServerDiscPolicyFsmProgr,
       "cfprApComputeServerDiscPolicyFsmRmtInvErrCode": cfprApComputeServerDiscPolicyFsmRmtInvErrCode,
       "cfprApComputeServerDiscPolicyFsmRmtInvErrDescr": cfprApComputeServerDiscPolicyFsmRmtInvErrDescr,
       "cfprApComputeServerDiscPolicyFsmRmtInvRslt": cfprApComputeServerDiscPolicyFsmRmtInvRslt,
       "cfprApComputeServerDiscPolicyFsmStageDescr": cfprApComputeServerDiscPolicyFsmStageDescr,
       "cfprApComputeServerDiscPolicyFsmStamp": cfprApComputeServerDiscPolicyFsmStamp,
       "cfprApComputeServerDiscPolicyFsmStatus": cfprApComputeServerDiscPolicyFsmStatus,
       "cfprApComputeServerDiscPolicyFsmTry": cfprApComputeServerDiscPolicyFsmTry,
       "cfprApComputeServerDiscPolicyIntId": cfprApComputeServerDiscPolicyIntId,
       "cfprApComputeServerDiscPolicyName": cfprApComputeServerDiscPolicyName,
       "cfprApComputeServerDiscPolicyPolicyLevel": cfprApComputeServerDiscPolicyPolicyLevel,
       "cfprApComputeServerDiscPolicyPolicyOwner": cfprApComputeServerDiscPolicyPolicyOwner,
       "cfprApComputeServerDiscPolicyQualifier": cfprApComputeServerDiscPolicyQualifier,
       "cfprApComputeServerDiscPolicyScrubPolicyName": cfprApComputeServerDiscPolicyScrubPolicyName,
       "cfprApComputeServerDiscPolicyFsmTable": cfprApComputeServerDiscPolicyFsmTable,
       "cfprApComputeServerDiscPolicyFsmEntry": cfprApComputeServerDiscPolicyFsmEntry,
       "cfprApComputeServerDiscPolicyFsmInstanceId": cfprApComputeServerDiscPolicyFsmInstanceId,
       "cfprApComputeServerDiscPolicyFsmDn": cfprApComputeServerDiscPolicyFsmDn,
       "cfprApComputeServerDiscPolicyFsmRn": cfprApComputeServerDiscPolicyFsmRn,
       "cfprApComputeServerDiscPolicyFsmCompletionTime": cfprApComputeServerDiscPolicyFsmCompletionTime,
       "cfprApComputeServerDiscPolicyFsmCurrentFsm": cfprApComputeServerDiscPolicyFsmCurrentFsm,
       "cfprApComputeServerDiscPolicyFsmDescrData": cfprApComputeServerDiscPolicyFsmDescrData,
       "cfprApComputeServerDiscPolicyFsmFsmStatus": cfprApComputeServerDiscPolicyFsmFsmStatus,
       "cfprApComputeServerDiscPolicyFsmProgress": cfprApComputeServerDiscPolicyFsmProgress,
       "cfprApComputeServerDiscPolicyFsmRmtErrCode": cfprApComputeServerDiscPolicyFsmRmtErrCode,
       "cfprApComputeServerDiscPolicyFsmRmtErrDescr": cfprApComputeServerDiscPolicyFsmRmtErrDescr,
       "cfprApComputeServerDiscPolicyFsmRmtRslt": cfprApComputeServerDiscPolicyFsmRmtRslt,
       "cfprApComputeServerDiscPolicyFsmStageTable": cfprApComputeServerDiscPolicyFsmStageTable,
       "cfprApComputeServerDiscPolicyFsmStageEntry": cfprApComputeServerDiscPolicyFsmStageEntry,
       "cfprApComputeServerDiscPolicyFsmStageInstanceId": cfprApComputeServerDiscPolicyFsmStageInstanceId,
       "cfprApComputeServerDiscPolicyFsmStageDn": cfprApComputeServerDiscPolicyFsmStageDn,
       "cfprApComputeServerDiscPolicyFsmStageRn": cfprApComputeServerDiscPolicyFsmStageRn,
       "cfprApComputeServerDiscPolicyFsmStageDescrData": cfprApComputeServerDiscPolicyFsmStageDescrData,
       "cfprApComputeServerDiscPolicyFsmStageLastUpdateTime": cfprApComputeServerDiscPolicyFsmStageLastUpdateTime,
       "cfprApComputeServerDiscPolicyFsmStageName": cfprApComputeServerDiscPolicyFsmStageName,
       "cfprApComputeServerDiscPolicyFsmStageOrder": cfprApComputeServerDiscPolicyFsmStageOrder,
       "cfprApComputeServerDiscPolicyFsmStageRetry": cfprApComputeServerDiscPolicyFsmStageRetry,
       "cfprApComputeServerDiscPolicyFsmStageStageStatus": cfprApComputeServerDiscPolicyFsmStageStageStatus,
       "cfprApComputeServerDiscPolicyFsmTaskTable": cfprApComputeServerDiscPolicyFsmTaskTable,
       "cfprApComputeServerDiscPolicyFsmTaskEntry": cfprApComputeServerDiscPolicyFsmTaskEntry,
       "cfprApComputeServerDiscPolicyFsmTaskInstanceId": cfprApComputeServerDiscPolicyFsmTaskInstanceId,
       "cfprApComputeServerDiscPolicyFsmTaskDn": cfprApComputeServerDiscPolicyFsmTaskDn,
       "cfprApComputeServerDiscPolicyFsmTaskRn": cfprApComputeServerDiscPolicyFsmTaskRn,
       "cfprApComputeServerDiscPolicyFsmTaskCompletion": cfprApComputeServerDiscPolicyFsmTaskCompletion,
       "cfprApComputeServerDiscPolicyFsmTaskFlags": cfprApComputeServerDiscPolicyFsmTaskFlags,
       "cfprApComputeServerDiscPolicyFsmTaskItem": cfprApComputeServerDiscPolicyFsmTaskItem,
       "cfprApComputeServerDiscPolicyFsmTaskSeqId": cfprApComputeServerDiscPolicyFsmTaskSeqId,
       "cfprApComputeServerMgmtPolicyTable": cfprApComputeServerMgmtPolicyTable,
       "cfprApComputeServerMgmtPolicyEntry": cfprApComputeServerMgmtPolicyEntry,
       "cfprApComputeServerMgmtPolicyInstanceId": cfprApComputeServerMgmtPolicyInstanceId,
       "cfprApComputeServerMgmtPolicyDn": cfprApComputeServerMgmtPolicyDn,
       "cfprApComputeServerMgmtPolicyRn": cfprApComputeServerMgmtPolicyRn,
       "cfprApComputeServerMgmtPolicyAction": cfprApComputeServerMgmtPolicyAction,
       "cfprApComputeServerMgmtPolicyDescr": cfprApComputeServerMgmtPolicyDescr,
       "cfprApComputeServerMgmtPolicyIntId": cfprApComputeServerMgmtPolicyIntId,
       "cfprApComputeServerMgmtPolicyName": cfprApComputeServerMgmtPolicyName,
       "cfprApComputeServerMgmtPolicyPolicyLevel": cfprApComputeServerMgmtPolicyPolicyLevel,
       "cfprApComputeServerMgmtPolicyPolicyOwner": cfprApComputeServerMgmtPolicyPolicyOwner,
       "cfprApComputeServerMgmtPolicyQualifier": cfprApComputeServerMgmtPolicyQualifier,
       "cfprApComputeSlotQualTable": cfprApComputeSlotQualTable,
       "cfprApComputeSlotQualEntry": cfprApComputeSlotQualEntry,
       "cfprApComputeSlotQualInstanceId": cfprApComputeSlotQualInstanceId,
       "cfprApComputeSlotQualDn": cfprApComputeSlotQualDn,
       "cfprApComputeSlotQualRn": cfprApComputeSlotQualRn,
       "cfprApComputeSlotQualMaxId": cfprApComputeSlotQualMaxId,
       "cfprApComputeSlotQualMinId": cfprApComputeSlotQualMinId}
)
