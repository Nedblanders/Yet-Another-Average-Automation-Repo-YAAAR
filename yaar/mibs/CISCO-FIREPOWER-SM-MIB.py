# SNMP MIB module (CISCO-FIREPOWER-SM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-SM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:27:45 2026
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

(CfprSdAppInstAdminState,
 CfprSdAppInstState,
 CfprSdJobState,
 CfprSdJobType,
 CfprSmActionStages,
 CfprSmAppClusterOperState,
 CfprSmAppInstanceClusterRole,
 CfprSmAppInstanceCurrentJobProgress) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprSdAppInstAdminState",
    "CfprSdAppInstState",
    "CfprSdJobState",
    "CfprSdJobType",
    "CfprSmActionStages",
    "CfprSmAppClusterOperState",
    "CfprSmAppInstanceClusterRole",
    "CfprSmAppInstanceCurrentJobProgress")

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

cfprSmObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71)
)
if mibBuilder.loadTexts:
    cfprSmObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprSmObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprSmObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprSmObjects.setDescription("MIB representation of the Cisco Firepower SM management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprSmAppTable_Object = MibTable
cfprSmAppTable = _CfprSmAppTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 1)
)
if mibBuilder.loadTexts:
    cfprSmAppTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppTable.setDescription("Cisco Firepower sm:App managed object table")
_CfprSmAppEntry_Object = MibTableRow
cfprSmAppEntry = _CfprSmAppEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 1, 1)
)
cfprSmAppEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppEntry.setDescription("Entry for the cfprSmAppTable table.")
_CfprSmAppInstanceId_Type = CfprManagedObjectId
_CfprSmAppInstanceId_Object = MibTableColumn
cfprSmAppInstanceId = _CfprSmAppInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 1, 1, 1),
    _CfprSmAppInstanceId_Type()
)
cfprSmAppInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppAttributeTable_Object = MibTable
cfprSmAppAttributeTable = _CfprSmAppAttributeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 2)
)
if mibBuilder.loadTexts:
    cfprSmAppAttributeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppAttributeTable.setDescription("Cisco Firepower sm:AppAttribute managed object table")
_CfprSmAppAttributeEntry_Object = MibTableRow
cfprSmAppAttributeEntry = _CfprSmAppAttributeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 2, 1)
)
cfprSmAppAttributeEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppAttributeInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppAttributeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppAttributeEntry.setDescription("Entry for the cfprSmAppAttributeTable table.")
_CfprSmAppAttributeInstanceId_Type = CfprManagedObjectId
_CfprSmAppAttributeInstanceId_Object = MibTableColumn
cfprSmAppAttributeInstanceId = _CfprSmAppAttributeInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 2, 1, 1),
    _CfprSmAppAttributeInstanceId_Type()
)
cfprSmAppAttributeInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppAttributeInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppAttributeInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppAttributeValueTable_Object = MibTable
cfprSmAppAttributeValueTable = _CfprSmAppAttributeValueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 3)
)
if mibBuilder.loadTexts:
    cfprSmAppAttributeValueTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppAttributeValueTable.setDescription("Cisco Firepower sm:AppAttributeValue managed object table")
_CfprSmAppAttributeValueEntry_Object = MibTableRow
cfprSmAppAttributeValueEntry = _CfprSmAppAttributeValueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 3, 1)
)
cfprSmAppAttributeValueEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppAttributeValueInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppAttributeValueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppAttributeValueEntry.setDescription("Entry for the cfprSmAppAttributeValueTable table.")
_CfprSmAppAttributeValueInstanceId_Type = CfprManagedObjectId
_CfprSmAppAttributeValueInstanceId_Object = MibTableColumn
cfprSmAppAttributeValueInstanceId = _CfprSmAppAttributeValueInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 3, 1, 1),
    _CfprSmAppAttributeValueInstanceId_Type()
)
cfprSmAppAttributeValueInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppAttributeValueInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppAttributeValueInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppFsmTable_Object = MibTable
cfprSmAppFsmTable = _CfprSmAppFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 4)
)
if mibBuilder.loadTexts:
    cfprSmAppFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmTable.setDescription("Cisco Firepower sm:AppFsm managed object table")
_CfprSmAppFsmEntry_Object = MibTableRow
cfprSmAppFsmEntry = _CfprSmAppFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 4, 1)
)
cfprSmAppFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmEntry.setDescription("Entry for the cfprSmAppFsmTable table.")
_CfprSmAppFsmInstanceId_Type = CfprManagedObjectId
_CfprSmAppFsmInstanceId_Object = MibTableColumn
cfprSmAppFsmInstanceId = _CfprSmAppFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 4, 1, 1),
    _CfprSmAppFsmInstanceId_Type()
)
cfprSmAppFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppFsmStageTable_Object = MibTable
cfprSmAppFsmStageTable = _CfprSmAppFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 5)
)
if mibBuilder.loadTexts:
    cfprSmAppFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmStageTable.setDescription("Cisco Firepower sm:AppFsmStage managed object table")
_CfprSmAppFsmStageEntry_Object = MibTableRow
cfprSmAppFsmStageEntry = _CfprSmAppFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 5, 1)
)
cfprSmAppFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmStageEntry.setDescription("Entry for the cfprSmAppFsmStageTable table.")
_CfprSmAppFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSmAppFsmStageInstanceId_Object = MibTableColumn
cfprSmAppFsmStageInstanceId = _CfprSmAppFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 5, 1, 1),
    _CfprSmAppFsmStageInstanceId_Type()
)
cfprSmAppFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppFsmTaskTable_Object = MibTable
cfprSmAppFsmTaskTable = _CfprSmAppFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 6)
)
if mibBuilder.loadTexts:
    cfprSmAppFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmTaskTable.setDescription("Cisco Firepower sm:AppFsmTask managed object table")
_CfprSmAppFsmTaskEntry_Object = MibTableRow
cfprSmAppFsmTaskEntry = _CfprSmAppFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 6, 1)
)
cfprSmAppFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmTaskEntry.setDescription("Entry for the cfprSmAppFsmTaskTable table.")
_CfprSmAppFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSmAppFsmTaskInstanceId_Object = MibTableColumn
cfprSmAppFsmTaskInstanceId = _CfprSmAppFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 6, 1, 1),
    _CfprSmAppFsmTaskInstanceId_Type()
)
cfprSmAppFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppInstanceTable_Object = MibTable
cfprSmAppInstanceTable = _CfprSmAppInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7)
)
if mibBuilder.loadTexts:
    cfprSmAppInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceTable.setDescription("Cisco Firepower sm:AppInstance managed object table")
_CfprSmAppInstanceEntry_Object = MibTableRow
cfprSmAppInstanceEntry = _CfprSmAppInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1)
)
cfprSmAppInstanceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppInstanceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceEntry.setDescription("Entry for the cfprSmAppInstanceTable table.")
_CfprSmAppInstanceInstanceId_Type = CfprManagedObjectId
_CfprSmAppInstanceInstanceId_Object = MibTableColumn
cfprSmAppInstanceInstanceId = _CfprSmAppInstanceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 1),
    _CfprSmAppInstanceInstanceId_Type()
)
cfprSmAppInstanceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppInstanceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppInstanceDn_Type = CfprManagedObjectDn
_CfprSmAppInstanceDn_Object = MibTableColumn
cfprSmAppInstanceDn = _CfprSmAppInstanceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 2),
    _CfprSmAppInstanceDn_Type()
)
cfprSmAppInstanceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceDn.setDescription("Cisco Firepower sm:AppInstance:dn managed object property")
_CfprSmAppInstanceRn_Type = SnmpAdminString
_CfprSmAppInstanceRn_Object = MibTableColumn
cfprSmAppInstanceRn = _CfprSmAppInstanceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 3),
    _CfprSmAppInstanceRn_Type()
)
cfprSmAppInstanceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceRn.setDescription("Cisco Firepower sm:AppInstance:rn managed object property")
_CfprSmAppInstanceAdminState_Type = CfprSdAppInstAdminState
_CfprSmAppInstanceAdminState_Object = MibTableColumn
cfprSmAppInstanceAdminState = _CfprSmAppInstanceAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 4),
    _CfprSmAppInstanceAdminState_Type()
)
cfprSmAppInstanceAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAdminState.setDescription("Cisco Firepower sm:AppInstance:adminState managed object property")
_CfprSmAppInstanceAppInstId_Type = SnmpAdminString
_CfprSmAppInstanceAppInstId_Object = MibTableColumn
cfprSmAppInstanceAppInstId = _CfprSmAppInstanceAppInstId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 5),
    _CfprSmAppInstanceAppInstId_Type()
)
cfprSmAppInstanceAppInstId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAppInstId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAppInstId.setDescription("Cisco Firepower sm:AppInstance:appInstId managed object property")
_CfprSmAppInstanceAppName_Type = SnmpAdminString
_CfprSmAppInstanceAppName_Object = MibTableColumn
cfprSmAppInstanceAppName = _CfprSmAppInstanceAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 6),
    _CfprSmAppInstanceAppName_Type()
)
cfprSmAppInstanceAppName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAppName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAppName.setDescription("Cisco Firepower sm:AppInstance:appName managed object property")
_CfprSmAppInstanceClearLogData_Type = CfprSmActionStages
_CfprSmAppInstanceClearLogData_Object = MibTableColumn
cfprSmAppInstanceClearLogData = _CfprSmAppInstanceClearLogData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 7),
    _CfprSmAppInstanceClearLogData_Type()
)
cfprSmAppInstanceClearLogData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceClearLogData.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceClearLogData.setDescription("Cisco Firepower sm:AppInstance:clearLogData managed object property")
_CfprSmAppInstanceClusterOperationalState_Type = CfprSmAppClusterOperState
_CfprSmAppInstanceClusterOperationalState_Object = MibTableColumn
cfprSmAppInstanceClusterOperationalState = _CfprSmAppInstanceClusterOperationalState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 8),
    _CfprSmAppInstanceClusterOperationalState_Type()
)
cfprSmAppInstanceClusterOperationalState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceClusterOperationalState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceClusterOperationalState.setDescription("Cisco Firepower sm:AppInstance:clusterOperationalState managed object property")
_CfprSmAppInstanceCurrentJobProgress_Type = CfprSmAppInstanceCurrentJobProgress
_CfprSmAppInstanceCurrentJobProgress_Object = MibTableColumn
cfprSmAppInstanceCurrentJobProgress = _CfprSmAppInstanceCurrentJobProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 9),
    _CfprSmAppInstanceCurrentJobProgress_Type()
)
cfprSmAppInstanceCurrentJobProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceCurrentJobProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceCurrentJobProgress.setDescription("Cisco Firepower sm:AppInstance:currentJobProgress managed object property")
_CfprSmAppInstanceCurrentJobState_Type = CfprSdJobState
_CfprSmAppInstanceCurrentJobState_Object = MibTableColumn
cfprSmAppInstanceCurrentJobState = _CfprSmAppInstanceCurrentJobState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 10),
    _CfprSmAppInstanceCurrentJobState_Type()
)
cfprSmAppInstanceCurrentJobState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceCurrentJobState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceCurrentJobState.setDescription("Cisco Firepower sm:AppInstance:currentJobState managed object property")
_CfprSmAppInstanceCurrentJobType_Type = CfprSdJobType
_CfprSmAppInstanceCurrentJobType_Object = MibTableColumn
cfprSmAppInstanceCurrentJobType = _CfprSmAppInstanceCurrentJobType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 11),
    _CfprSmAppInstanceCurrentJobType_Type()
)
cfprSmAppInstanceCurrentJobType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceCurrentJobType.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceCurrentJobType.setDescription("Cisco Firepower sm:AppInstance:currentJobType managed object property")
_CfprSmAppInstanceErrorMsg_Type = SnmpAdminString
_CfprSmAppInstanceErrorMsg_Object = MibTableColumn
cfprSmAppInstanceErrorMsg = _CfprSmAppInstanceErrorMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 12),
    _CfprSmAppInstanceErrorMsg_Type()
)
cfprSmAppInstanceErrorMsg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceErrorMsg.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceErrorMsg.setDescription("Cisco Firepower sm:AppInstance:errorMsg managed object property")
_CfprSmAppInstanceExecuteCmd_Type = Gauge32
_CfprSmAppInstanceExecuteCmd_Object = MibTableColumn
cfprSmAppInstanceExecuteCmd = _CfprSmAppInstanceExecuteCmd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 13),
    _CfprSmAppInstanceExecuteCmd_Type()
)
cfprSmAppInstanceExecuteCmd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceExecuteCmd.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceExecuteCmd.setDescription("Cisco Firepower sm:AppInstance:executeCmd managed object property")
_CfprSmAppInstanceOperationalState_Type = CfprSdAppInstState
_CfprSmAppInstanceOperationalState_Object = MibTableColumn
cfprSmAppInstanceOperationalState = _CfprSmAppInstanceOperationalState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 14),
    _CfprSmAppInstanceOperationalState_Type()
)
cfprSmAppInstanceOperationalState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceOperationalState.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceOperationalState.setDescription("Cisco Firepower sm:AppInstance:operationalState managed object property")
_CfprSmAppInstancePeerDn_Type = SnmpAdminString
_CfprSmAppInstancePeerDn_Object = MibTableColumn
cfprSmAppInstancePeerDn = _CfprSmAppInstancePeerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 15),
    _CfprSmAppInstancePeerDn_Type()
)
cfprSmAppInstancePeerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstancePeerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstancePeerDn.setDescription("Cisco Firepower sm:AppInstance:peerDn managed object property")
_CfprSmAppInstanceRunningVersion_Type = SnmpAdminString
_CfprSmAppInstanceRunningVersion_Object = MibTableColumn
cfprSmAppInstanceRunningVersion = _CfprSmAppInstanceRunningVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 16),
    _CfprSmAppInstanceRunningVersion_Type()
)
cfprSmAppInstanceRunningVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceRunningVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceRunningVersion.setDescription("Cisco Firepower sm:AppInstance:runningVersion managed object property")
_CfprSmAppInstanceStartupVersion_Type = SnmpAdminString
_CfprSmAppInstanceStartupVersion_Object = MibTableColumn
cfprSmAppInstanceStartupVersion = _CfprSmAppInstanceStartupVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 17),
    _CfprSmAppInstanceStartupVersion_Type()
)
cfprSmAppInstanceStartupVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceStartupVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceStartupVersion.setDescription("Cisco Firepower sm:AppInstance:startupVersion managed object property")
_CfprSmAppInstanceExternallyUpgraded_Type = TruthValue
_CfprSmAppInstanceExternallyUpgraded_Object = MibTableColumn
cfprSmAppInstanceExternallyUpgraded = _CfprSmAppInstanceExternallyUpgraded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 18),
    _CfprSmAppInstanceExternallyUpgraded_Type()
)
cfprSmAppInstanceExternallyUpgraded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceExternallyUpgraded.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceExternallyUpgraded.setDescription("Cisco Firepower sm:AppInstance:externallyUpgraded managed object property")
_CfprSmAppInstanceHotfix_Type = SnmpAdminString
_CfprSmAppInstanceHotfix_Object = MibTableColumn
cfprSmAppInstanceHotfix = _CfprSmAppInstanceHotfix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 29),
    _CfprSmAppInstanceHotfix_Type()
)
cfprSmAppInstanceHotfix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceHotfix.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceHotfix.setDescription("Cisco Firepower sm:AppInstance:hotfix managed object property")
_CfprSmAppInstanceAppDn_Type = SnmpAdminString
_CfprSmAppInstanceAppDn_Object = MibTableColumn
cfprSmAppInstanceAppDn = _CfprSmAppInstanceAppDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 30),
    _CfprSmAppInstanceAppDn_Type()
)
cfprSmAppInstanceAppDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAppDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceAppDn.setDescription("Cisco Firepower sm:AppInstance:appDn managed object property")
_CfprSmAppInstanceClusterRole_Type = CfprSmAppInstanceClusterRole
_CfprSmAppInstanceClusterRole_Object = MibTableColumn
cfprSmAppInstanceClusterRole = _CfprSmAppInstanceClusterRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 31),
    _CfprSmAppInstanceClusterRole_Type()
)
cfprSmAppInstanceClusterRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceClusterRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceClusterRole.setDescription("Cisco Firepower sm:AppInstance:clusterRole managed object property")
_CfprSmAppInstanceHasFailedReplication_Type = TruthValue
_CfprSmAppInstanceHasFailedReplication_Object = MibTableColumn
cfprSmAppInstanceHasFailedReplication = _CfprSmAppInstanceHasFailedReplication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 32),
    _CfprSmAppInstanceHasFailedReplication_Type()
)
cfprSmAppInstanceHasFailedReplication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceHasFailedReplication.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceHasFailedReplication.setDescription("Cisco Firepower sm:AppInstance:hasFailedReplication managed object property")
_CfprSmAppInstanceReasonForDebundle_Type = SnmpAdminString
_CfprSmAppInstanceReasonForDebundle_Object = MibTableColumn
cfprSmAppInstanceReasonForDebundle = _CfprSmAppInstanceReasonForDebundle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 33),
    _CfprSmAppInstanceReasonForDebundle_Type()
)
cfprSmAppInstanceReasonForDebundle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceReasonForDebundle.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceReasonForDebundle.setDescription("Cisco Firepower sm:AppInstance:reasonForDebundle managed object property")
_CfprSmAppInstanceResourceProfileName_Type = SnmpAdminString
_CfprSmAppInstanceResourceProfileName_Object = MibTableColumn
cfprSmAppInstanceResourceProfileName = _CfprSmAppInstanceResourceProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 34),
    _CfprSmAppInstanceResourceProfileName_Type()
)
cfprSmAppInstanceResourceProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceResourceProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceResourceProfileName.setDescription("Cisco Firepower sm:AppInstance:resourceProfileName managed object property")
_CfprSmAppInstanceVersionIncompatibleErrorMgr_Type = SnmpAdminString
_CfprSmAppInstanceVersionIncompatibleErrorMgr_Object = MibTableColumn
cfprSmAppInstanceVersionIncompatibleErrorMgr = _CfprSmAppInstanceVersionIncompatibleErrorMgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 35),
    _CfprSmAppInstanceVersionIncompatibleErrorMgr_Type()
)
cfprSmAppInstanceVersionIncompatibleErrorMgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceVersionIncompatibleErrorMgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceVersionIncompatibleErrorMgr.setDescription("Cisco Firepower sm:AppInstance:versionIncompatibleErrorMgr managed object property")
_CfprSmAppInstanceTurboMode_Type = TruthValue
_CfprSmAppInstanceTurboMode_Object = MibTableColumn
cfprSmAppInstanceTurboMode = _CfprSmAppInstanceTurboMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 7, 1, 36),
    _CfprSmAppInstanceTurboMode_Type()
)
cfprSmAppInstanceTurboMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmAppInstanceTurboMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstanceTurboMode.setDescription("Cisco Firepower sm:AppInstance:turboMode managed object property")
_CfprSmClusterBootstrapTable_Object = MibTable
cfprSmClusterBootstrapTable = _CfprSmClusterBootstrapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 8)
)
if mibBuilder.loadTexts:
    cfprSmClusterBootstrapTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmClusterBootstrapTable.setDescription("Cisco Firepower sm:ClusterBootstrap managed object table")
