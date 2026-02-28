# SNMP MIB module (CISCO-FIREPOWER-AP-LSMAINT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-LSMAINT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:21:16 2026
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

(CfprApLsConfigIssues,
 CfprApLsmaintAckChangeDetails,
 CfprApLsmaintAckChanges,
 CfprApLsmaintAckDisr,
 CfprApLsmaintChangeMode,
 CfprApPolicyPolicyOwner,
 CfprApTrigAckMode,
 CfprApTrigAckOperState,
 CfprApTrigAckPrevOperState,
 CfprApTrigAdminState) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApLsConfigIssues",
    "CfprApLsmaintAckChangeDetails",
    "CfprApLsmaintAckChanges",
    "CfprApLsmaintAckDisr",
    "CfprApLsmaintChangeMode",
    "CfprApPolicyPolicyOwner",
    "CfprApTrigAckMode",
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

cfprApLsmaintObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48)
)
if mibBuilder.loadTexts:
    cfprApLsmaintObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApLsmaintObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApLsmaintObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApLsmaintObjects.setDescription("MIB representation of the Cisco Firepower LSMAINT management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApLsmaintAckTable_Object = MibTable
cfprApLsmaintAckTable = _CfprApLsmaintAckTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1)
)
if mibBuilder.loadTexts:
    cfprApLsmaintAckTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckTable.setDescription("Cisco Firepower lsmaint:Ack managed object table")