_CfprSmClusterBootstrapEntry_Object = MibTableRow
cfprSmClusterBootstrapEntry = _CfprSmClusterBootstrapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 8, 1)
)
cfprSmClusterBootstrapEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmClusterBootstrapInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmClusterBootstrapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmClusterBootstrapEntry.setDescription("Entry for the cfprSmClusterBootstrapTable table.")
_CfprSmClusterBootstrapInstanceId_Type = CfprManagedObjectId
_CfprSmClusterBootstrapInstanceId_Object = MibTableColumn
cfprSmClusterBootstrapInstanceId = _CfprSmClusterBootstrapInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 8, 1, 1),
    _CfprSmClusterBootstrapInstanceId_Type()
)
cfprSmClusterBootstrapInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmClusterBootstrapInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmClusterBootstrapInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmDiskFileSystemTable_Object = MibTable
cfprSmDiskFileSystemTable = _CfprSmDiskFileSystemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9)
)
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemTable.setDescription("Cisco Firepower sm:DiskFileSystem managed object table")
_CfprSmDiskFileSystemEntry_Object = MibTableRow
cfprSmDiskFileSystemEntry = _CfprSmDiskFileSystemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1)
)
cfprSmDiskFileSystemEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmDiskFileSystemInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemEntry.setDescription("Entry for the cfprSmDiskFileSystemTable table.")
_CfprSmDiskFileSystemInstanceId_Type = CfprManagedObjectId
_CfprSmDiskFileSystemInstanceId_Object = MibTableColumn
cfprSmDiskFileSystemInstanceId = _CfprSmDiskFileSystemInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 1),
    _CfprSmDiskFileSystemInstanceId_Type()
)
cfprSmDiskFileSystemInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmDiskFileSystemDn_Type = CfprManagedObjectDn
_CfprSmDiskFileSystemDn_Object = MibTableColumn
cfprSmDiskFileSystemDn = _CfprSmDiskFileSystemDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 2),
    _CfprSmDiskFileSystemDn_Type()
)
cfprSmDiskFileSystemDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemDn.setDescription("Cisco Firepower sm:DiskFileSystem:dn managed object property")
_CfprSmDiskFileSystemRn_Type = SnmpAdminString
_CfprSmDiskFileSystemRn_Object = MibTableColumn
cfprSmDiskFileSystemRn = _CfprSmDiskFileSystemRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 3),
    _CfprSmDiskFileSystemRn_Type()
)
cfprSmDiskFileSystemRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemRn.setDescription("Cisco Firepower sm:DiskFileSystem:rn managed object property")
_CfprSmDiskFileSystemDiskName_Type = SnmpAdminString
_CfprSmDiskFileSystemDiskName_Object = MibTableColumn
cfprSmDiskFileSystemDiskName = _CfprSmDiskFileSystemDiskName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 4),
    _CfprSmDiskFileSystemDiskName_Type()
)
cfprSmDiskFileSystemDiskName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemDiskName.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemDiskName.setDescription("Cisco Firepower sm:DiskFileSystem:diskName managed object property")
_CfprSmDiskFileSystemFileSystem_Type = SnmpAdminString
_CfprSmDiskFileSystemFileSystem_Object = MibTableColumn
cfprSmDiskFileSystemFileSystem = _CfprSmDiskFileSystemFileSystem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 5),
    _CfprSmDiskFileSystemFileSystem_Type()
)
cfprSmDiskFileSystemFileSystem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemFileSystem.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemFileSystem.setDescription("Cisco Firepower sm:DiskFileSystem:fileSystem managed object property")
_CfprSmDiskFileSystemFreeKb_Type = Gauge32
_CfprSmDiskFileSystemFreeKb_Object = MibTableColumn
cfprSmDiskFileSystemFreeKb = _CfprSmDiskFileSystemFreeKb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 6),
    _CfprSmDiskFileSystemFreeKb_Type()
)
cfprSmDiskFileSystemFreeKb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemFreeKb.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemFreeKb.setDescription("Cisco Firepower sm:DiskFileSystem:freeKb managed object property")
_CfprSmDiskFileSystemMountPoint_Type = SnmpAdminString
_CfprSmDiskFileSystemMountPoint_Object = MibTableColumn
cfprSmDiskFileSystemMountPoint = _CfprSmDiskFileSystemMountPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 7),
    _CfprSmDiskFileSystemMountPoint_Type()
)
cfprSmDiskFileSystemMountPoint.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemMountPoint.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemMountPoint.setDescription("Cisco Firepower sm:DiskFileSystem:mountPoint managed object property")
_CfprSmDiskFileSystemTotalKb_Type = Gauge32
_CfprSmDiskFileSystemTotalKb_Object = MibTableColumn
cfprSmDiskFileSystemTotalKb = _CfprSmDiskFileSystemTotalKb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 8),
    _CfprSmDiskFileSystemTotalKb_Type()
)
cfprSmDiskFileSystemTotalKb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemTotalKb.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemTotalKb.setDescription("Cisco Firepower sm:DiskFileSystem:totalKb managed object property")
_CfprSmDiskFileSystemUsedKb_Type = Gauge32
_CfprSmDiskFileSystemUsedKb_Object = MibTableColumn
cfprSmDiskFileSystemUsedKb = _CfprSmDiskFileSystemUsedKb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 9),
    _CfprSmDiskFileSystemUsedKb_Type()
)
cfprSmDiskFileSystemUsedKb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemUsedKb.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemUsedKb.setDescription("Cisco Firepower sm:DiskFileSystem:usedKb managed object property")
_CfprSmDiskFileSystemFree_Type = Gauge32
_CfprSmDiskFileSystemFree_Object = MibTableColumn
cfprSmDiskFileSystemFree = _CfprSmDiskFileSystemFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 10),
    _CfprSmDiskFileSystemFree_Type()
)
cfprSmDiskFileSystemFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemFree.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemFree.setDescription("Cisco Firepower sm:DiskFileSystem:free managed object property")
_CfprSmDiskFileSystemTotal_Type = Gauge32
_CfprSmDiskFileSystemTotal_Object = MibTableColumn
cfprSmDiskFileSystemTotal = _CfprSmDiskFileSystemTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 11),
    _CfprSmDiskFileSystemTotal_Type()
)
cfprSmDiskFileSystemTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemTotal.setDescription("Cisco Firepower sm:DiskFileSystem:total managed object property")
_CfprSmDiskFileSystemUsed_Type = Gauge32
_CfprSmDiskFileSystemUsed_Object = MibTableColumn
cfprSmDiskFileSystemUsed = _CfprSmDiskFileSystemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 9, 1, 12),
    _CfprSmDiskFileSystemUsed_Type()
)
cfprSmDiskFileSystemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemUsed.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmDiskFileSystemUsed.setDescription("Cisco Firepower sm:DiskFileSystem:used managed object property")
_CfprSmEncryptedKeyTable_Object = MibTable
cfprSmEncryptedKeyTable = _CfprSmEncryptedKeyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 10)
)
if mibBuilder.loadTexts:
    cfprSmEncryptedKeyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmEncryptedKeyTable.setDescription("Cisco Firepower sm:EncryptedKey managed object table")
_CfprSmEncryptedKeyEntry_Object = MibTableRow
cfprSmEncryptedKeyEntry = _CfprSmEncryptedKeyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 10, 1)
)
cfprSmEncryptedKeyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmEncryptedKeyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmEncryptedKeyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmEncryptedKeyEntry.setDescription("Entry for the cfprSmEncryptedKeyTable table.")
_CfprSmEncryptedKeyInstanceId_Type = CfprManagedObjectId
_CfprSmEncryptedKeyInstanceId_Object = MibTableColumn
cfprSmEncryptedKeyInstanceId = _CfprSmEncryptedKeyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 10, 1, 1),
    _CfprSmEncryptedKeyInstanceId_Type()
)
cfprSmEncryptedKeyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmEncryptedKeyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmEncryptedKeyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmExternalPortLinkTable_Object = MibTable
cfprSmExternalPortLinkTable = _CfprSmExternalPortLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 11)
)
if mibBuilder.loadTexts:
    cfprSmExternalPortLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmExternalPortLinkTable.setDescription("Cisco Firepower sm:ExternalPortLink managed object table")
_CfprSmExternalPortLinkEntry_Object = MibTableRow
cfprSmExternalPortLinkEntry = _CfprSmExternalPortLinkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 11, 1)
)
cfprSmExternalPortLinkEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmExternalPortLinkInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmExternalPortLinkEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmExternalPortLinkEntry.setDescription("Entry for the cfprSmExternalPortLinkTable table.")
_CfprSmExternalPortLinkInstanceId_Type = CfprManagedObjectId
_CfprSmExternalPortLinkInstanceId_Object = MibTableColumn
cfprSmExternalPortLinkInstanceId = _CfprSmExternalPortLinkInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 11, 1, 1),
    _CfprSmExternalPortLinkInstanceId_Type()
)
cfprSmExternalPortLinkInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmExternalPortLinkInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmExternalPortLinkInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmHeartbeatTable_Object = MibTable
cfprSmHeartbeatTable = _CfprSmHeartbeatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 12)
)
if mibBuilder.loadTexts:
    cfprSmHeartbeatTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHeartbeatTable.setDescription("Cisco Firepower sm:Heartbeat managed object table")
_CfprSmHeartbeatEntry_Object = MibTableRow
cfprSmHeartbeatEntry = _CfprSmHeartbeatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 12, 1)
)
cfprSmHeartbeatEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmHeartbeatInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmHeartbeatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHeartbeatEntry.setDescription("Entry for the cfprSmHeartbeatTable table.")
_CfprSmHeartbeatInstanceId_Type = CfprManagedObjectId
_CfprSmHeartbeatInstanceId_Object = MibTableColumn
cfprSmHeartbeatInstanceId = _CfprSmHeartbeatInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 12, 1, 1),
    _CfprSmHeartbeatInstanceId_Type()
)
cfprSmHeartbeatInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmHeartbeatInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHeartbeatInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmHeartbeatConfigTable_Object = MibTable
cfprSmHeartbeatConfigTable = _CfprSmHeartbeatConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 13)
)
if mibBuilder.loadTexts:
    cfprSmHeartbeatConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHeartbeatConfigTable.setDescription("Cisco Firepower sm:HeartbeatConfig managed object table")
_CfprSmHeartbeatConfigEntry_Object = MibTableRow
cfprSmHeartbeatConfigEntry = _CfprSmHeartbeatConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 13, 1)
)
cfprSmHeartbeatConfigEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmHeartbeatConfigInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmHeartbeatConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHeartbeatConfigEntry.setDescription("Entry for the cfprSmHeartbeatConfigTable table.")
_CfprSmHeartbeatConfigInstanceId_Type = CfprManagedObjectId
_CfprSmHeartbeatConfigInstanceId_Object = MibTableColumn
cfprSmHeartbeatConfigInstanceId = _CfprSmHeartbeatConfigInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 13, 1, 1),
    _CfprSmHeartbeatConfigInstanceId_Type()
)
cfprSmHeartbeatConfigInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmHeartbeatConfigInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHeartbeatConfigInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmIPTable_Object = MibTable
cfprSmIPTable = _CfprSmIPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 14)
)
if mibBuilder.loadTexts:
    cfprSmIPTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmIPTable.setDescription("Cisco Firepower sm:IP managed object table")
_CfprSmIPEntry_Object = MibTableRow
cfprSmIPEntry = _CfprSmIPEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 14, 1)
)
cfprSmIPEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmIPInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmIPEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmIPEntry.setDescription("Entry for the cfprSmIPTable table.")
_CfprSmIPInstanceId_Type = CfprManagedObjectId
_CfprSmIPInstanceId_Object = MibTableColumn
cfprSmIPInstanceId = _CfprSmIPInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 14, 1, 1),
    _CfprSmIPInstanceId_Type()
)
cfprSmIPInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmIPInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmIPInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmIPV6Table_Object = MibTable
cfprSmIPV6Table = _CfprSmIPV6Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 15)
)
if mibBuilder.loadTexts:
    cfprSmIPV6Table.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmIPV6Table.setDescription("Cisco Firepower sm:IPV6 managed object table")
_CfprSmIPV6Entry_Object = MibTableRow
cfprSmIPV6Entry = _CfprSmIPV6Entry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 15, 1)
)
cfprSmIPV6Entry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmIPV6InstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmIPV6Entry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmIPV6Entry.setDescription("Entry for the cfprSmIPV6Table table.")
_CfprSmIPV6InstanceId_Type = CfprManagedObjectId
_CfprSmIPV6InstanceId_Object = MibTableColumn
cfprSmIPV6InstanceId = _CfprSmIPV6InstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 15, 1, 1),
    _CfprSmIPV6InstanceId_Type()
)
cfprSmIPV6InstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmIPV6InstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmIPV6InstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmKeyTable_Object = MibTable
cfprSmKeyTable = _CfprSmKeyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 16)
)
if mibBuilder.loadTexts:
    cfprSmKeyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmKeyTable.setDescription("Cisco Firepower sm:Key managed object table")
_CfprSmKeyEntry_Object = MibTableRow
cfprSmKeyEntry = _CfprSmKeyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 16, 1)
)
cfprSmKeyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmKeyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmKeyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmKeyEntry.setDescription("Entry for the cfprSmKeyTable table.")
_CfprSmKeyInstanceId_Type = CfprManagedObjectId
_CfprSmKeyInstanceId_Object = MibTableColumn
cfprSmKeyInstanceId = _CfprSmKeyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 16, 1, 1),
    _CfprSmKeyInstanceId_Type()
)
cfprSmKeyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmKeyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmKeyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLDTemplateTable_Object = MibTable
cfprSmLDTemplateTable = _CfprSmLDTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 17)
)
if mibBuilder.loadTexts:
    cfprSmLDTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLDTemplateTable.setDescription("Cisco Firepower sm:LDTemplate managed object table")
_CfprSmLDTemplateEntry_Object = MibTableRow
cfprSmLDTemplateEntry = _CfprSmLDTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 17, 1)
)
cfprSmLDTemplateEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLDTemplateInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLDTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLDTemplateEntry.setDescription("Entry for the cfprSmLDTemplateTable table.")
_CfprSmLDTemplateInstanceId_Type = CfprManagedObjectId
_CfprSmLDTemplateInstanceId_Object = MibTableColumn
cfprSmLDTemplateInstanceId = _CfprSmLDTemplateInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 17, 1, 1),
    _CfprSmLDTemplateInstanceId_Type()
)
cfprSmLDTemplateInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLDTemplateInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLDTemplateInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLogicalDeviceTable_Object = MibTable
cfprSmLogicalDeviceTable = _CfprSmLogicalDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 18)
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceTable.setDescription("Cisco Firepower sm:LogicalDevice managed object table")
_CfprSmLogicalDeviceEntry_Object = MibTableRow
cfprSmLogicalDeviceEntry = _CfprSmLogicalDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 18, 1)
)
cfprSmLogicalDeviceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLogicalDeviceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceEntry.setDescription("Entry for the cfprSmLogicalDeviceTable table.")
_CfprSmLogicalDeviceInstanceId_Type = CfprManagedObjectId
_CfprSmLogicalDeviceInstanceId_Object = MibTableColumn
cfprSmLogicalDeviceInstanceId = _CfprSmLogicalDeviceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 18, 1, 1),
    _CfprSmLogicalDeviceInstanceId_Type()
)
cfprSmLogicalDeviceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmMgmtBootstrapTable_Object = MibTable
cfprSmMgmtBootstrapTable = _CfprSmMgmtBootstrapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 19)
)
if mibBuilder.loadTexts:
    cfprSmMgmtBootstrapTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMgmtBootstrapTable.setDescription("Cisco Firepower sm:MgmtBootstrap managed object table")
_CfprSmMgmtBootstrapEntry_Object = MibTableRow
cfprSmMgmtBootstrapEntry = _CfprSmMgmtBootstrapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 19, 1)
)
cfprSmMgmtBootstrapEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmMgmtBootstrapInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmMgmtBootstrapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMgmtBootstrapEntry.setDescription("Entry for the cfprSmMgmtBootstrapTable table.")
_CfprSmMgmtBootstrapInstanceId_Type = CfprManagedObjectId
_CfprSmMgmtBootstrapInstanceId_Object = MibTableColumn
cfprSmMgmtBootstrapInstanceId = _CfprSmMgmtBootstrapInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 19, 1, 1),
    _CfprSmMgmtBootstrapInstanceId_Type()
)
cfprSmMgmtBootstrapInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmMgmtBootstrapInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMgmtBootstrapInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmMonitorTable_Object = MibTable
cfprSmMonitorTable = _CfprSmMonitorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20)
)
if mibBuilder.loadTexts:
    cfprSmMonitorTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorTable.setDescription("Cisco Firepower sm:Monitor managed object table")
_CfprSmMonitorEntry_Object = MibTableRow
cfprSmMonitorEntry = _CfprSmMonitorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1)
)
cfprSmMonitorEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmMonitorInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmMonitorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorEntry.setDescription("Entry for the cfprSmMonitorTable table.")
_CfprSmMonitorInstanceId_Type = CfprManagedObjectId
_CfprSmMonitorInstanceId_Object = MibTableColumn
cfprSmMonitorInstanceId = _CfprSmMonitorInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 1),
    _CfprSmMonitorInstanceId_Type()
)
cfprSmMonitorInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmMonitorInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmMonitorDn_Type = CfprManagedObjectDn
_CfprSmMonitorDn_Object = MibTableColumn
cfprSmMonitorDn = _CfprSmMonitorDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 2),
    _CfprSmMonitorDn_Type()
)
cfprSmMonitorDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorDn.setDescription("Cisco Firepower sm:Monitor:dn managed object property")
_CfprSmMonitorRn_Type = SnmpAdminString
_CfprSmMonitorRn_Object = MibTableColumn
cfprSmMonitorRn = _CfprSmMonitorRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 3),
    _CfprSmMonitorRn_Type()
)
cfprSmMonitorRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorRn.setDescription("Cisco Firepower sm:Monitor:rn managed object property")
_CfprSmMonitorBladeUptime_Type = SnmpAdminString
_CfprSmMonitorBladeUptime_Object = MibTableColumn
cfprSmMonitorBladeUptime = _CfprSmMonitorBladeUptime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 4),
    _CfprSmMonitorBladeUptime_Type()
)
cfprSmMonitorBladeUptime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorBladeUptime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorBladeUptime.setDescription("Cisco Firepower sm:Monitor:bladeUptime managed object property")
_CfprSmMonitorCpuTotalLoadAvg15min_Type = Integer32
_CfprSmMonitorCpuTotalLoadAvg15min_Object = MibTableColumn
cfprSmMonitorCpuTotalLoadAvg15min = _CfprSmMonitorCpuTotalLoadAvg15min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 5),
    _CfprSmMonitorCpuTotalLoadAvg15min_Type()
)
cfprSmMonitorCpuTotalLoadAvg15min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotalLoadAvg15min.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotalLoadAvg15min.setDescription("Cisco Firepower sm:Monitor:cpuTotalLoadAvg15min managed object property")
_CfprSmMonitorCpuTotalLoadAvg1min_Type = Integer32
_CfprSmMonitorCpuTotalLoadAvg1min_Object = MibTableColumn
cfprSmMonitorCpuTotalLoadAvg1min = _CfprSmMonitorCpuTotalLoadAvg1min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 6),
    _CfprSmMonitorCpuTotalLoadAvg1min_Type()
)
cfprSmMonitorCpuTotalLoadAvg1min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotalLoadAvg1min.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotalLoadAvg1min.setDescription("Cisco Firepower sm:Monitor:cpuTotalLoadAvg1min managed object property")
_CfprSmMonitorCpuTotalLoadAvg5min_Type = Integer32
_CfprSmMonitorCpuTotalLoadAvg5min_Object = MibTableColumn
cfprSmMonitorCpuTotalLoadAvg5min = _CfprSmMonitorCpuTotalLoadAvg5min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 7),
    _CfprSmMonitorCpuTotalLoadAvg5min_Type()
)
cfprSmMonitorCpuTotalLoadAvg5min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotalLoadAvg5min.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotalLoadAvg5min.setDescription("Cisco Firepower sm:Monitor:cpuTotalLoadAvg5min managed object property")
_CfprSmMonitorDiskFileSystemCount_Type = Gauge32
_CfprSmMonitorDiskFileSystemCount_Object = MibTableColumn
cfprSmMonitorDiskFileSystemCount = _CfprSmMonitorDiskFileSystemCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 8),
    _CfprSmMonitorDiskFileSystemCount_Type()
)
cfprSmMonitorDiskFileSystemCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorDiskFileSystemCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorDiskFileSystemCount.setDescription("Cisco Firepower sm:Monitor:diskFileSystemCount managed object property")
_CfprSmMonitorMemFreeKb_Type = Gauge32
_CfprSmMonitorMemFreeKb_Object = MibTableColumn
cfprSmMonitorMemFreeKb = _CfprSmMonitorMemFreeKb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 9),
    _CfprSmMonitorMemFreeKb_Type()
)
cfprSmMonitorMemFreeKb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemFreeKb.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemFreeKb.setDescription("Cisco Firepower sm:Monitor:memFreeKb managed object property")
_CfprSmMonitorMemTotalKb_Type = Gauge32
_CfprSmMonitorMemTotalKb_Object = MibTableColumn
cfprSmMonitorMemTotalKb = _CfprSmMonitorMemTotalKb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 10),
    _CfprSmMonitorMemTotalKb_Type()
)
cfprSmMonitorMemTotalKb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemTotalKb.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemTotalKb.setDescription("Cisco Firepower sm:Monitor:memTotalKb managed object property")
_CfprSmMonitorMemUsedKb_Type = Gauge32
_CfprSmMonitorMemUsedKb_Object = MibTableColumn
cfprSmMonitorMemUsedKb = _CfprSmMonitorMemUsedKb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 11),
    _CfprSmMonitorMemUsedKb_Type()
)
cfprSmMonitorMemUsedKb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemUsedKb.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemUsedKb.setDescription("Cisco Firepower sm:Monitor:memUsedKb managed object property")
_CfprSmMonitorOsVersion_Type = SnmpAdminString
_CfprSmMonitorOsVersion_Object = MibTableColumn
cfprSmMonitorOsVersion = _CfprSmMonitorOsVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 12),
    _CfprSmMonitorOsVersion_Type()
)
cfprSmMonitorOsVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorOsVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorOsVersion.setDescription("Cisco Firepower sm:Monitor:osVersion managed object property")
_CfprSmMonitorUpdateTimestamp_Type = DateAndTime
_CfprSmMonitorUpdateTimestamp_Object = MibTableColumn
cfprSmMonitorUpdateTimestamp = _CfprSmMonitorUpdateTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 13),
    _CfprSmMonitorUpdateTimestamp_Type()
)
cfprSmMonitorUpdateTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorUpdateTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorUpdateTimestamp.setDescription("Cisco Firepower sm:Monitor:updateTimestamp managed object property")
_CfprSmMonitorMemAppTotalKb_Type = Gauge32
_CfprSmMonitorMemAppTotalKb_Object = MibTableColumn
cfprSmMonitorMemAppTotalKb = _CfprSmMonitorMemAppTotalKb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 14),
    _CfprSmMonitorMemAppTotalKb_Type()
)
cfprSmMonitorMemAppTotalKb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemAppTotalKb.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemAppTotalKb.setDescription("Cisco Firepower sm:Monitor:memAppTotalKb managed object property")
_CfprSmMonitorCpuAvailable_Type = Gauge32
_CfprSmMonitorCpuAvailable_Object = MibTableColumn
cfprSmMonitorCpuAvailable = _CfprSmMonitorCpuAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 15),
    _CfprSmMonitorCpuAvailable_Type()
)
cfprSmMonitorCpuAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuAvailable.setDescription("Cisco Firepower sm:Monitor:cpuAvailable managed object property")
_CfprSmMonitorCpuTotal_Type = Gauge32
_CfprSmMonitorCpuTotal_Object = MibTableColumn
cfprSmMonitorCpuTotal = _CfprSmMonitorCpuTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 16),
    _CfprSmMonitorCpuTotal_Type()
)
cfprSmMonitorCpuTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorCpuTotal.setDescription("Cisco Firepower sm:Monitor:cpuTotal managed object property")
_CfprSmMonitorDataDiskAvailable_Type = Gauge32
_CfprSmMonitorDataDiskAvailable_Object = MibTableColumn
cfprSmMonitorDataDiskAvailable = _CfprSmMonitorDataDiskAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 17),
    _CfprSmMonitorDataDiskAvailable_Type()
)
cfprSmMonitorDataDiskAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorDataDiskAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorDataDiskAvailable.setDescription("Cisco Firepower sm:Monitor:dataDiskAvailable managed object property")
_CfprSmMonitorDataDiskTotal_Type = Gauge32
_CfprSmMonitorDataDiskTotal_Object = MibTableColumn
cfprSmMonitorDataDiskTotal = _CfprSmMonitorDataDiskTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 18),
    _CfprSmMonitorDataDiskTotal_Type()
)
cfprSmMonitorDataDiskTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorDataDiskTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorDataDiskTotal.setDescription("Cisco Firepower sm:Monitor:dataDiskTotal managed object property")
_CfprSmMonitorMemAppAvailable_Type = Gauge32
_CfprSmMonitorMemAppAvailable_Object = MibTableColumn
cfprSmMonitorMemAppAvailable = _CfprSmMonitorMemAppAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 19),
    _CfprSmMonitorMemAppAvailable_Type()
)
cfprSmMonitorMemAppAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemAppAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemAppAvailable.setDescription("Cisco Firepower sm:Monitor:memAppAvailable managed object property")
_CfprSmMonitorMemAppTotal_Type = Gauge32
_CfprSmMonitorMemAppTotal_Object = MibTableColumn
cfprSmMonitorMemAppTotal = _CfprSmMonitorMemAppTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 20),
    _CfprSmMonitorMemAppTotal_Type()
)
cfprSmMonitorMemAppTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemAppTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemAppTotal.setDescription("Cisco Firepower sm:Monitor:memAppTotal managed object property")
_CfprSmMonitorMemFree_Type = Gauge32
_CfprSmMonitorMemFree_Object = MibTableColumn
cfprSmMonitorMemFree = _CfprSmMonitorMemFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 21),
    _CfprSmMonitorMemFree_Type()
)
cfprSmMonitorMemFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemFree.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemFree.setDescription("Cisco Firepower sm:Monitor:memFree managed object property")
_CfprSmMonitorMemTotal_Type = Gauge32
_CfprSmMonitorMemTotal_Object = MibTableColumn
cfprSmMonitorMemTotal = _CfprSmMonitorMemTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 22),
    _CfprSmMonitorMemTotal_Type()
)
cfprSmMonitorMemTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemTotal.setDescription("Cisco Firepower sm:Monitor:memTotal managed object property")
_CfprSmMonitorMemUsed_Type = Gauge32
_CfprSmMonitorMemUsed_Object = MibTableColumn
cfprSmMonitorMemUsed = _CfprSmMonitorMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 23),
    _CfprSmMonitorMemUsed_Type()
)
cfprSmMonitorMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorMemUsed.setDescription("Cisco Firepower sm:Monitor:memUsed managed object property")
_CfprSmMonitorSecondaryDiskAvailable_Type = Gauge32
_CfprSmMonitorSecondaryDiskAvailable_Object = MibTableColumn
cfprSmMonitorSecondaryDiskAvailable = _CfprSmMonitorSecondaryDiskAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 24),
    _CfprSmMonitorSecondaryDiskAvailable_Type()
)
cfprSmMonitorSecondaryDiskAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorSecondaryDiskAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorSecondaryDiskAvailable.setDescription("Cisco Firepower sm:Monitor:secondaryDiskAvailable managed object property")
_CfprSmMonitorSecondaryDiskTotal_Type = Gauge32
_CfprSmMonitorSecondaryDiskTotal_Object = MibTableColumn
cfprSmMonitorSecondaryDiskTotal = _CfprSmMonitorSecondaryDiskTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 25),
    _CfprSmMonitorSecondaryDiskTotal_Type()
)
cfprSmMonitorSecondaryDiskTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorSecondaryDiskTotal.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorSecondaryDiskTotal.setDescription("Cisco Firepower sm:Monitor:secondaryDiskTotal managed object property")
_CfprSmMonitorDiskAvailForInstall_Type = Gauge32
_CfprSmMonitorDiskAvailForInstall_Object = MibTableColumn
cfprSmMonitorDiskAvailForInstall = _CfprSmMonitorDiskAvailForInstall_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 26),
    _CfprSmMonitorDiskAvailForInstall_Type()
)
cfprSmMonitorDiskAvailForInstall.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorDiskAvailForInstall.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorDiskAvailForInstall.setDescription("Cisco Firepower sm:Monitor:diskAvailForInstall managed object property")
_CfprSmMonitorLastUpdateMonoTime_Type = DateAndTime
_CfprSmMonitorLastUpdateMonoTime_Object = MibTableColumn
cfprSmMonitorLastUpdateMonoTime = _CfprSmMonitorLastUpdateMonoTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 20, 1, 27),
    _CfprSmMonitorLastUpdateMonoTime_Type()
)
cfprSmMonitorLastUpdateMonoTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprSmMonitorLastUpdateMonoTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMonitorLastUpdateMonoTime.setDescription("Cisco Firepower sm:Monitor:lastUpdateMonoTime managed object property")
_CfprSmNetMgmtBootstrapKeyEnumValueTable_Object = MibTable
cfprSmNetMgmtBootstrapKeyEnumValueTable = _CfprSmNetMgmtBootstrapKeyEnumValueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 24)
)
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyEnumValueTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyEnumValueTable.setDescription("Cisco Firepower sm:NetMgmtBootstrapKeyEnumValue managed object table")
_CfprSmNetMgmtBootstrapKeyEnumValueEntry_Object = MibTableRow
cfprSmNetMgmtBootstrapKeyEnumValueEntry = _CfprSmNetMgmtBootstrapKeyEnumValueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 24, 1)
)
cfprSmNetMgmtBootstrapKeyEnumValueEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmNetMgmtBootstrapKeyEnumValueInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyEnumValueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyEnumValueEntry.setDescription("Entry for the cfprSmNetMgmtBootstrapKeyEnumValueTable table.")
_CfprSmNetMgmtBootstrapKeyEnumValueInstanceId_Type = CfprManagedObjectId
_CfprSmNetMgmtBootstrapKeyEnumValueInstanceId_Object = MibTableColumn
cfprSmNetMgmtBootstrapKeyEnumValueInstanceId = _CfprSmNetMgmtBootstrapKeyEnumValueInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 24, 1, 1),
    _CfprSmNetMgmtBootstrapKeyEnumValueInstanceId_Type()
)
cfprSmNetMgmtBootstrapKeyEnumValueInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyEnumValueInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyEnumValueInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmNetMgmtBootstrapValueTable_Object = MibTable
cfprSmNetMgmtBootstrapValueTable = _CfprSmNetMgmtBootstrapValueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 25)
)
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapValueTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapValueTable.setDescription("Cisco Firepower sm:NetMgmtBootstrapValue managed object table")
_CfprSmNetMgmtBootstrapValueEntry_Object = MibTableRow
cfprSmNetMgmtBootstrapValueEntry = _CfprSmNetMgmtBootstrapValueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 25, 1)
)
cfprSmNetMgmtBootstrapValueEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmNetMgmtBootstrapValueInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapValueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapValueEntry.setDescription("Entry for the cfprSmNetMgmtBootstrapValueTable table.")
_CfprSmNetMgmtBootstrapValueInstanceId_Type = CfprManagedObjectId
_CfprSmNetMgmtBootstrapValueInstanceId_Object = MibTableColumn
cfprSmNetMgmtBootstrapValueInstanceId = _CfprSmNetMgmtBootstrapValueInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 25, 1, 1),
    _CfprSmNetMgmtBootstrapValueInstanceId_Type()
)
cfprSmNetMgmtBootstrapValueInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapValueInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapValueInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmPortRequirementTable_Object = MibTable
cfprSmPortRequirementTable = _CfprSmPortRequirementTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 26)
)
if mibBuilder.loadTexts:
    cfprSmPortRequirementTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPortRequirementTable.setDescription("Cisco Firepower sm:PortRequirement managed object table")