_CfprApLsmaintAckEntry_Object = MibTableRow
cfprApLsmaintAckEntry = _CfprApLsmaintAckEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1)
)
cfprApLsmaintAckEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-LSMAINT-MIB", "cfprApLsmaintAckInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApLsmaintAckEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckEntry.setDescription("Entry for the cfprApLsmaintAckTable table.")
_CfprApLsmaintAckInstanceId_Type = CfprApManagedObjectId
_CfprApLsmaintAckInstanceId_Object = MibTableColumn
cfprApLsmaintAckInstanceId = _CfprApLsmaintAckInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 1),
    _CfprApLsmaintAckInstanceId_Type()
)
cfprApLsmaintAckInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApLsmaintAckInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApLsmaintAckDn_Type = CfprApManagedObjectDn
_CfprApLsmaintAckDn_Object = MibTableColumn
cfprApLsmaintAckDn = _CfprApLsmaintAckDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 2),
    _CfprApLsmaintAckDn_Type()
)
cfprApLsmaintAckDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDn.setDescription("Cisco Firepower lsmaint:Ack:dn managed object property")
_CfprApLsmaintAckRn_Type = SnmpAdminString
_CfprApLsmaintAckRn_Object = MibTableColumn
cfprApLsmaintAckRn = _CfprApLsmaintAckRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 3),
    _CfprApLsmaintAckRn_Type()
)
cfprApLsmaintAckRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckRn.setDescription("Cisco Firepower lsmaint:Ack:rn managed object property")
_CfprApLsmaintAckAcked_Type = DateAndTime
_CfprApLsmaintAckAcked_Object = MibTableColumn
cfprApLsmaintAckAcked = _CfprApLsmaintAckAcked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 4),
    _CfprApLsmaintAckAcked_Type()
)
cfprApLsmaintAckAcked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAcked.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAcked.setDescription("Cisco Firepower lsmaint:Ack:acked managed object property")
_CfprApLsmaintAckAckedBy_Type = SnmpAdminString
_CfprApLsmaintAckAckedBy_Object = MibTableColumn
cfprApLsmaintAckAckedBy = _CfprApLsmaintAckAckedBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 5),
    _CfprApLsmaintAckAckedBy_Type()
)
cfprApLsmaintAckAckedBy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAckedBy.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAckedBy.setDescription("Cisco Firepower lsmaint:Ack:ackedBy managed object property")
_CfprApLsmaintAckAdminState_Type = CfprApTrigAdminState
_CfprApLsmaintAckAdminState_Object = MibTableColumn
cfprApLsmaintAckAdminState = _CfprApLsmaintAckAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 6),
    _CfprApLsmaintAckAdminState_Type()
)
cfprApLsmaintAckAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAdminState.setDescription("Cisco Firepower lsmaint:Ack:adminState managed object property")
_CfprApLsmaintAckAutoDelete_Type = TruthValue
_CfprApLsmaintAckAutoDelete_Object = MibTableColumn
cfprApLsmaintAckAutoDelete = _CfprApLsmaintAckAutoDelete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 7),
    _CfprApLsmaintAckAutoDelete_Type()
)
cfprApLsmaintAckAutoDelete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAutoDelete.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckAutoDelete.setDescription("Cisco Firepower lsmaint:Ack:autoDelete managed object property")
_CfprApLsmaintAckChangeBy_Type = SnmpAdminString
_CfprApLsmaintAckChangeBy_Object = MibTableColumn
cfprApLsmaintAckChangeBy = _CfprApLsmaintAckChangeBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 8),
    _CfprApLsmaintAckChangeBy_Type()
)
cfprApLsmaintAckChangeBy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChangeBy.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChangeBy.setDescription("Cisco Firepower lsmaint:Ack:changeBy managed object property")
_CfprApLsmaintAckChangeDetails_Type = CfprApLsmaintAckChangeDetails
_CfprApLsmaintAckChangeDetails_Object = MibTableColumn
cfprApLsmaintAckChangeDetails = _CfprApLsmaintAckChangeDetails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 9),
    _CfprApLsmaintAckChangeDetails_Type()
)
cfprApLsmaintAckChangeDetails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChangeDetails.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChangeDetails.setDescription("Cisco Firepower lsmaint:Ack:changeDetails managed object property")
_CfprApLsmaintAckChangeMode_Type = CfprApLsmaintChangeMode
_CfprApLsmaintAckChangeMode_Object = MibTableColumn
cfprApLsmaintAckChangeMode = _CfprApLsmaintAckChangeMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 10),
    _CfprApLsmaintAckChangeMode_Type()
)
cfprApLsmaintAckChangeMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChangeMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChangeMode.setDescription("Cisco Firepower lsmaint:Ack:changeMode managed object property")
_CfprApLsmaintAckChanges_Type = CfprApLsmaintAckChanges
_CfprApLsmaintAckChanges_Object = MibTableColumn
cfprApLsmaintAckChanges = _CfprApLsmaintAckChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 11),
    _CfprApLsmaintAckChanges_Type()
)
cfprApLsmaintAckChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChanges.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckChanges.setDescription("Cisco Firepower lsmaint:Ack:changes managed object property")
_CfprApLsmaintAckConfigIssues_Type = CfprApLsConfigIssues
_CfprApLsmaintAckConfigIssues_Object = MibTableColumn
cfprApLsmaintAckConfigIssues = _CfprApLsmaintAckConfigIssues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 12),
    _CfprApLsmaintAckConfigIssues_Type()
)
cfprApLsmaintAckConfigIssues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckConfigIssues.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckConfigIssues.setDescription("Cisco Firepower lsmaint:Ack:configIssues managed object property")
_CfprApLsmaintAckDeploymentMode_Type = CfprApTrigAckMode
_CfprApLsmaintAckDeploymentMode_Object = MibTableColumn
cfprApLsmaintAckDeploymentMode = _CfprApLsmaintAckDeploymentMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 13),
    _CfprApLsmaintAckDeploymentMode_Type()
)
cfprApLsmaintAckDeploymentMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDeploymentMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDeploymentMode.setDescription("Cisco Firepower lsmaint:Ack:deploymentMode managed object property")
_CfprApLsmaintAckDescr_Type = SnmpAdminString
_CfprApLsmaintAckDescr_Object = MibTableColumn
cfprApLsmaintAckDescr = _CfprApLsmaintAckDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 14),
    _CfprApLsmaintAckDescr_Type()
)
cfprApLsmaintAckDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDescr.setDescription("Cisco Firepower lsmaint:Ack:descr managed object property")
_CfprApLsmaintAckDisr_Type = CfprApLsmaintAckDisr
_CfprApLsmaintAckDisr_Object = MibTableColumn
cfprApLsmaintAckDisr = _CfprApLsmaintAckDisr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 15),
    _CfprApLsmaintAckDisr_Type()
)
cfprApLsmaintAckDisr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDisr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckDisr.setDescription("Cisco Firepower lsmaint:Ack:disr managed object property")
_CfprApLsmaintAckIgnoreCap_Type = TruthValue
_CfprApLsmaintAckIgnoreCap_Object = MibTableColumn
cfprApLsmaintAckIgnoreCap = _CfprApLsmaintAckIgnoreCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 16),
    _CfprApLsmaintAckIgnoreCap_Type()
)
cfprApLsmaintAckIgnoreCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckIgnoreCap.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckIgnoreCap.setDescription("Cisco Firepower lsmaint:Ack:ignoreCap managed object property")
_CfprApLsmaintAckIntId_Type = SnmpAdminString
_CfprApLsmaintAckIntId_Object = MibTableColumn
cfprApLsmaintAckIntId = _CfprApLsmaintAckIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 17),
    _CfprApLsmaintAckIntId_Type()
)
cfprApLsmaintAckIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckIntId.setDescription("Cisco Firepower lsmaint:Ack:intId managed object property")
_CfprApLsmaintAckModified_Type = DateAndTime
_CfprApLsmaintAckModified_Object = MibTableColumn
cfprApLsmaintAckModified = _CfprApLsmaintAckModified_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 18),
    _CfprApLsmaintAckModified_Type()
)
cfprApLsmaintAckModified.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckModified.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckModified.setDescription("Cisco Firepower lsmaint:Ack:modified managed object property")
_CfprApLsmaintAckName_Type = SnmpAdminString
_CfprApLsmaintAckName_Object = MibTableColumn
cfprApLsmaintAckName = _CfprApLsmaintAckName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 19),
    _CfprApLsmaintAckName_Type()
)
cfprApLsmaintAckName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckName.setDescription("Cisco Firepower lsmaint:Ack:name managed object property")
_CfprApLsmaintAckOldPnDn_Type = SnmpAdminString
_CfprApLsmaintAckOldPnDn_Object = MibTableColumn
cfprApLsmaintAckOldPnDn = _CfprApLsmaintAckOldPnDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 20),
    _CfprApLsmaintAckOldPnDn_Type()
)
cfprApLsmaintAckOldPnDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckOldPnDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckOldPnDn.setDescription("Cisco Firepower lsmaint:Ack:oldPnDn managed object property")
_CfprApLsmaintAckOperScheduler_Type = SnmpAdminString
_CfprApLsmaintAckOperScheduler_Object = MibTableColumn
cfprApLsmaintAckOperScheduler = _CfprApLsmaintAckOperScheduler_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 21),
    _CfprApLsmaintAckOperScheduler_Type()
)
cfprApLsmaintAckOperScheduler.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckOperScheduler.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckOperScheduler.setDescription("Cisco Firepower lsmaint:Ack:operScheduler managed object property")
_CfprApLsmaintAckOperState_Type = CfprApTrigAckOperState
_CfprApLsmaintAckOperState_Object = MibTableColumn
cfprApLsmaintAckOperState = _CfprApLsmaintAckOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 22),
    _CfprApLsmaintAckOperState_Type()
)
cfprApLsmaintAckOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckOperState.setDescription("Cisco Firepower lsmaint:Ack:operState managed object property")
_CfprApLsmaintAckPolicyLevel_Type = Gauge32
_CfprApLsmaintAckPolicyLevel_Object = MibTableColumn
cfprApLsmaintAckPolicyLevel = _CfprApLsmaintAckPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 23),
    _CfprApLsmaintAckPolicyLevel_Type()
)
cfprApLsmaintAckPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckPolicyLevel.setDescription("Cisco Firepower lsmaint:Ack:policyLevel managed object property")
_CfprApLsmaintAckPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApLsmaintAckPolicyOwner_Object = MibTableColumn
cfprApLsmaintAckPolicyOwner = _CfprApLsmaintAckPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 24),
    _CfprApLsmaintAckPolicyOwner_Type()
)
cfprApLsmaintAckPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckPolicyOwner.setDescription("Cisco Firepower lsmaint:Ack:policyOwner managed object property")
_CfprApLsmaintAckPrevOperState_Type = CfprApTrigAckPrevOperState
_CfprApLsmaintAckPrevOperState_Object = MibTableColumn
cfprApLsmaintAckPrevOperState = _CfprApLsmaintAckPrevOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 25),
    _CfprApLsmaintAckPrevOperState_Type()
)
cfprApLsmaintAckPrevOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckPrevOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckPrevOperState.setDescription("Cisco Firepower lsmaint:Ack:prevOperState managed object property")
_CfprApLsmaintAckScheduler_Type = SnmpAdminString
_CfprApLsmaintAckScheduler_Object = MibTableColumn
cfprApLsmaintAckScheduler = _CfprApLsmaintAckScheduler_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 1, 1, 26),
    _CfprApLsmaintAckScheduler_Type()
)
cfprApLsmaintAckScheduler.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintAckScheduler.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintAckScheduler.setDescription("Cisco Firepower lsmaint:Ack:scheduler managed object property")
_CfprApLsmaintMaintPolicyTable_Object = MibTable
cfprApLsmaintMaintPolicyTable = _CfprApLsmaintMaintPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2)
)
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyTable.setDescription("Cisco Firepower lsmaint:MaintPolicy managed object table")
_CfprApLsmaintMaintPolicyEntry_Object = MibTableRow
cfprApLsmaintMaintPolicyEntry = _CfprApLsmaintMaintPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1)
)
cfprApLsmaintMaintPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-LSMAINT-MIB", "cfprApLsmaintMaintPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyEntry.setDescription("Entry for the cfprApLsmaintMaintPolicyTable table.")
_CfprApLsmaintMaintPolicyInstanceId_Type = CfprApManagedObjectId
_CfprApLsmaintMaintPolicyInstanceId_Object = MibTableColumn
cfprApLsmaintMaintPolicyInstanceId = _CfprApLsmaintMaintPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 1),
    _CfprApLsmaintMaintPolicyInstanceId_Type()
)
cfprApLsmaintMaintPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApLsmaintMaintPolicyDn_Type = CfprApManagedObjectDn
_CfprApLsmaintMaintPolicyDn_Object = MibTableColumn
cfprApLsmaintMaintPolicyDn = _CfprApLsmaintMaintPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 2),
    _CfprApLsmaintMaintPolicyDn_Type()
)
cfprApLsmaintMaintPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyDn.setDescription("Cisco Firepower lsmaint:MaintPolicy:dn managed object property")
_CfprApLsmaintMaintPolicyRn_Type = SnmpAdminString
_CfprApLsmaintMaintPolicyRn_Object = MibTableColumn
cfprApLsmaintMaintPolicyRn = _CfprApLsmaintMaintPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 3),
    _CfprApLsmaintMaintPolicyRn_Type()
)
cfprApLsmaintMaintPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyRn.setDescription("Cisco Firepower lsmaint:MaintPolicy:rn managed object property")
_CfprApLsmaintMaintPolicyDescr_Type = SnmpAdminString
_CfprApLsmaintMaintPolicyDescr_Object = MibTableColumn
cfprApLsmaintMaintPolicyDescr = _CfprApLsmaintMaintPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 4),
    _CfprApLsmaintMaintPolicyDescr_Type()
)
cfprApLsmaintMaintPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyDescr.setDescription("Cisco Firepower lsmaint:MaintPolicy:descr managed object property")
_CfprApLsmaintMaintPolicyIntId_Type = SnmpAdminString
_CfprApLsmaintMaintPolicyIntId_Object = MibTableColumn
cfprApLsmaintMaintPolicyIntId = _CfprApLsmaintMaintPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 5),
    _CfprApLsmaintMaintPolicyIntId_Type()
)
cfprApLsmaintMaintPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyIntId.setDescription("Cisco Firepower lsmaint:MaintPolicy:intId managed object property")
_CfprApLsmaintMaintPolicyName_Type = SnmpAdminString
_CfprApLsmaintMaintPolicyName_Object = MibTableColumn
cfprApLsmaintMaintPolicyName = _CfprApLsmaintMaintPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 6),
    _CfprApLsmaintMaintPolicyName_Type()
)
cfprApLsmaintMaintPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyName.setDescription("Cisco Firepower lsmaint:MaintPolicy:name managed object property")
_CfprApLsmaintMaintPolicyOperSchedName_Type = SnmpAdminString
_CfprApLsmaintMaintPolicyOperSchedName_Object = MibTableColumn
cfprApLsmaintMaintPolicyOperSchedName = _CfprApLsmaintMaintPolicyOperSchedName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 7),
    _CfprApLsmaintMaintPolicyOperSchedName_Type()
)
cfprApLsmaintMaintPolicyOperSchedName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyOperSchedName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyOperSchedName.setDescription("Cisco Firepower lsmaint:MaintPolicy:operSchedName managed object property")
_CfprApLsmaintMaintPolicyPolicyLevel_Type = Gauge32
_CfprApLsmaintMaintPolicyPolicyLevel_Object = MibTableColumn
cfprApLsmaintMaintPolicyPolicyLevel = _CfprApLsmaintMaintPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 8),
    _CfprApLsmaintMaintPolicyPolicyLevel_Type()
)
cfprApLsmaintMaintPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyPolicyLevel.setDescription("Cisco Firepower lsmaint:MaintPolicy:policyLevel managed object property")
_CfprApLsmaintMaintPolicyPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApLsmaintMaintPolicyPolicyOwner_Object = MibTableColumn
cfprApLsmaintMaintPolicyPolicyOwner = _CfprApLsmaintMaintPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 9),
    _CfprApLsmaintMaintPolicyPolicyOwner_Type()
)
cfprApLsmaintMaintPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyPolicyOwner.setDescription("Cisco Firepower lsmaint:MaintPolicy:policyOwner managed object property")
_CfprApLsmaintMaintPolicySchedName_Type = SnmpAdminString
_CfprApLsmaintMaintPolicySchedName_Object = MibTableColumn
cfprApLsmaintMaintPolicySchedName = _CfprApLsmaintMaintPolicySchedName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 10),
    _CfprApLsmaintMaintPolicySchedName_Type()
)
cfprApLsmaintMaintPolicySchedName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicySchedName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicySchedName.setDescription("Cisco Firepower lsmaint:MaintPolicy:schedName managed object property")
_CfprApLsmaintMaintPolicyUptimeDisr_Type = CfprApTrigAckMode
_CfprApLsmaintMaintPolicyUptimeDisr_Object = MibTableColumn
cfprApLsmaintMaintPolicyUptimeDisr = _CfprApLsmaintMaintPolicyUptimeDisr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 48, 2, 1, 11),
    _CfprApLsmaintMaintPolicyUptimeDisr_Type()
)
cfprApLsmaintMaintPolicyUptimeDisr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyUptimeDisr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApLsmaintMaintPolicyUptimeDisr.setDescription("Cisco Firepower lsmaint:MaintPolicy:uptimeDisr managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-LSMAINT-MIB",
    **{"cfprApLsmaintObjects": cfprApLsmaintObjects,
       "cfprApLsmaintAckTable": cfprApLsmaintAckTable,
       "cfprApLsmaintAckEntry": cfprApLsmaintAckEntry,
       "cfprApLsmaintAckInstanceId": cfprApLsmaintAckInstanceId,
       "cfprApLsmaintAckDn": cfprApLsmaintAckDn,
       "cfprApLsmaintAckRn": cfprApLsmaintAckRn,
       "cfprApLsmaintAckAcked": cfprApLsmaintAckAcked,
       "cfprApLsmaintAckAckedBy": cfprApLsmaintAckAckedBy,
       "cfprApLsmaintAckAdminState": cfprApLsmaintAckAdminState,
       "cfprApLsmaintAckAutoDelete": cfprApLsmaintAckAutoDelete,
       "cfprApLsmaintAckChangeBy": cfprApLsmaintAckChangeBy,
       "cfprApLsmaintAckChangeDetails": cfprApLsmaintAckChangeDetails,
       "cfprApLsmaintAckChangeMode": cfprApLsmaintAckChangeMode,
       "cfprApLsmaintAckChanges": cfprApLsmaintAckChanges,
       "cfprApLsmaintAckConfigIssues": cfprApLsmaintAckConfigIssues,
       "cfprApLsmaintAckDeploymentMode": cfprApLsmaintAckDeploymentMode,
       "cfprApLsmaintAckDescr": cfprApLsmaintAckDescr,
       "cfprApLsmaintAckDisr": cfprApLsmaintAckDisr,
       "cfprApLsmaintAckIgnoreCap": cfprApLsmaintAckIgnoreCap,
       "cfprApLsmaintAckIntId": cfprApLsmaintAckIntId,
       "cfprApLsmaintAckModified": cfprApLsmaintAckModified,
       "cfprApLsmaintAckName": cfprApLsmaintAckName,
       "cfprApLsmaintAckOldPnDn": cfprApLsmaintAckOldPnDn,
       "cfprApLsmaintAckOperScheduler": cfprApLsmaintAckOperScheduler,
       "cfprApLsmaintAckOperState": cfprApLsmaintAckOperState,
       "cfprApLsmaintAckPolicyLevel": cfprApLsmaintAckPolicyLevel,
       "cfprApLsmaintAckPolicyOwner": cfprApLsmaintAckPolicyOwner,
       "cfprApLsmaintAckPrevOperState": cfprApLsmaintAckPrevOperState,
       "cfprApLsmaintAckScheduler": cfprApLsmaintAckScheduler,
       "cfprApLsmaintMaintPolicyTable": cfprApLsmaintMaintPolicyTable,
       "cfprApLsmaintMaintPolicyEntry": cfprApLsmaintMaintPolicyEntry,
       "cfprApLsmaintMaintPolicyInstanceId": cfprApLsmaintMaintPolicyInstanceId,
       "cfprApLsmaintMaintPolicyDn": cfprApLsmaintMaintPolicyDn,
       "cfprApLsmaintMaintPolicyRn": cfprApLsmaintMaintPolicyRn,
       "cfprApLsmaintMaintPolicyDescr": cfprApLsmaintMaintPolicyDescr,
       "cfprApLsmaintMaintPolicyIntId": cfprApLsmaintMaintPolicyIntId,
       "cfprApLsmaintMaintPolicyName": cfprApLsmaintMaintPolicyName,
       "cfprApLsmaintMaintPolicyOperSchedName": cfprApLsmaintMaintPolicyOperSchedName,
       "cfprApLsmaintMaintPolicyPolicyLevel": cfprApLsmaintMaintPolicyPolicyLevel,
       "cfprApLsmaintMaintPolicyPolicyOwner": cfprApLsmaintMaintPolicyPolicyOwner,
       "cfprApLsmaintMaintPolicySchedName": cfprApLsmaintMaintPolicySchedName,
       "cfprApLsmaintMaintPolicyUptimeDisr": cfprApLsmaintMaintPolicyUptimeDisr}
)