_CfprSmPortRequirementEntry_Object = MibTableRow
cfprSmPortRequirementEntry = _CfprSmPortRequirementEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 26, 1)
)
cfprSmPortRequirementEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmPortRequirementInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmPortRequirementEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPortRequirementEntry.setDescription("Entry for the cfprSmPortRequirementTable table.")
_CfprSmPortRequirementInstanceId_Type = CfprManagedObjectId
_CfprSmPortRequirementInstanceId_Object = MibTableColumn
cfprSmPortRequirementInstanceId = _CfprSmPortRequirementInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 26, 1, 1),
    _CfprSmPortRequirementInstanceId_Type()
)
cfprSmPortRequirementInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmPortRequirementInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPortRequirementInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmPortSubTypeTable_Object = MibTable
cfprSmPortSubTypeTable = _CfprSmPortSubTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 27)
)
if mibBuilder.loadTexts:
    cfprSmPortSubTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPortSubTypeTable.setDescription("Cisco Firepower sm:PortSubType managed object table")
_CfprSmPortSubTypeEntry_Object = MibTableRow
cfprSmPortSubTypeEntry = _CfprSmPortSubTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 27, 1)
)
cfprSmPortSubTypeEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmPortSubTypeInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmPortSubTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPortSubTypeEntry.setDescription("Entry for the cfprSmPortSubTypeTable table.")
_CfprSmPortSubTypeInstanceId_Type = CfprManagedObjectId
_CfprSmPortSubTypeInstanceId_Object = MibTableColumn
cfprSmPortSubTypeInstanceId = _CfprSmPortSubTypeInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 27, 1, 1),
    _CfprSmPortSubTypeInstanceId_Type()
)
cfprSmPortSubTypeInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmPortSubTypeInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPortSubTypeInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmResourceTable_Object = MibTable
cfprSmResourceTable = _CfprSmResourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 28)
)
if mibBuilder.loadTexts:
    cfprSmResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmResourceTable.setDescription("Cisco Firepower sm:Resource managed object table")
_CfprSmResourceEntry_Object = MibTableRow
cfprSmResourceEntry = _CfprSmResourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 28, 1)
)
cfprSmResourceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmResourceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmResourceEntry.setDescription("Entry for the cfprSmResourceTable table.")
_CfprSmResourceInstanceId_Type = CfprManagedObjectId
_CfprSmResourceInstanceId_Object = MibTableColumn
cfprSmResourceInstanceId = _CfprSmResourceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 28, 1, 1),
    _CfprSmResourceInstanceId_Type()
)
cfprSmResourceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmResourceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmResourceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmSecSvcTable_Object = MibTable
cfprSmSecSvcTable = _CfprSmSecSvcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 29)
)
if mibBuilder.loadTexts:
    cfprSmSecSvcTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSecSvcTable.setDescription("Cisco Firepower sm:SecSvc managed object table")
_CfprSmSecSvcEntry_Object = MibTableRow
cfprSmSecSvcEntry = _CfprSmSecSvcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 29, 1)
)
cfprSmSecSvcEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmSecSvcInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmSecSvcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSecSvcEntry.setDescription("Entry for the cfprSmSecSvcTable table.")
_CfprSmSecSvcInstanceId_Type = CfprManagedObjectId
_CfprSmSecSvcInstanceId_Object = MibTableColumn
cfprSmSecSvcInstanceId = _CfprSmSecSvcInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 29, 1, 1),
    _CfprSmSecSvcInstanceId_Type()
)
cfprSmSecSvcInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmSecSvcInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSecSvcInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmSlotTable_Object = MibTable
cfprSmSlotTable = _CfprSmSlotTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 33)
)
if mibBuilder.loadTexts:
    cfprSmSlotTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSlotTable.setDescription("Cisco Firepower sm:Slot managed object table")
_CfprSmSlotEntry_Object = MibTableRow
cfprSmSlotEntry = _CfprSmSlotEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 33, 1)
)
cfprSmSlotEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmSlotInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmSlotEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSlotEntry.setDescription("Entry for the cfprSmSlotTable table.")
_CfprSmSlotInstanceId_Type = CfprManagedObjectId
_CfprSmSlotInstanceId_Object = MibTableColumn
cfprSmSlotInstanceId = _CfprSmSlotInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 33, 1, 1),
    _CfprSmSlotInstanceId_Type()
)
cfprSmSlotInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmSlotInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSlotInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmSystemMacTable_Object = MibTable
cfprSmSystemMacTable = _CfprSmSystemMacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 34)
)
if mibBuilder.loadTexts:
    cfprSmSystemMacTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSystemMacTable.setDescription("Cisco Firepower sm:SystemMac managed object table")
_CfprSmSystemMacEntry_Object = MibTableRow
cfprSmSystemMacEntry = _CfprSmSystemMacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 34, 1)
)
cfprSmSystemMacEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmSystemMacInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmSystemMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSystemMacEntry.setDescription("Entry for the cfprSmSystemMacTable table.")
_CfprSmSystemMacInstanceId_Type = CfprManagedObjectId
_CfprSmSystemMacInstanceId_Object = MibTableColumn
cfprSmSystemMacInstanceId = _CfprSmSystemMacInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 34, 1, 1),
    _CfprSmSystemMacInstanceId_Type()
)
cfprSmSystemMacInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmSystemMacInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSystemMacInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmTemplateAppTable_Object = MibTable
cfprSmTemplateAppTable = _CfprSmTemplateAppTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 35)
)
if mibBuilder.loadTexts:
    cfprSmTemplateAppTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmTemplateAppTable.setDescription("Cisco Firepower sm:TemplateApp managed object table")
_CfprSmTemplateAppEntry_Object = MibTableRow
cfprSmTemplateAppEntry = _CfprSmTemplateAppEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 35, 1)
)
cfprSmTemplateAppEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmTemplateAppInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmTemplateAppEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmTemplateAppEntry.setDescription("Entry for the cfprSmTemplateAppTable table.")
_CfprSmTemplateAppInstanceId_Type = CfprManagedObjectId
_CfprSmTemplateAppInstanceId_Object = MibTableColumn
cfprSmTemplateAppInstanceId = _CfprSmTemplateAppInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 35, 1, 1),
    _CfprSmTemplateAppInstanceId_Type()
)
cfprSmTemplateAppInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmTemplateAppInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmTemplateAppInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmUserMacTable_Object = MibTable
cfprSmUserMacTable = _CfprSmUserMacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 36)
)
if mibBuilder.loadTexts:
    cfprSmUserMacTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUserMacTable.setDescription("Cisco Firepower sm:UserMac managed object table")
_CfprSmUserMacEntry_Object = MibTableRow
cfprSmUserMacEntry = _CfprSmUserMacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 36, 1)
)
cfprSmUserMacEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmUserMacInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmUserMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUserMacEntry.setDescription("Entry for the cfprSmUserMacTable table.")
_CfprSmUserMacInstanceId_Type = CfprManagedObjectId
_CfprSmUserMacInstanceId_Object = MibTableColumn
cfprSmUserMacInstanceId = _CfprSmUserMacInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 36, 1, 1),
    _CfprSmUserMacInstanceId_Type()
)
cfprSmUserMacInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmUserMacInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUserMacInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppInfoTable_Object = MibTable
cfprSmAppInfoTable = _CfprSmAppInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 37)
)
if mibBuilder.loadTexts:
    cfprSmAppInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInfoTable.setDescription("Cisco Firepower sm:AppInfo managed object table")
_CfprSmAppInfoEntry_Object = MibTableRow
cfprSmAppInfoEntry = _CfprSmAppInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 37, 1)
)
cfprSmAppInfoEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppInfoInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInfoEntry.setDescription("Entry for the cfprSmAppInfoTable table.")
_CfprSmAppInfoInstanceId_Type = CfprManagedObjectId
_CfprSmAppInfoInstanceId_Object = MibTableColumn
cfprSmAppInfoInstanceId = _CfprSmAppInfoInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 37, 1, 1),
    _CfprSmAppInfoInstanceId_Type()
)
cfprSmAppInfoInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppInfoInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInfoInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppInstance2Table_Object = MibTable
cfprSmAppInstance2Table = _CfprSmAppInstance2Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 38)
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2Table.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2Table.setDescription("Cisco Firepower sm:AppInstance2 managed object table")
_CfprSmAppInstance2Entry_Object = MibTableRow
cfprSmAppInstance2Entry = _CfprSmAppInstance2Entry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 38, 1)
)
cfprSmAppInstance2Entry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppInstance2InstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2Entry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2Entry.setDescription("Entry for the cfprSmAppInstance2Table table.")
_CfprSmAppInstance2InstanceId_Type = CfprManagedObjectId
_CfprSmAppInstance2InstanceId_Object = MibTableColumn
cfprSmAppInstance2InstanceId = _CfprSmAppInstance2InstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 38, 1, 1),
    _CfprSmAppInstance2InstanceId_Type()
)
cfprSmAppInstance2InstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppInstance2InstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2InstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppInstance2FsmTable_Object = MibTable
cfprSmAppInstance2FsmTable = _CfprSmAppInstance2FsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 39)
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTable.setDescription("Cisco Firepower sm:AppInstance2Fsm managed object table")
_CfprSmAppInstance2FsmEntry_Object = MibTableRow
cfprSmAppInstance2FsmEntry = _CfprSmAppInstance2FsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 39, 1)
)
cfprSmAppInstance2FsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppInstance2FsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmEntry.setDescription("Entry for the cfprSmAppInstance2FsmTable table.")
_CfprSmAppInstance2FsmInstanceId_Type = CfprManagedObjectId
_CfprSmAppInstance2FsmInstanceId_Object = MibTableColumn
cfprSmAppInstance2FsmInstanceId = _CfprSmAppInstance2FsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 39, 1, 1),
    _CfprSmAppInstance2FsmInstanceId_Type()
)
cfprSmAppInstance2FsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppInstance2FsmStageTable_Object = MibTable
cfprSmAppInstance2FsmStageTable = _CfprSmAppInstance2FsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 40)
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmStageTable.setDescription("Cisco Firepower sm:AppInstance2FsmStage managed object table")
_CfprSmAppInstance2FsmStageEntry_Object = MibTableRow
cfprSmAppInstance2FsmStageEntry = _CfprSmAppInstance2FsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 40, 1)
)
cfprSmAppInstance2FsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppInstance2FsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmStageEntry.setDescription("Entry for the cfprSmAppInstance2FsmStageTable table.")
_CfprSmAppInstance2FsmStageInstanceId_Type = CfprManagedObjectId
_CfprSmAppInstance2FsmStageInstanceId_Object = MibTableColumn
cfprSmAppInstance2FsmStageInstanceId = _CfprSmAppInstance2FsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 40, 1, 1),
    _CfprSmAppInstance2FsmStageInstanceId_Type()
)
cfprSmAppInstance2FsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppInstance2FsmTaskTable_Object = MibTable
cfprSmAppInstance2FsmTaskTable = _CfprSmAppInstance2FsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 41)
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTaskTable.setDescription("Cisco Firepower sm:AppInstance2FsmTask managed object table")
_CfprSmAppInstance2FsmTaskEntry_Object = MibTableRow
cfprSmAppInstance2FsmTaskEntry = _CfprSmAppInstance2FsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 41, 1)
)
cfprSmAppInstance2FsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppInstance2FsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTaskEntry.setDescription("Entry for the cfprSmAppInstance2FsmTaskTable table.")
_CfprSmAppInstance2FsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSmAppInstance2FsmTaskInstanceId_Object = MibTableColumn
cfprSmAppInstance2FsmTaskInstanceId = _CfprSmAppInstance2FsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 41, 1, 1),
    _CfprSmAppInstance2FsmTaskInstanceId_Type()
)
cfprSmAppInstance2FsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppInstance2FsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppRscProfListTable_Object = MibTable
cfprSmAppRscProfListTable = _CfprSmAppRscProfListTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 42)
)
if mibBuilder.loadTexts:
    cfprSmAppRscProfListTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppRscProfListTable.setDescription("Cisco Firepower sm:AppRscProfList managed object table")
_CfprSmAppRscProfListEntry_Object = MibTableRow
cfprSmAppRscProfListEntry = _CfprSmAppRscProfListEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 42, 1)
)
cfprSmAppRscProfListEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppRscProfListInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppRscProfListEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppRscProfListEntry.setDescription("Entry for the cfprSmAppRscProfListTable table.")
_CfprSmAppRscProfListInstanceId_Type = CfprManagedObjectId
_CfprSmAppRscProfListInstanceId_Object = MibTableColumn
cfprSmAppRscProfListInstanceId = _CfprSmAppRscProfListInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 42, 1, 1),
    _CfprSmAppRscProfListInstanceId_Type()
)
cfprSmAppRscProfListInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppRscProfListInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppRscProfListInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAppRscProfileTable_Object = MibTable
cfprSmAppRscProfileTable = _CfprSmAppRscProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 43)
)
if mibBuilder.loadTexts:
    cfprSmAppRscProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppRscProfileTable.setDescription("Cisco Firepower sm:AppRscProfile managed object table")
_CfprSmAppRscProfileEntry_Object = MibTableRow
cfprSmAppRscProfileEntry = _CfprSmAppRscProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 43, 1)
)
cfprSmAppRscProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAppRscProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAppRscProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppRscProfileEntry.setDescription("Entry for the cfprSmAppRscProfileTable table.")
_CfprSmAppRscProfileInstanceId_Type = CfprManagedObjectId
_CfprSmAppRscProfileInstanceId_Object = MibTableColumn
cfprSmAppRscProfileInstanceId = _CfprSmAppRscProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 43, 1, 1),
    _CfprSmAppRscProfileInstanceId_Type()
)
cfprSmAppRscProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAppRscProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAppRscProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmAutoMacPoolTable_Object = MibTable
cfprSmAutoMacPoolTable = _CfprSmAutoMacPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 44)
)
if mibBuilder.loadTexts:
    cfprSmAutoMacPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAutoMacPoolTable.setDescription("Cisco Firepower sm:AutoMacPool managed object table")
_CfprSmAutoMacPoolEntry_Object = MibTableRow
cfprSmAutoMacPoolEntry = _CfprSmAutoMacPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 44, 1)
)
cfprSmAutoMacPoolEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmAutoMacPoolInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmAutoMacPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAutoMacPoolEntry.setDescription("Entry for the cfprSmAutoMacPoolTable table.")
_CfprSmAutoMacPoolInstanceId_Type = CfprManagedObjectId
_CfprSmAutoMacPoolInstanceId_Object = MibTableColumn
cfprSmAutoMacPoolInstanceId = _CfprSmAutoMacPoolInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 44, 1, 1),
    _CfprSmAutoMacPoolInstanceId_Type()
)
cfprSmAutoMacPoolInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmAutoMacPoolInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmAutoMacPoolInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmBatchHeartbeatTable_Object = MibTable
cfprSmBatchHeartbeatTable = _CfprSmBatchHeartbeatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 45)
)
if mibBuilder.loadTexts:
    cfprSmBatchHeartbeatTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmBatchHeartbeatTable.setDescription("Cisco Firepower sm:BatchHeartbeat managed object table")
_CfprSmBatchHeartbeatEntry_Object = MibTableRow
cfprSmBatchHeartbeatEntry = _CfprSmBatchHeartbeatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 45, 1)
)
cfprSmBatchHeartbeatEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmBatchHeartbeatInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmBatchHeartbeatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmBatchHeartbeatEntry.setDescription("Entry for the cfprSmBatchHeartbeatTable table.")
_CfprSmBatchHeartbeatInstanceId_Type = CfprManagedObjectId
_CfprSmBatchHeartbeatInstanceId_Object = MibTableColumn
cfprSmBatchHeartbeatInstanceId = _CfprSmBatchHeartbeatInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 45, 1, 1),
    _CfprSmBatchHeartbeatInstanceId_Type()
)
cfprSmBatchHeartbeatInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmBatchHeartbeatInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmBatchHeartbeatInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmCloudConnectorTable_Object = MibTable
cfprSmCloudConnectorTable = _CfprSmCloudConnectorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 46)
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorTable.setDescription("Cisco Firepower sm:CloudConnector managed object table")
_CfprSmCloudConnectorEntry_Object = MibTableRow
cfprSmCloudConnectorEntry = _CfprSmCloudConnectorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 46, 1)
)
cfprSmCloudConnectorEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmCloudConnectorInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorEntry.setDescription("Entry for the cfprSmCloudConnectorTable table.")
_CfprSmCloudConnectorInstanceId_Type = CfprManagedObjectId
_CfprSmCloudConnectorInstanceId_Object = MibTableColumn
cfprSmCloudConnectorInstanceId = _CfprSmCloudConnectorInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 46, 1, 1),
    _CfprSmCloudConnectorInstanceId_Type()
)
cfprSmCloudConnectorInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmCloudConnectorFsmTable_Object = MibTable
cfprSmCloudConnectorFsmTable = _CfprSmCloudConnectorFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 47)
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTable.setDescription("Cisco Firepower sm:CloudConnectorFsm managed object table")
_CfprSmCloudConnectorFsmEntry_Object = MibTableRow
cfprSmCloudConnectorFsmEntry = _CfprSmCloudConnectorFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 47, 1)
)
cfprSmCloudConnectorFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmCloudConnectorFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmEntry.setDescription("Entry for the cfprSmCloudConnectorFsmTable table.")
_CfprSmCloudConnectorFsmInstanceId_Type = CfprManagedObjectId
_CfprSmCloudConnectorFsmInstanceId_Object = MibTableColumn
cfprSmCloudConnectorFsmInstanceId = _CfprSmCloudConnectorFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 47, 1, 1),
    _CfprSmCloudConnectorFsmInstanceId_Type()
)
cfprSmCloudConnectorFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmCloudConnectorFsmStageTable_Object = MibTable
cfprSmCloudConnectorFsmStageTable = _CfprSmCloudConnectorFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 48)
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmStageTable.setDescription("Cisco Firepower sm:CloudConnectorFsmStage managed object table")
_CfprSmCloudConnectorFsmStageEntry_Object = MibTableRow
cfprSmCloudConnectorFsmStageEntry = _CfprSmCloudConnectorFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 48, 1)
)
cfprSmCloudConnectorFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmCloudConnectorFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmStageEntry.setDescription("Entry for the cfprSmCloudConnectorFsmStageTable table.")
_CfprSmCloudConnectorFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSmCloudConnectorFsmStageInstanceId_Object = MibTableColumn
cfprSmCloudConnectorFsmStageInstanceId = _CfprSmCloudConnectorFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 48, 1, 1),
    _CfprSmCloudConnectorFsmStageInstanceId_Type()
)
cfprSmCloudConnectorFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmCloudConnectorFsmTaskTable_Object = MibTable
cfprSmCloudConnectorFsmTaskTable = _CfprSmCloudConnectorFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 49)
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTaskTable.setDescription("Cisco Firepower sm:CloudConnectorFsmTask managed object table")
_CfprSmCloudConnectorFsmTaskEntry_Object = MibTableRow
cfprSmCloudConnectorFsmTaskEntry = _CfprSmCloudConnectorFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 49, 1)
)
cfprSmCloudConnectorFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmCloudConnectorFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTaskEntry.setDescription("Entry for the cfprSmCloudConnectorFsmTaskTable table.")
_CfprSmCloudConnectorFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSmCloudConnectorFsmTaskInstanceId_Object = MibTableColumn
cfprSmCloudConnectorFsmTaskInstanceId = _CfprSmCloudConnectorFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 49, 1, 1),
    _CfprSmCloudConnectorFsmTaskInstanceId_Type()
)
cfprSmCloudConnectorFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCloudConnectorFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmCompatibilityMatrixTable_Object = MibTable
cfprSmCompatibilityMatrixTable = _CfprSmCompatibilityMatrixTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 50)
)
if mibBuilder.loadTexts:
    cfprSmCompatibilityMatrixTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCompatibilityMatrixTable.setDescription("Cisco Firepower sm:CompatibilityMatrix managed object table")
_CfprSmCompatibilityMatrixEntry_Object = MibTableRow
cfprSmCompatibilityMatrixEntry = _CfprSmCompatibilityMatrixEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 50, 1)
)
cfprSmCompatibilityMatrixEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmCompatibilityMatrixInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmCompatibilityMatrixEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCompatibilityMatrixEntry.setDescription("Entry for the cfprSmCompatibilityMatrixTable table.")
_CfprSmCompatibilityMatrixInstanceId_Type = CfprManagedObjectId
_CfprSmCompatibilityMatrixInstanceId_Object = MibTableColumn
cfprSmCompatibilityMatrixInstanceId = _CfprSmCompatibilityMatrixInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 50, 1, 1),
    _CfprSmCompatibilityMatrixInstanceId_Type()
)
cfprSmCompatibilityMatrixInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmCompatibilityMatrixInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmCompatibilityMatrixInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmConfigIssueTable_Object = MibTable
cfprSmConfigIssueTable = _CfprSmConfigIssueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 51)
)
if mibBuilder.loadTexts:
    cfprSmConfigIssueTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmConfigIssueTable.setDescription("Cisco Firepower sm:ConfigIssue managed object table")
_CfprSmConfigIssueEntry_Object = MibTableRow
cfprSmConfigIssueEntry = _CfprSmConfigIssueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 51, 1)
)
cfprSmConfigIssueEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmConfigIssueInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmConfigIssueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmConfigIssueEntry.setDescription("Entry for the cfprSmConfigIssueTable table.")
_CfprSmConfigIssueInstanceId_Type = CfprManagedObjectId
_CfprSmConfigIssueInstanceId_Object = MibTableColumn
cfprSmConfigIssueInstanceId = _CfprSmConfigIssueInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 51, 1, 1),
    _CfprSmConfigIssueInstanceId_Type()
)
cfprSmConfigIssueInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmConfigIssueInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmConfigIssueInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmErrorTable_Object = MibTable
cfprSmErrorTable = _CfprSmErrorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 52)
)
if mibBuilder.loadTexts:
    cfprSmErrorTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmErrorTable.setDescription("Cisco Firepower sm:Error managed object table")
_CfprSmErrorEntry_Object = MibTableRow
cfprSmErrorEntry = _CfprSmErrorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 52, 1)
)
cfprSmErrorEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmErrorInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmErrorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmErrorEntry.setDescription("Entry for the cfprSmErrorTable table.")
_CfprSmErrorInstanceId_Type = CfprManagedObjectId
_CfprSmErrorInstanceId_Object = MibTableColumn
cfprSmErrorInstanceId = _CfprSmErrorInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 52, 1, 1),
    _CfprSmErrorInstanceId_Type()
)
cfprSmErrorInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmErrorInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmErrorInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmHotfixTable_Object = MibTable
cfprSmHotfixTable = _CfprSmHotfixTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 53)
)
if mibBuilder.loadTexts:
    cfprSmHotfixTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHotfixTable.setDescription("Cisco Firepower sm:Hotfix managed object table")
_CfprSmHotfixEntry_Object = MibTableRow
cfprSmHotfixEntry = _CfprSmHotfixEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 53, 1)
)
cfprSmHotfixEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmHotfixInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmHotfixEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHotfixEntry.setDescription("Entry for the cfprSmHotfixTable table.")
_CfprSmHotfixInstanceId_Type = CfprManagedObjectId
_CfprSmHotfixInstanceId_Object = MibTableColumn
cfprSmHotfixInstanceId = _CfprSmHotfixInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 53, 1, 1),
    _CfprSmHotfixInstanceId_Type()
)
cfprSmHotfixInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmHotfixInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHotfixInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLicenseDeviceTable_Object = MibTable
cfprSmLicenseDeviceTable = _CfprSmLicenseDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 54)
)
if mibBuilder.loadTexts:
    cfprSmLicenseDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseDeviceTable.setDescription("Cisco Firepower sm:LicenseDevice managed object table")
_CfprSmLicenseDeviceEntry_Object = MibTableRow
cfprSmLicenseDeviceEntry = _CfprSmLicenseDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 54, 1)
)
cfprSmLicenseDeviceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLicenseDeviceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLicenseDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseDeviceEntry.setDescription("Entry for the cfprSmLicenseDeviceTable table.")
_CfprSmLicenseDeviceInstanceId_Type = CfprManagedObjectId
_CfprSmLicenseDeviceInstanceId_Object = MibTableColumn
cfprSmLicenseDeviceInstanceId = _CfprSmLicenseDeviceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 54, 1, 1),
    _CfprSmLicenseDeviceInstanceId_Type()
)
cfprSmLicenseDeviceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLicenseDeviceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseDeviceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLicenseFileTable_Object = MibTable
cfprSmLicenseFileTable = _CfprSmLicenseFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 55)
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileTable.setDescription("Cisco Firepower sm:LicenseFile managed object table")
_CfprSmLicenseFileEntry_Object = MibTableRow
cfprSmLicenseFileEntry = _CfprSmLicenseFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 55, 1)
)
cfprSmLicenseFileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLicenseFileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileEntry.setDescription("Entry for the cfprSmLicenseFileTable table.")
_CfprSmLicenseFileInstanceId_Type = CfprManagedObjectId
_CfprSmLicenseFileInstanceId_Object = MibTableColumn
cfprSmLicenseFileInstanceId = _CfprSmLicenseFileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 55, 1, 1),
    _CfprSmLicenseFileInstanceId_Type()
)
cfprSmLicenseFileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLicenseFileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLicenseFileFsmTable_Object = MibTable
cfprSmLicenseFileFsmTable = _CfprSmLicenseFileFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 56)
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTable.setDescription("Cisco Firepower sm:LicenseFileFsm managed object table")
_CfprSmLicenseFileFsmEntry_Object = MibTableRow
cfprSmLicenseFileFsmEntry = _CfprSmLicenseFileFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 56, 1)
)
cfprSmLicenseFileFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLicenseFileFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmEntry.setDescription("Entry for the cfprSmLicenseFileFsmTable table.")
_CfprSmLicenseFileFsmInstanceId_Type = CfprManagedObjectId
_CfprSmLicenseFileFsmInstanceId_Object = MibTableColumn
cfprSmLicenseFileFsmInstanceId = _CfprSmLicenseFileFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 56, 1, 1),
    _CfprSmLicenseFileFsmInstanceId_Type()
)
cfprSmLicenseFileFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLicenseFileFsmStageTable_Object = MibTable
cfprSmLicenseFileFsmStageTable = _CfprSmLicenseFileFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 57)
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmStageTable.setDescription("Cisco Firepower sm:LicenseFileFsmStage managed object table")
_CfprSmLicenseFileFsmStageEntry_Object = MibTableRow
cfprSmLicenseFileFsmStageEntry = _CfprSmLicenseFileFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 57, 1)
)
cfprSmLicenseFileFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLicenseFileFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmStageEntry.setDescription("Entry for the cfprSmLicenseFileFsmStageTable table.")
_CfprSmLicenseFileFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSmLicenseFileFsmStageInstanceId_Object = MibTableColumn
cfprSmLicenseFileFsmStageInstanceId = _CfprSmLicenseFileFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 57, 1, 1),
    _CfprSmLicenseFileFsmStageInstanceId_Type()
)
cfprSmLicenseFileFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLicenseFileFsmTaskTable_Object = MibTable
cfprSmLicenseFileFsmTaskTable = _CfprSmLicenseFileFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 58)
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTaskTable.setDescription("Cisco Firepower sm:LicenseFileFsmTask managed object table")
_CfprSmLicenseFileFsmTaskEntry_Object = MibTableRow
cfprSmLicenseFileFsmTaskEntry = _CfprSmLicenseFileFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 58, 1)
)
cfprSmLicenseFileFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLicenseFileFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTaskEntry.setDescription("Entry for the cfprSmLicenseFileFsmTaskTable table.")
_CfprSmLicenseFileFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSmLicenseFileFsmTaskInstanceId_Object = MibTableColumn
cfprSmLicenseFileFsmTaskInstanceId = _CfprSmLicenseFileFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 58, 1, 1),
    _CfprSmLicenseFileFsmTaskInstanceId_Type()
)
cfprSmLicenseFileFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLicenseFileFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLogicalDeviceFsmTable_Object = MibTable
cfprSmLogicalDeviceFsmTable = _CfprSmLogicalDeviceFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 59)
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTable.setDescription("Cisco Firepower sm:LogicalDeviceFsm managed object table")
_CfprSmLogicalDeviceFsmEntry_Object = MibTableRow
cfprSmLogicalDeviceFsmEntry = _CfprSmLogicalDeviceFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 59, 1)
)
cfprSmLogicalDeviceFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLogicalDeviceFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmEntry.setDescription("Entry for the cfprSmLogicalDeviceFsmTable table.")
_CfprSmLogicalDeviceFsmInstanceId_Type = CfprManagedObjectId
_CfprSmLogicalDeviceFsmInstanceId_Object = MibTableColumn
cfprSmLogicalDeviceFsmInstanceId = _CfprSmLogicalDeviceFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 59, 1, 1),
    _CfprSmLogicalDeviceFsmInstanceId_Type()
)
cfprSmLogicalDeviceFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLogicalDeviceFsmStageTable_Object = MibTable
cfprSmLogicalDeviceFsmStageTable = _CfprSmLogicalDeviceFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 60)
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmStageTable.setDescription("Cisco Firepower sm:LogicalDeviceFsmStage managed object table")
_CfprSmLogicalDeviceFsmStageEntry_Object = MibTableRow
cfprSmLogicalDeviceFsmStageEntry = _CfprSmLogicalDeviceFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 60, 1)
)
cfprSmLogicalDeviceFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLogicalDeviceFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmStageEntry.setDescription("Entry for the cfprSmLogicalDeviceFsmStageTable table.")
_CfprSmLogicalDeviceFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSmLogicalDeviceFsmStageInstanceId_Object = MibTableColumn
cfprSmLogicalDeviceFsmStageInstanceId = _CfprSmLogicalDeviceFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 60, 1, 1),
    _CfprSmLogicalDeviceFsmStageInstanceId_Type()
)
cfprSmLogicalDeviceFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmLogicalDeviceFsmTaskTable_Object = MibTable
cfprSmLogicalDeviceFsmTaskTable = _CfprSmLogicalDeviceFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 61)
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTaskTable.setDescription("Cisco Firepower sm:LogicalDeviceFsmTask managed object table")
_CfprSmLogicalDeviceFsmTaskEntry_Object = MibTableRow
cfprSmLogicalDeviceFsmTaskEntry = _CfprSmLogicalDeviceFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 61, 1)
)
cfprSmLogicalDeviceFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmLogicalDeviceFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTaskEntry.setDescription("Entry for the cfprSmLogicalDeviceFsmTaskTable table.")
_CfprSmLogicalDeviceFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSmLogicalDeviceFsmTaskInstanceId_Object = MibTableColumn
cfprSmLogicalDeviceFsmTaskInstanceId = _CfprSmLogicalDeviceFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 61, 1, 1),
    _CfprSmLogicalDeviceFsmTaskInstanceId_Type()
)
cfprSmLogicalDeviceFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmLogicalDeviceFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmMacItemTable_Object = MibTable
cfprSmMacItemTable = _CfprSmMacItemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 62)
)
if mibBuilder.loadTexts:
    cfprSmMacItemTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMacItemTable.setDescription("Cisco Firepower sm:MacItem managed object table")
_CfprSmMacItemEntry_Object = MibTableRow
cfprSmMacItemEntry = _CfprSmMacItemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 62, 1)
)
cfprSmMacItemEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmMacItemInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmMacItemEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMacItemEntry.setDescription("Entry for the cfprSmMacItemTable table.")
_CfprSmMacItemInstanceId_Type = CfprManagedObjectId
_CfprSmMacItemInstanceId_Object = MibTableColumn
cfprSmMacItemInstanceId = _CfprSmMacItemInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 62, 1, 1),
    _CfprSmMacItemInstanceId_Type()
)
cfprSmMacItemInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmMacItemInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmMacItemInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmNetMgmtBootstrapKeyLimitsTable_Object = MibTable
cfprSmNetMgmtBootstrapKeyLimitsTable = _CfprSmNetMgmtBootstrapKeyLimitsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 63)
)
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyLimitsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyLimitsTable.setDescription("Cisco Firepower sm:NetMgmtBootstrapKeyLimits managed object table")
_CfprSmNetMgmtBootstrapKeyLimitsEntry_Object = MibTableRow
cfprSmNetMgmtBootstrapKeyLimitsEntry = _CfprSmNetMgmtBootstrapKeyLimitsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 63, 1)
)
cfprSmNetMgmtBootstrapKeyLimitsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmNetMgmtBootstrapKeyLimitsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyLimitsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyLimitsEntry.setDescription("Entry for the cfprSmNetMgmtBootstrapKeyLimitsTable table.")
_CfprSmNetMgmtBootstrapKeyLimitsInstanceId_Type = CfprManagedObjectId
_CfprSmNetMgmtBootstrapKeyLimitsInstanceId_Object = MibTableColumn
cfprSmNetMgmtBootstrapKeyLimitsInstanceId = _CfprSmNetMgmtBootstrapKeyLimitsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 63, 1, 1),
    _CfprSmNetMgmtBootstrapKeyLimitsInstanceId_Type()
)
cfprSmNetMgmtBootstrapKeyLimitsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyLimitsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmNetMgmtBootstrapKeyLimitsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmPreRequisiteTable_Object = MibTable
cfprSmPreRequisiteTable = _CfprSmPreRequisiteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 64)
)
if mibBuilder.loadTexts:
    cfprSmPreRequisiteTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPreRequisiteTable.setDescription("Cisco Firepower sm:PreRequisite managed object table")
_CfprSmPreRequisiteEntry_Object = MibTableRow
cfprSmPreRequisiteEntry = _CfprSmPreRequisiteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 64, 1)
)
cfprSmPreRequisiteEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmPreRequisiteInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmPreRequisiteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPreRequisiteEntry.setDescription("Entry for the cfprSmPreRequisiteTable table.")
_CfprSmPreRequisiteInstanceId_Type = CfprManagedObjectId
_CfprSmPreRequisiteInstanceId_Object = MibTableColumn
cfprSmPreRequisiteInstanceId = _CfprSmPreRequisiteInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 64, 1, 1),
    _CfprSmPreRequisiteInstanceId_Type()
)
cfprSmPreRequisiteInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmPreRequisiteInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmPreRequisiteInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmReplyInterfaceCfgTable_Object = MibTable
cfprSmReplyInterfaceCfgTable = _CfprSmReplyInterfaceCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 65)
)
if mibBuilder.loadTexts:
    cfprSmReplyInterfaceCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmReplyInterfaceCfgTable.setDescription("Cisco Firepower sm:ReplyInterfaceCfg managed object table")
_CfprSmReplyInterfaceCfgEntry_Object = MibTableRow
cfprSmReplyInterfaceCfgEntry = _CfprSmReplyInterfaceCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 65, 1)
)
cfprSmReplyInterfaceCfgEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmReplyInterfaceCfgInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmReplyInterfaceCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmReplyInterfaceCfgEntry.setDescription("Entry for the cfprSmReplyInterfaceCfgTable table.")
_CfprSmReplyInterfaceCfgInstanceId_Type = CfprManagedObjectId
_CfprSmReplyInterfaceCfgInstanceId_Object = MibTableColumn
cfprSmReplyInterfaceCfgInstanceId = _CfprSmReplyInterfaceCfgInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 65, 1, 1),
    _CfprSmReplyInterfaceCfgInstanceId_Type()
)
cfprSmReplyInterfaceCfgInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmReplyInterfaceCfgInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmReplyInterfaceCfgInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmSupportedHardwareTable_Object = MibTable
cfprSmSupportedHardwareTable = _CfprSmSupportedHardwareTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 66)
)
if mibBuilder.loadTexts:
    cfprSmSupportedHardwareTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSupportedHardwareTable.setDescription("Cisco Firepower sm:SupportedHardware managed object table")
_CfprSmSupportedHardwareEntry_Object = MibTableRow
cfprSmSupportedHardwareEntry = _CfprSmSupportedHardwareEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 66, 1)
)
cfprSmSupportedHardwareEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmSupportedHardwareInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmSupportedHardwareEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSupportedHardwareEntry.setDescription("Entry for the cfprSmSupportedHardwareTable table.")
_CfprSmSupportedHardwareInstanceId_Type = CfprManagedObjectId
_CfprSmSupportedHardwareInstanceId_Object = MibTableColumn
cfprSmSupportedHardwareInstanceId = _CfprSmSupportedHardwareInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 66, 1, 1),
    _CfprSmSupportedHardwareInstanceId_Type()
)
cfprSmSupportedHardwareInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmSupportedHardwareInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmSupportedHardwareInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmUnsignedCspLicenseTable_Object = MibTable
cfprSmUnsignedCspLicenseTable = _CfprSmUnsignedCspLicenseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 67)
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseTable.setDescription("Cisco Firepower sm:UnsignedCspLicense managed object table")
_CfprSmUnsignedCspLicenseEntry_Object = MibTableRow
cfprSmUnsignedCspLicenseEntry = _CfprSmUnsignedCspLicenseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 67, 1)
)
cfprSmUnsignedCspLicenseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmUnsignedCspLicenseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseEntry.setDescription("Entry for the cfprSmUnsignedCspLicenseTable table.")
_CfprSmUnsignedCspLicenseInstanceId_Type = CfprManagedObjectId
_CfprSmUnsignedCspLicenseInstanceId_Object = MibTableColumn
cfprSmUnsignedCspLicenseInstanceId = _CfprSmUnsignedCspLicenseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 67, 1, 1),
    _CfprSmUnsignedCspLicenseInstanceId_Type()
)
cfprSmUnsignedCspLicenseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmUnsignedCspLicenseFsmTable_Object = MibTable
cfprSmUnsignedCspLicenseFsmTable = _CfprSmUnsignedCspLicenseFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 68)
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTable.setDescription("Cisco Firepower sm:UnsignedCspLicenseFsm managed object table")
_CfprSmUnsignedCspLicenseFsmEntry_Object = MibTableRow
cfprSmUnsignedCspLicenseFsmEntry = _CfprSmUnsignedCspLicenseFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 68, 1)
)
cfprSmUnsignedCspLicenseFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmUnsignedCspLicenseFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmEntry.setDescription("Entry for the cfprSmUnsignedCspLicenseFsmTable table.")
_CfprSmUnsignedCspLicenseFsmInstanceId_Type = CfprManagedObjectId
_CfprSmUnsignedCspLicenseFsmInstanceId_Object = MibTableColumn
cfprSmUnsignedCspLicenseFsmInstanceId = _CfprSmUnsignedCspLicenseFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 68, 1, 1),
    _CfprSmUnsignedCspLicenseFsmInstanceId_Type()
)
cfprSmUnsignedCspLicenseFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmUnsignedCspLicenseFsmStageTable_Object = MibTable
cfprSmUnsignedCspLicenseFsmStageTable = _CfprSmUnsignedCspLicenseFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 69)
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmStageTable.setDescription("Cisco Firepower sm:UnsignedCspLicenseFsmStage managed object table")
_CfprSmUnsignedCspLicenseFsmStageEntry_Object = MibTableRow
cfprSmUnsignedCspLicenseFsmStageEntry = _CfprSmUnsignedCspLicenseFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 69, 1)
)
cfprSmUnsignedCspLicenseFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmUnsignedCspLicenseFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmStageEntry.setDescription("Entry for the cfprSmUnsignedCspLicenseFsmStageTable table.")
_CfprSmUnsignedCspLicenseFsmStageInstanceId_Type = CfprManagedObjectId
_CfprSmUnsignedCspLicenseFsmStageInstanceId_Object = MibTableColumn
cfprSmUnsignedCspLicenseFsmStageInstanceId = _CfprSmUnsignedCspLicenseFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 69, 1, 1),
    _CfprSmUnsignedCspLicenseFsmStageInstanceId_Type()
)
cfprSmUnsignedCspLicenseFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmUnsignedCspLicenseFsmTaskTable_Object = MibTable
cfprSmUnsignedCspLicenseFsmTaskTable = _CfprSmUnsignedCspLicenseFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 70)
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTaskTable.setDescription("Cisco Firepower sm:UnsignedCspLicenseFsmTask managed object table")
_CfprSmUnsignedCspLicenseFsmTaskEntry_Object = MibTableRow
cfprSmUnsignedCspLicenseFsmTaskEntry = _CfprSmUnsignedCspLicenseFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 70, 1)
)
cfprSmUnsignedCspLicenseFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmUnsignedCspLicenseFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTaskEntry.setDescription("Entry for the cfprSmUnsignedCspLicenseFsmTaskTable table.")
_CfprSmUnsignedCspLicenseFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprSmUnsignedCspLicenseFsmTaskInstanceId_Object = MibTableColumn
cfprSmUnsignedCspLicenseFsmTaskInstanceId = _CfprSmUnsignedCspLicenseFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 70, 1, 1),
    _CfprSmUnsignedCspLicenseFsmTaskInstanceId_Type()
)
cfprSmUnsignedCspLicenseFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmUnsignedCspLicenseFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprSmHwCryptoTable_Object = MibTable
cfprSmHwCryptoTable = _CfprSmHwCryptoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 71)
)
if mibBuilder.loadTexts:
    cfprSmHwCryptoTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHwCryptoTable.setDescription("Cisco Firepower sm:HwCrypto managed object table")
_CfprSmHwCryptoEntry_Object = MibTableRow
cfprSmHwCryptoEntry = _CfprSmHwCryptoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 71, 1)
)
cfprSmHwCryptoEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-SM-MIB", "cfprSmHwCryptoInstanceId"),
)
if mibBuilder.loadTexts:
    cfprSmHwCryptoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHwCryptoEntry.setDescription("Entry for the cfprSmHwCryptoTable table.")
_CfprSmHwCryptoInstanceId_Type = CfprManagedObjectId
_CfprSmHwCryptoInstanceId_Object = MibTableColumn
cfprSmHwCryptoInstanceId = _CfprSmHwCryptoInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 71, 71, 1, 1),
    _CfprSmHwCryptoInstanceId_Type()
)
cfprSmHwCryptoInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprSmHwCryptoInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprSmHwCryptoInstanceId.setDescription("Instance identifier of the managed object.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-SM-MIB",
    **{"cfprSmObjects": cfprSmObjects,
       "cfprSmAppTable": cfprSmAppTable,
       "cfprSmAppEntry": cfprSmAppEntry,
       "cfprSmAppInstanceId": cfprSmAppInstanceId,
       "cfprSmAppAttributeTable": cfprSmAppAttributeTable,
       "cfprSmAppAttributeEntry": cfprSmAppAttributeEntry,
       "cfprSmAppAttributeInstanceId": cfprSmAppAttributeInstanceId,
       "cfprSmAppAttributeValueTable": cfprSmAppAttributeValueTable,
       "cfprSmAppAttributeValueEntry": cfprSmAppAttributeValueEntry,
       "cfprSmAppAttributeValueInstanceId": cfprSmAppAttributeValueInstanceId,
       "cfprSmAppFsmTable": cfprSmAppFsmTable,
       "cfprSmAppFsmEntry": cfprSmAppFsmEntry,
       "cfprSmAppFsmInstanceId": cfprSmAppFsmInstanceId,
       "cfprSmAppFsmStageTable": cfprSmAppFsmStageTable,
       "cfprSmAppFsmStageEntry": cfprSmAppFsmStageEntry,
       "cfprSmAppFsmStageInstanceId": cfprSmAppFsmStageInstanceId,
       "cfprSmAppFsmTaskTable": cfprSmAppFsmTaskTable,
       "cfprSmAppFsmTaskEntry": cfprSmAppFsmTaskEntry,
       "cfprSmAppFsmTaskInstanceId": cfprSmAppFsmTaskInstanceId,
       "cfprSmAppInstanceTable": cfprSmAppInstanceTable,
       "cfprSmAppInstanceEntry": cfprSmAppInstanceEntry,
       "cfprSmAppInstanceInstanceId": cfprSmAppInstanceInstanceId,
       "cfprSmAppInstanceDn": cfprSmAppInstanceDn,
       "cfprSmAppInstanceRn": cfprSmAppInstanceRn,
       "cfprSmAppInstanceAdminState": cfprSmAppInstanceAdminState,
       "cfprSmAppInstanceAppInstId": cfprSmAppInstanceAppInstId,
       "cfprSmAppInstanceAppName": cfprSmAppInstanceAppName,
       "cfprSmAppInstanceClearLogData": cfprSmAppInstanceClearLogData,
       "cfprSmAppInstanceClusterOperationalState": cfprSmAppInstanceClusterOperationalState,
       "cfprSmAppInstanceCurrentJobProgress": cfprSmAppInstanceCurrentJobProgress,
       "cfprSmAppInstanceCurrentJobState": cfprSmAppInstanceCurrentJobState,
       "cfprSmAppInstanceCurrentJobType": cfprSmAppInstanceCurrentJobType,
       "cfprSmAppInstanceErrorMsg": cfprSmAppInstanceErrorMsg,
       "cfprSmAppInstanceExecuteCmd": cfprSmAppInstanceExecuteCmd,
       "cfprSmAppInstanceOperationalState": cfprSmAppInstanceOperationalState,
       "cfprSmAppInstancePeerDn": cfprSmAppInstancePeerDn,
       "cfprSmAppInstanceRunningVersion": cfprSmAppInstanceRunningVersion,
       "cfprSmAppInstanceStartupVersion": cfprSmAppInstanceStartupVersion,
       "cfprSmAppInstanceExternallyUpgraded": cfprSmAppInstanceExternallyUpgraded,
       "cfprSmAppInstanceHotfix": cfprSmAppInstanceHotfix,
       "cfprSmAppInstanceAppDn": cfprSmAppInstanceAppDn,
       "cfprSmAppInstanceClusterRole": cfprSmAppInstanceClusterRole,
       "cfprSmAppInstanceHasFailedReplication": cfprSmAppInstanceHasFailedReplication,
       "cfprSmAppInstanceReasonForDebundle": cfprSmAppInstanceReasonForDebundle,
       "cfprSmAppInstanceResourceProfileName": cfprSmAppInstanceResourceProfileName,
       "cfprSmAppInstanceVersionIncompatibleErrorMgr": cfprSmAppInstanceVersionIncompatibleErrorMgr,
       "cfprSmAppInstanceTurboMode": cfprSmAppInstanceTurboMode,
       "cfprSmClusterBootstrapTable": cfprSmClusterBootstrapTable,
       "cfprSmClusterBootstrapEntry": cfprSmClusterBootstrapEntry,
       "cfprSmClusterBootstrapInstanceId": cfprSmClusterBootstrapInstanceId,
       "cfprSmDiskFileSystemTable": cfprSmDiskFileSystemTable,
       "cfprSmDiskFileSystemEntry": cfprSmDiskFileSystemEntry,
       "cfprSmDiskFileSystemInstanceId": cfprSmDiskFileSystemInstanceId,
       "cfprSmDiskFileSystemDn": cfprSmDiskFileSystemDn,
       "cfprSmDiskFileSystemRn": cfprSmDiskFileSystemRn,
       "cfprSmDiskFileSystemDiskName": cfprSmDiskFileSystemDiskName,
       "cfprSmDiskFileSystemFileSystem": cfprSmDiskFileSystemFileSystem,
       "cfprSmDiskFileSystemFreeKb": cfprSmDiskFileSystemFreeKb,
       "cfprSmDiskFileSystemMountPoint": cfprSmDiskFileSystemMountPoint,
       "cfprSmDiskFileSystemTotalKb": cfprSmDiskFileSystemTotalKb,
       "cfprSmDiskFileSystemUsedKb": cfprSmDiskFileSystemUsedKb,
       "cfprSmDiskFileSystemFree": cfprSmDiskFileSystemFree,
       "cfprSmDiskFileSystemTotal": cfprSmDiskFileSystemTotal,
       "cfprSmDiskFileSystemUsed": cfprSmDiskFileSystemUsed,
       "cfprSmEncryptedKeyTable": cfprSmEncryptedKeyTable,
       "cfprSmEncryptedKeyEntry": cfprSmEncryptedKeyEntry,
       "cfprSmEncryptedKeyInstanceId": cfprSmEncryptedKeyInstanceId,
       "cfprSmExternalPortLinkTable": cfprSmExternalPortLinkTable,
       "cfprSmExternalPortLinkEntry": cfprSmExternalPortLinkEntry,
       "cfprSmExternalPortLinkInstanceId": cfprSmExternalPortLinkInstanceId,
       "cfprSmHeartbeatTable": cfprSmHeartbeatTable,
       "cfprSmHeartbeatEntry": cfprSmHeartbeatEntry,
       "cfprSmHeartbeatInstanceId": cfprSmHeartbeatInstanceId,
       "cfprSmHeartbeatConfigTable": cfprSmHeartbeatConfigTable,
       "cfprSmHeartbeatConfigEntry": cfprSmHeartbeatConfigEntry,
       "cfprSmHeartbeatConfigInstanceId": cfprSmHeartbeatConfigInstanceId,
       "cfprSmIPTable": cfprSmIPTable,
       "cfprSmIPEntry": cfprSmIPEntry,
       "cfprSmIPInstanceId": cfprSmIPInstanceId,
       "cfprSmIPV6Table": cfprSmIPV6Table,
       "cfprSmIPV6Entry": cfprSmIPV6Entry,
       "cfprSmIPV6InstanceId": cfprSmIPV6InstanceId,
       "cfprSmKeyTable": cfprSmKeyTable,
       "cfprSmKeyEntry": cfprSmKeyEntry,
       "cfprSmKeyInstanceId": cfprSmKeyInstanceId,
       "cfprSmLDTemplateTable": cfprSmLDTemplateTable,
       "cfprSmLDTemplateEntry": cfprSmLDTemplateEntry,
       "cfprSmLDTemplateInstanceId": cfprSmLDTemplateInstanceId,
       "cfprSmLogicalDeviceTable": cfprSmLogicalDeviceTable,
       "cfprSmLogicalDeviceEntry": cfprSmLogicalDeviceEntry,
       "cfprSmLogicalDeviceInstanceId": cfprSmLogicalDeviceInstanceId,
       "cfprSmMgmtBootstrapTable": cfprSmMgmtBootstrapTable,
       "cfprSmMgmtBootstrapEntry": cfprSmMgmtBootstrapEntry,
       "cfprSmMgmtBootstrapInstanceId": cfprSmMgmtBootstrapInstanceId,
       "cfprSmMonitorTable": cfprSmMonitorTable,
       "cfprSmMonitorEntry": cfprSmMonitorEntry,
       "cfprSmMonitorInstanceId": cfprSmMonitorInstanceId,
       "cfprSmMonitorDn": cfprSmMonitorDn,
       "cfprSmMonitorRn": cfprSmMonitorRn,
       "cfprSmMonitorBladeUptime": cfprSmMonitorBladeUptime,
       "cfprSmMonitorCpuTotalLoadAvg15min": cfprSmMonitorCpuTotalLoadAvg15min,
       "cfprSmMonitorCpuTotalLoadAvg1min": cfprSmMonitorCpuTotalLoadAvg1min,
       "cfprSmMonitorCpuTotalLoadAvg5min": cfprSmMonitorCpuTotalLoadAvg5min,
       "cfprSmMonitorDiskFileSystemCount": cfprSmMonitorDiskFileSystemCount,
       "cfprSmMonitorMemFreeKb": cfprSmMonitorMemFreeKb,
       "cfprSmMonitorMemTotalKb": cfprSmMonitorMemTotalKb,
       "cfprSmMonitorMemUsedKb": cfprSmMonitorMemUsedKb,
       "cfprSmMonitorOsVersion": cfprSmMonitorOsVersion,
       "cfprSmMonitorUpdateTimestamp": cfprSmMonitorUpdateTimestamp,
       "cfprSmMonitorMemAppTotalKb": cfprSmMonitorMemAppTotalKb,
       "cfprSmMonitorCpuAvailable": cfprSmMonitorCpuAvailable,
       "cfprSmMonitorCpuTotal": cfprSmMonitorCpuTotal,
       "cfprSmMonitorDataDiskAvailable": cfprSmMonitorDataDiskAvailable,
       "cfprSmMonitorDataDiskTotal": cfprSmMonitorDataDiskTotal,
       "cfprSmMonitorMemAppAvailable": cfprSmMonitorMemAppAvailable,
       "cfprSmMonitorMemAppTotal": cfprSmMonitorMemAppTotal,
       "cfprSmMonitorMemFree": cfprSmMonitorMemFree,
       "cfprSmMonitorMemTotal": cfprSmMonitorMemTotal,
       "cfprSmMonitorMemUsed": cfprSmMonitorMemUsed,
       "cfprSmMonitorSecondaryDiskAvailable": cfprSmMonitorSecondaryDiskAvailable,
       "cfprSmMonitorSecondaryDiskTotal": cfprSmMonitorSecondaryDiskTotal,
       "cfprSmMonitorDiskAvailForInstall": cfprSmMonitorDiskAvailForInstall,
       "cfprSmMonitorLastUpdateMonoTime": cfprSmMonitorLastUpdateMonoTime,
       "cfprSmNetMgmtBootstrapKeyEnumValueTable": cfprSmNetMgmtBootstrapKeyEnumValueTable,
       "cfprSmNetMgmtBootstrapKeyEnumValueEntry": cfprSmNetMgmtBootstrapKeyEnumValueEntry,
       "cfprSmNetMgmtBootstrapKeyEnumValueInstanceId": cfprSmNetMgmtBootstrapKeyEnumValueInstanceId,
       "cfprSmNetMgmtBootstrapValueTable": cfprSmNetMgmtBootstrapValueTable,
       "cfprSmNetMgmtBootstrapValueEntry": cfprSmNetMgmtBootstrapValueEntry,
       "cfprSmNetMgmtBootstrapValueInstanceId": cfprSmNetMgmtBootstrapValueInstanceId,
       "cfprSmPortRequirementTable": cfprSmPortRequirementTable,
       "cfprSmPortRequirementEntry": cfprSmPortRequirementEntry,
       "cfprSmPortRequirementInstanceId": cfprSmPortRequirementInstanceId,
       "cfprSmPortSubTypeTable": cfprSmPortSubTypeTable,
       "cfprSmPortSubTypeEntry": cfprSmPortSubTypeEntry,
       "cfprSmPortSubTypeInstanceId": cfprSmPortSubTypeInstanceId,
       "cfprSmResourceTable": cfprSmResourceTable,
       "cfprSmResourceEntry": cfprSmResourceEntry,
       "cfprSmResourceInstanceId": cfprSmResourceInstanceId,
       "cfprSmSecSvcTable": cfprSmSecSvcTable,
       "cfprSmSecSvcEntry": cfprSmSecSvcEntry,
       "cfprSmSecSvcInstanceId": cfprSmSecSvcInstanceId,
       "cfprSmSlotTable": cfprSmSlotTable,
       "cfprSmSlotEntry": cfprSmSlotEntry,
       "cfprSmSlotInstanceId": cfprSmSlotInstanceId,
       "cfprSmSystemMacTable": cfprSmSystemMacTable,
       "cfprSmSystemMacEntry": cfprSmSystemMacEntry,
       "cfprSmSystemMacInstanceId": cfprSmSystemMacInstanceId,
       "cfprSmTemplateAppTable": cfprSmTemplateAppTable,
       "cfprSmTemplateAppEntry": cfprSmTemplateAppEntry,
       "cfprSmTemplateAppInstanceId": cfprSmTemplateAppInstanceId,
       "cfprSmUserMacTable": cfprSmUserMacTable,
       "cfprSmUserMacEntry": cfprSmUserMacEntry,
       "cfprSmUserMacInstanceId": cfprSmUserMacInstanceId,
       "cfprSmAppInfoTable": cfprSmAppInfoTable,
       "cfprSmAppInfoEntry": cfprSmAppInfoEntry,
       "cfprSmAppInfoInstanceId": cfprSmAppInfoInstanceId,
       "cfprSmAppInstance2Table": cfprSmAppInstance2Table,
       "cfprSmAppInstance2Entry": cfprSmAppInstance2Entry,
       "cfprSmAppInstance2InstanceId": cfprSmAppInstance2InstanceId,
       "cfprSmAppInstance2FsmTable": cfprSmAppInstance2FsmTable,
       "cfprSmAppInstance2FsmEntry": cfprSmAppInstance2FsmEntry,
       "cfprSmAppInstance2FsmInstanceId": cfprSmAppInstance2FsmInstanceId,
       "cfprSmAppInstance2FsmStageTable": cfprSmAppInstance2FsmStageTable,
       "cfprSmAppInstance2FsmStageEntry": cfprSmAppInstance2FsmStageEntry,
       "cfprSmAppInstance2FsmStageInstanceId": cfprSmAppInstance2FsmStageInstanceId,
       "cfprSmAppInstance2FsmTaskTable": cfprSmAppInstance2FsmTaskTable,
       "cfprSmAppInstance2FsmTaskEntry": cfprSmAppInstance2FsmTaskEntry,
       "cfprSmAppInstance2FsmTaskInstanceId": cfprSmAppInstance2FsmTaskInstanceId,
       "cfprSmAppRscProfListTable": cfprSmAppRscProfListTable,
       "cfprSmAppRscProfListEntry": cfprSmAppRscProfListEntry,
       "cfprSmAppRscProfListInstanceId": cfprSmAppRscProfListInstanceId,
       "cfprSmAppRscProfileTable": cfprSmAppRscProfileTable,
       "cfprSmAppRscProfileEntry": cfprSmAppRscProfileEntry,
       "cfprSmAppRscProfileInstanceId": cfprSmAppRscProfileInstanceId,
       "cfprSmAutoMacPoolTable": cfprSmAutoMacPoolTable,
       "cfprSmAutoMacPoolEntry": cfprSmAutoMacPoolEntry,
       "cfprSmAutoMacPoolInstanceId": cfprSmAutoMacPoolInstanceId,
       "cfprSmBatchHeartbeatTable": cfprSmBatchHeartbeatTable,
       "cfprSmBatchHeartbeatEntry": cfprSmBatchHeartbeatEntry,
       "cfprSmBatchHeartbeatInstanceId": cfprSmBatchHeartbeatInstanceId,
       "cfprSmCloudConnectorTable": cfprSmCloudConnectorTable,
       "cfprSmCloudConnectorEntry": cfprSmCloudConnectorEntry,
       "cfprSmCloudConnectorInstanceId": cfprSmCloudConnectorInstanceId,
       "cfprSmCloudConnectorFsmTable": cfprSmCloudConnectorFsmTable,
       "cfprSmCloudConnectorFsmEntry": cfprSmCloudConnectorFsmEntry,
       "cfprSmCloudConnectorFsmInstanceId": cfprSmCloudConnectorFsmInstanceId,
       "cfprSmCloudConnectorFsmStageTable": cfprSmCloudConnectorFsmStageTable,
       "cfprSmCloudConnectorFsmStageEntry": cfprSmCloudConnectorFsmStageEntry,
       "cfprSmCloudConnectorFsmStageInstanceId": cfprSmCloudConnectorFsmStageInstanceId,
       "cfprSmCloudConnectorFsmTaskTable": cfprSmCloudConnectorFsmTaskTable,
       "cfprSmCloudConnectorFsmTaskEntry": cfprSmCloudConnectorFsmTaskEntry,
       "cfprSmCloudConnectorFsmTaskInstanceId": cfprSmCloudConnectorFsmTaskInstanceId,
       "cfprSmCompatibilityMatrixTable": cfprSmCompatibilityMatrixTable,
       "cfprSmCompatibilityMatrixEntry": cfprSmCompatibilityMatrixEntry,
       "cfprSmCompatibilityMatrixInstanceId": cfprSmCompatibilityMatrixInstanceId,
       "cfprSmConfigIssueTable": cfprSmConfigIssueTable,
       "cfprSmConfigIssueEntry": cfprSmConfigIssueEntry,
       "cfprSmConfigIssueInstanceId": cfprSmConfigIssueInstanceId,
       "cfprSmErrorTable": cfprSmErrorTable,
       "cfprSmErrorEntry": cfprSmErrorEntry,
       "cfprSmErrorInstanceId": cfprSmErrorInstanceId,
       "cfprSmHotfixTable": cfprSmHotfixTable,
       "cfprSmHotfixEntry": cfprSmHotfixEntry,
       "cfprSmHotfixInstanceId": cfprSmHotfixInstanceId,
       "cfprSmLicenseDeviceTable": cfprSmLicenseDeviceTable,
       "cfprSmLicenseDeviceEntry": cfprSmLicenseDeviceEntry,
       "cfprSmLicenseDeviceInstanceId": cfprSmLicenseDeviceInstanceId,
       "cfprSmLicenseFileTable": cfprSmLicenseFileTable,
       "cfprSmLicenseFileEntry": cfprSmLicenseFileEntry,
       "cfprSmLicenseFileInstanceId": cfprSmLicenseFileInstanceId,
       "cfprSmLicenseFileFsmTable": cfprSmLicenseFileFsmTable,
       "cfprSmLicenseFileFsmEntry": cfprSmLicenseFileFsmEntry,
       "cfprSmLicenseFileFsmInstanceId": cfprSmLicenseFileFsmInstanceId,
       "cfprSmLicenseFileFsmStageTable": cfprSmLicenseFileFsmStageTable,
       "cfprSmLicenseFileFsmStageEntry": cfprSmLicenseFileFsmStageEntry,
       "cfprSmLicenseFileFsmStageInstanceId": cfprSmLicenseFileFsmStageInstanceId,
       "cfprSmLicenseFileFsmTaskTable": cfprSmLicenseFileFsmTaskTable,
       "cfprSmLicenseFileFsmTaskEntry": cfprSmLicenseFileFsmTaskEntry,
       "cfprSmLicenseFileFsmTaskInstanceId": cfprSmLicenseFileFsmTaskInstanceId,
       "cfprSmLogicalDeviceFsmTable": cfprSmLogicalDeviceFsmTable,
       "cfprSmLogicalDeviceFsmEntry": cfprSmLogicalDeviceFsmEntry,
       "cfprSmLogicalDeviceFsmInstanceId": cfprSmLogicalDeviceFsmInstanceId,
       "cfprSmLogicalDeviceFsmStageTable": cfprSmLogicalDeviceFsmStageTable,
       "cfprSmLogicalDeviceFsmStageEntry": cfprSmLogicalDeviceFsmStageEntry,
       "cfprSmLogicalDeviceFsmStageInstanceId": cfprSmLogicalDeviceFsmStageInstanceId,
       "cfprSmLogicalDeviceFsmTaskTable": cfprSmLogicalDeviceFsmTaskTable,
       "cfprSmLogicalDeviceFsmTaskEntry": cfprSmLogicalDeviceFsmTaskEntry,
       "cfprSmLogicalDeviceFsmTaskInstanceId": cfprSmLogicalDeviceFsmTaskInstanceId,
       "cfprSmMacItemTable": cfprSmMacItemTable,
       "cfprSmMacItemEntry": cfprSmMacItemEntry,
       "cfprSmMacItemInstanceId": cfprSmMacItemInstanceId,
       "cfprSmNetMgmtBootstrapKeyLimitsTable": cfprSmNetMgmtBootstrapKeyLimitsTable,
       "cfprSmNetMgmtBootstrapKeyLimitsEntry": cfprSmNetMgmtBootstrapKeyLimitsEntry,
       "cfprSmNetMgmtBootstrapKeyLimitsInstanceId": cfprSmNetMgmtBootstrapKeyLimitsInstanceId,
       "cfprSmPreRequisiteTable": cfprSmPreRequisiteTable,
       "cfprSmPreRequisiteEntry": cfprSmPreRequisiteEntry,
       "cfprSmPreRequisiteInstanceId": cfprSmPreRequisiteInstanceId,
       "cfprSmReplyInterfaceCfgTable": cfprSmReplyInterfaceCfgTable,
       "cfprSmReplyInterfaceCfgEntry": cfprSmReplyInterfaceCfgEntry,
       "cfprSmReplyInterfaceCfgInstanceId": cfprSmReplyInterfaceCfgInstanceId,
       "cfprSmSupportedHardwareTable": cfprSmSupportedHardwareTable,
       "cfprSmSupportedHardwareEntry": cfprSmSupportedHardwareEntry,
       "cfprSmSupportedHardwareInstanceId": cfprSmSupportedHardwareInstanceId,
       "cfprSmUnsignedCspLicenseTable": cfprSmUnsignedCspLicenseTable,
       "cfprSmUnsignedCspLicenseEntry": cfprSmUnsignedCspLicenseEntry,
       "cfprSmUnsignedCspLicenseInstanceId": cfprSmUnsignedCspLicenseInstanceId,
       "cfprSmUnsignedCspLicenseFsmTable": cfprSmUnsignedCspLicenseFsmTable,
       "cfprSmUnsignedCspLicenseFsmEntry": cfprSmUnsignedCspLicenseFsmEntry,
       "cfprSmUnsignedCspLicenseFsmInstanceId": cfprSmUnsignedCspLicenseFsmInstanceId,
       "cfprSmUnsignedCspLicenseFsmStageTable": cfprSmUnsignedCspLicenseFsmStageTable,
       "cfprSmUnsignedCspLicenseFsmStageEntry": cfprSmUnsignedCspLicenseFsmStageEntry,
       "cfprSmUnsignedCspLicenseFsmStageInstanceId": cfprSmUnsignedCspLicenseFsmStageInstanceId,
       "cfprSmUnsignedCspLicenseFsmTaskTable": cfprSmUnsignedCspLicenseFsmTaskTable,
       "cfprSmUnsignedCspLicenseFsmTaskEntry": cfprSmUnsignedCspLicenseFsmTaskEntry,
       "cfprSmUnsignedCspLicenseFsmTaskInstanceId": cfprSmUnsignedCspLicenseFsmTaskInstanceId,
       "cfprSmHwCryptoTable": cfprSmHwCryptoTable,
       "cfprSmHwCryptoEntry": cfprSmHwCryptoEntry,
       "cfprSmHwCryptoInstanceId": cfprSmHwCryptoInstanceId}
)
