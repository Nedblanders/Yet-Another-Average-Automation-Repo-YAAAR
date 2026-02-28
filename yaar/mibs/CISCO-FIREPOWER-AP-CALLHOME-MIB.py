# SNMP MIB module (CISCO-FIREPOWER-AP-CALLHOME-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-CALLHOME-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:19:28 2026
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

(CfprApCallhomeAdminState,
 CfprApCallhomeAlertGroup,
 CfprApCallhomeAlertGroups,
 CfprApCallhomeAlertLevel,
 CfprApCallhomeAlertMessageSubtype,
 CfprApCallhomeAlertMessageType,
 CfprApCallhomeAlertThrottlingAdminState,
 CfprApCallhomeAnonymousReportingAdminState,
 CfprApCallhomeCallhomeProtocol,
 CfprApCallhomeEpConfigState,
 CfprApCallhomeEpFsmCurrentFsm,
 CfprApCallhomeEpFsmStageName,
 CfprApCallhomeEpFsmTaskItem,
 CfprApCallhomeFormat,
 CfprApCallhomeHttpProxyEnable,
 CfprApCallhomeLevel,
 CfprApCallhomePolicyAdminState,
 CfprApCallhomeReportingType,
 CfprApCallhomeUrgency,
 CfprApConditionCallHomeCause,
 CfprApConditionRemoteInvRslt,
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus,
 CfprApPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApCallhomeAdminState",
    "CfprApCallhomeAlertGroup",
    "CfprApCallhomeAlertGroups",
    "CfprApCallhomeAlertLevel",
    "CfprApCallhomeAlertMessageSubtype",
    "CfprApCallhomeAlertMessageType",
    "CfprApCallhomeAlertThrottlingAdminState",
    "CfprApCallhomeAnonymousReportingAdminState",
    "CfprApCallhomeCallhomeProtocol",
    "CfprApCallhomeEpConfigState",
    "CfprApCallhomeEpFsmCurrentFsm",
    "CfprApCallhomeEpFsmStageName",
    "CfprApCallhomeEpFsmTaskItem",
    "CfprApCallhomeFormat",
    "CfprApCallhomeHttpProxyEnable",
    "CfprApCallhomeLevel",
    "CfprApCallhomePolicyAdminState",
    "CfprApCallhomeReportingType",
    "CfprApCallhomeUrgency",
    "CfprApConditionCallHomeCause",
    "CfprApConditionRemoteInvRslt",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApPolicyPolicyOwner")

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

cfprApCallhomeObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7)
)
if mibBuilder.loadTexts:
    cfprApCallhomeObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApCallhomeObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApCallhomeObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApCallhomeObjects.setDescription("MIB representation of the Cisco Firepower CALLHOME management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApCallhomeAnonymousReportingTable_Object = MibTable
cfprApCallhomeAnonymousReportingTable = _CfprApCallhomeAnonymousReportingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingTable.setDescription("Cisco Firepower callhome:AnonymousReporting managed object table")
_CfprApCallhomeAnonymousReportingEntry_Object = MibTableRow
cfprApCallhomeAnonymousReportingEntry = _CfprApCallhomeAnonymousReportingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1)
)
cfprApCallhomeAnonymousReportingEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeAnonymousReportingInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingEntry.setDescription("Entry for the cfprApCallhomeAnonymousReportingTable table.")
_CfprApCallhomeAnonymousReportingInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeAnonymousReportingInstanceId_Object = MibTableColumn
cfprApCallhomeAnonymousReportingInstanceId = _CfprApCallhomeAnonymousReportingInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1, 1),
    _CfprApCallhomeAnonymousReportingInstanceId_Type()
)
cfprApCallhomeAnonymousReportingInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeAnonymousReportingDn_Type = CfprApManagedObjectDn
_CfprApCallhomeAnonymousReportingDn_Object = MibTableColumn
cfprApCallhomeAnonymousReportingDn = _CfprApCallhomeAnonymousReportingDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1, 2),
    _CfprApCallhomeAnonymousReportingDn_Type()
)
cfprApCallhomeAnonymousReportingDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingDn.setDescription("Cisco Firepower callhome:AnonymousReporting:dn managed object property")
_CfprApCallhomeAnonymousReportingRn_Type = SnmpAdminString
_CfprApCallhomeAnonymousReportingRn_Object = MibTableColumn
cfprApCallhomeAnonymousReportingRn = _CfprApCallhomeAnonymousReportingRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1, 3),
    _CfprApCallhomeAnonymousReportingRn_Type()
)
cfprApCallhomeAnonymousReportingRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingRn.setDescription("Cisco Firepower callhome:AnonymousReporting:rn managed object property")
_CfprApCallhomeAnonymousReportingAdminState_Type = CfprApCallhomeAnonymousReportingAdminState
_CfprApCallhomeAnonymousReportingAdminState_Object = MibTableColumn
cfprApCallhomeAnonymousReportingAdminState = _CfprApCallhomeAnonymousReportingAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1, 4),
    _CfprApCallhomeAnonymousReportingAdminState_Type()
)
cfprApCallhomeAnonymousReportingAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingAdminState.setDescription("Cisco Firepower callhome:AnonymousReporting:adminState managed object property")
_CfprApCallhomeAnonymousReportingCount_Type = Gauge32
_CfprApCallhomeAnonymousReportingCount_Object = MibTableColumn
cfprApCallhomeAnonymousReportingCount = _CfprApCallhomeAnonymousReportingCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1, 5),
    _CfprApCallhomeAnonymousReportingCount_Type()
)
cfprApCallhomeAnonymousReportingCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingCount.setDescription("Cisco Firepower callhome:AnonymousReporting:count managed object property")
_CfprApCallhomeAnonymousReportingSleepInterval_Type = Gauge32
_CfprApCallhomeAnonymousReportingSleepInterval_Object = MibTableColumn
cfprApCallhomeAnonymousReportingSleepInterval = _CfprApCallhomeAnonymousReportingSleepInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1, 6),
    _CfprApCallhomeAnonymousReportingSleepInterval_Type()
)
cfprApCallhomeAnonymousReportingSleepInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingSleepInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingSleepInterval.setDescription("Cisco Firepower callhome:AnonymousReporting:sleepInterval managed object property")
_CfprApCallhomeAnonymousReportingUserAcknowledged_Type = TruthValue
_CfprApCallhomeAnonymousReportingUserAcknowledged_Object = MibTableColumn
cfprApCallhomeAnonymousReportingUserAcknowledged = _CfprApCallhomeAnonymousReportingUserAcknowledged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 1, 1, 7),
    _CfprApCallhomeAnonymousReportingUserAcknowledged_Type()
)
cfprApCallhomeAnonymousReportingUserAcknowledged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingUserAcknowledged.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeAnonymousReportingUserAcknowledged.setDescription("Cisco Firepower callhome:AnonymousReporting:userAcknowledged managed object property")
_CfprApCallhomeDestTable_Object = MibTable
cfprApCallhomeDestTable = _CfprApCallhomeDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cfprApCallhomeDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestTable.setDescription("Cisco Firepower callhome:Dest managed object table")
_CfprApCallhomeDestEntry_Object = MibTableRow
cfprApCallhomeDestEntry = _CfprApCallhomeDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2, 1)
)
cfprApCallhomeDestEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeDestInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestEntry.setDescription("Entry for the cfprApCallhomeDestTable table.")
_CfprApCallhomeDestInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeDestInstanceId_Object = MibTableColumn
cfprApCallhomeDestInstanceId = _CfprApCallhomeDestInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2, 1, 1),
    _CfprApCallhomeDestInstanceId_Type()
)
cfprApCallhomeDestInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeDestInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeDestDn_Type = CfprApManagedObjectDn
_CfprApCallhomeDestDn_Object = MibTableColumn
cfprApCallhomeDestDn = _CfprApCallhomeDestDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2, 1, 2),
    _CfprApCallhomeDestDn_Type()
)
cfprApCallhomeDestDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeDestDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestDn.setDescription("Cisco Firepower callhome:Dest:dn managed object property")
_CfprApCallhomeDestRn_Type = SnmpAdminString
_CfprApCallhomeDestRn_Object = MibTableColumn
cfprApCallhomeDestRn = _CfprApCallhomeDestRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2, 1, 3),
    _CfprApCallhomeDestRn_Type()
)
cfprApCallhomeDestRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeDestRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestRn.setDescription("Cisco Firepower callhome:Dest:rn managed object property")
_CfprApCallhomeDestAddress_Type = SnmpAdminString
_CfprApCallhomeDestAddress_Object = MibTableColumn
cfprApCallhomeDestAddress = _CfprApCallhomeDestAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2, 1, 4),
    _CfprApCallhomeDestAddress_Type()
)
cfprApCallhomeDestAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeDestAddress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestAddress.setDescription("Cisco Firepower callhome:Dest:address managed object property")
_CfprApCallhomeDestName_Type = SnmpAdminString
_CfprApCallhomeDestName_Object = MibTableColumn
cfprApCallhomeDestName = _CfprApCallhomeDestName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2, 1, 5),
    _CfprApCallhomeDestName_Type()
)
cfprApCallhomeDestName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeDestName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestName.setDescription("Cisco Firepower callhome:Dest:name managed object property")
_CfprApCallhomeDestProtocol_Type = CfprApCallhomeCallhomeProtocol
_CfprApCallhomeDestProtocol_Object = MibTableColumn
cfprApCallhomeDestProtocol = _CfprApCallhomeDestProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 2, 1, 6),
    _CfprApCallhomeDestProtocol_Type()
)
cfprApCallhomeDestProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeDestProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeDestProtocol.setDescription("Cisco Firepower callhome:Dest:protocol managed object property")
_CfprApCallhomeEpTable_Object = MibTable
cfprApCallhomeEpTable = _CfprApCallhomeEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpTable.setDescription("Cisco Firepower callhome:Ep managed object table")
_CfprApCallhomeEpEntry_Object = MibTableRow
cfprApCallhomeEpEntry = _CfprApCallhomeEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1)
)
cfprApCallhomeEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpEntry.setDescription("Entry for the cfprApCallhomeEpTable table.")
_CfprApCallhomeEpInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeEpInstanceId_Object = MibTableColumn
cfprApCallhomeEpInstanceId = _CfprApCallhomeEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 1),
    _CfprApCallhomeEpInstanceId_Type()
)
cfprApCallhomeEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeEpDn_Type = CfprApManagedObjectDn
_CfprApCallhomeEpDn_Object = MibTableColumn
cfprApCallhomeEpDn = _CfprApCallhomeEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 2),
    _CfprApCallhomeEpDn_Type()
)
cfprApCallhomeEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpDn.setDescription("Cisco Firepower callhome:Ep:dn managed object property")
_CfprApCallhomeEpRn_Type = SnmpAdminString
_CfprApCallhomeEpRn_Object = MibTableColumn
cfprApCallhomeEpRn = _CfprApCallhomeEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 3),
    _CfprApCallhomeEpRn_Type()
)
cfprApCallhomeEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpRn.setDescription("Cisco Firepower callhome:Ep:rn managed object property")
_CfprApCallhomeEpAdminState_Type = CfprApCallhomeAdminState
_CfprApCallhomeEpAdminState_Object = MibTableColumn
cfprApCallhomeEpAdminState = _CfprApCallhomeEpAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 4),
    _CfprApCallhomeEpAdminState_Type()
)
cfprApCallhomeEpAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpAdminState.setDescription("Cisco Firepower callhome:Ep:adminState managed object property")
_CfprApCallhomeEpAlertThrottlingAdminState_Type = CfprApCallhomeAlertThrottlingAdminState
_CfprApCallhomeEpAlertThrottlingAdminState_Object = MibTableColumn
cfprApCallhomeEpAlertThrottlingAdminState = _CfprApCallhomeEpAlertThrottlingAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 5),
    _CfprApCallhomeEpAlertThrottlingAdminState_Type()
)
cfprApCallhomeEpAlertThrottlingAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpAlertThrottlingAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpAlertThrottlingAdminState.setDescription("Cisco Firepower callhome:Ep:alertThrottlingAdminState managed object property")
_CfprApCallhomeEpConfigState_Type = CfprApCallhomeEpConfigState
_CfprApCallhomeEpConfigState_Object = MibTableColumn
cfprApCallhomeEpConfigState = _CfprApCallhomeEpConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 6),
    _CfprApCallhomeEpConfigState_Type()
)
cfprApCallhomeEpConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpConfigState.setDescription("Cisco Firepower callhome:Ep:configState managed object property")
_CfprApCallhomeEpDescr_Type = SnmpAdminString
_CfprApCallhomeEpDescr_Object = MibTableColumn
cfprApCallhomeEpDescr = _CfprApCallhomeEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 7),
    _CfprApCallhomeEpDescr_Type()
)
cfprApCallhomeEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpDescr.setDescription("Cisco Firepower callhome:Ep:descr managed object property")
_CfprApCallhomeEpFsmDescr_Type = SnmpAdminString
_CfprApCallhomeEpFsmDescr_Object = MibTableColumn
cfprApCallhomeEpFsmDescr = _CfprApCallhomeEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 8),
    _CfprApCallhomeEpFsmDescr_Type()
)
cfprApCallhomeEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmDescr.setDescription("Cisco Firepower callhome:Ep:fsmDescr managed object property")
_CfprApCallhomeEpFsmPrev_Type = SnmpAdminString
_CfprApCallhomeEpFsmPrev_Object = MibTableColumn
cfprApCallhomeEpFsmPrev = _CfprApCallhomeEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 9),
    _CfprApCallhomeEpFsmPrev_Type()
)
cfprApCallhomeEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmPrev.setDescription("Cisco Firepower callhome:Ep:fsmPrev managed object property")
_CfprApCallhomeEpFsmProgr_Type = Gauge32
_CfprApCallhomeEpFsmProgr_Object = MibTableColumn
cfprApCallhomeEpFsmProgr = _CfprApCallhomeEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 10),
    _CfprApCallhomeEpFsmProgr_Type()
)
cfprApCallhomeEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmProgr.setDescription("Cisco Firepower callhome:Ep:fsmProgr managed object property")
_CfprApCallhomeEpFsmRmtInvErrCode_Type = Gauge32
_CfprApCallhomeEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApCallhomeEpFsmRmtInvErrCode = _CfprApCallhomeEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 11),
    _CfprApCallhomeEpFsmRmtInvErrCode_Type()
)
cfprApCallhomeEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtInvErrCode.setDescription("Cisco Firepower callhome:Ep:fsmRmtInvErrCode managed object property")
_CfprApCallhomeEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApCallhomeEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApCallhomeEpFsmRmtInvErrDescr = _CfprApCallhomeEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 12),
    _CfprApCallhomeEpFsmRmtInvErrDescr_Type()
)
cfprApCallhomeEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtInvErrDescr.setDescription("Cisco Firepower callhome:Ep:fsmRmtInvErrDescr managed object property")
_CfprApCallhomeEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApCallhomeEpFsmRmtInvRslt_Object = MibTableColumn
cfprApCallhomeEpFsmRmtInvRslt = _CfprApCallhomeEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 13),
    _CfprApCallhomeEpFsmRmtInvRslt_Type()
)
cfprApCallhomeEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtInvRslt.setDescription("Cisco Firepower callhome:Ep:fsmRmtInvRslt managed object property")
_CfprApCallhomeEpFsmStageDescr_Type = SnmpAdminString
_CfprApCallhomeEpFsmStageDescr_Object = MibTableColumn
cfprApCallhomeEpFsmStageDescr = _CfprApCallhomeEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 14),
    _CfprApCallhomeEpFsmStageDescr_Type()
)
cfprApCallhomeEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageDescr.setDescription("Cisco Firepower callhome:Ep:fsmStageDescr managed object property")
_CfprApCallhomeEpFsmStamp_Type = DateAndTime
_CfprApCallhomeEpFsmStamp_Object = MibTableColumn
cfprApCallhomeEpFsmStamp = _CfprApCallhomeEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 15),
    _CfprApCallhomeEpFsmStamp_Type()
)
cfprApCallhomeEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStamp.setDescription("Cisco Firepower callhome:Ep:fsmStamp managed object property")
_CfprApCallhomeEpFsmStatus_Type = SnmpAdminString
_CfprApCallhomeEpFsmStatus_Object = MibTableColumn
cfprApCallhomeEpFsmStatus = _CfprApCallhomeEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 16),
    _CfprApCallhomeEpFsmStatus_Type()
)
cfprApCallhomeEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStatus.setDescription("Cisco Firepower callhome:Ep:fsmStatus managed object property")
_CfprApCallhomeEpFsmTry_Type = Gauge32
_CfprApCallhomeEpFsmTry_Object = MibTableColumn
cfprApCallhomeEpFsmTry = _CfprApCallhomeEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 17),
    _CfprApCallhomeEpFsmTry_Type()
)
cfprApCallhomeEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTry.setDescription("Cisco Firepower callhome:Ep:fsmTry managed object property")
_CfprApCallhomeEpIntId_Type = SnmpAdminString
_CfprApCallhomeEpIntId_Object = MibTableColumn
cfprApCallhomeEpIntId = _CfprApCallhomeEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 18),
    _CfprApCallhomeEpIntId_Type()
)
cfprApCallhomeEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpIntId.setDescription("Cisco Firepower callhome:Ep:intId managed object property")
_CfprApCallhomeEpName_Type = SnmpAdminString
_CfprApCallhomeEpName_Object = MibTableColumn
cfprApCallhomeEpName = _CfprApCallhomeEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 19),
    _CfprApCallhomeEpName_Type()
)
cfprApCallhomeEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpName.setDescription("Cisco Firepower callhome:Ep:name managed object property")
_CfprApCallhomeEpPolicyLevel_Type = Gauge32
_CfprApCallhomeEpPolicyLevel_Object = MibTableColumn
cfprApCallhomeEpPolicyLevel = _CfprApCallhomeEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 20),
    _CfprApCallhomeEpPolicyLevel_Type()
)
cfprApCallhomeEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpPolicyLevel.setDescription("Cisco Firepower callhome:Ep:policyLevel managed object property")
_CfprApCallhomeEpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCallhomeEpPolicyOwner_Object = MibTableColumn
cfprApCallhomeEpPolicyOwner = _CfprApCallhomeEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 3, 1, 21),
    _CfprApCallhomeEpPolicyOwner_Type()
)
cfprApCallhomeEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpPolicyOwner.setDescription("Cisco Firepower callhome:Ep:policyOwner managed object property")
_CfprApCallhomeEpFsmTable_Object = MibTable
cfprApCallhomeEpFsmTable = _CfprApCallhomeEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4)
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTable.setDescription("Cisco Firepower callhome:EpFsm managed object table")
_CfprApCallhomeEpFsmEntry_Object = MibTableRow
cfprApCallhomeEpFsmEntry = _CfprApCallhomeEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1)
)
cfprApCallhomeEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmEntry.setDescription("Entry for the cfprApCallhomeEpFsmTable table.")
_CfprApCallhomeEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeEpFsmInstanceId_Object = MibTableColumn
cfprApCallhomeEpFsmInstanceId = _CfprApCallhomeEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 1),
    _CfprApCallhomeEpFsmInstanceId_Type()
)
cfprApCallhomeEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeEpFsmDn_Type = CfprApManagedObjectDn
_CfprApCallhomeEpFsmDn_Object = MibTableColumn
cfprApCallhomeEpFsmDn = _CfprApCallhomeEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 2),
    _CfprApCallhomeEpFsmDn_Type()
)
cfprApCallhomeEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmDn.setDescription("Cisco Firepower callhome:EpFsm:dn managed object property")
_CfprApCallhomeEpFsmRn_Type = SnmpAdminString
_CfprApCallhomeEpFsmRn_Object = MibTableColumn
cfprApCallhomeEpFsmRn = _CfprApCallhomeEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 3),
    _CfprApCallhomeEpFsmRn_Type()
)
cfprApCallhomeEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRn.setDescription("Cisco Firepower callhome:EpFsm:rn managed object property")
_CfprApCallhomeEpFsmCompletionTime_Type = DateAndTime
_CfprApCallhomeEpFsmCompletionTime_Object = MibTableColumn
cfprApCallhomeEpFsmCompletionTime = _CfprApCallhomeEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 4),
    _CfprApCallhomeEpFsmCompletionTime_Type()
)
cfprApCallhomeEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmCompletionTime.setDescription("Cisco Firepower callhome:EpFsm:completionTime managed object property")
_CfprApCallhomeEpFsmCurrentFsm_Type = CfprApCallhomeEpFsmCurrentFsm
_CfprApCallhomeEpFsmCurrentFsm_Object = MibTableColumn
cfprApCallhomeEpFsmCurrentFsm = _CfprApCallhomeEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 5),
    _CfprApCallhomeEpFsmCurrentFsm_Type()
)
cfprApCallhomeEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmCurrentFsm.setDescription("Cisco Firepower callhome:EpFsm:currentFsm managed object property")
_CfprApCallhomeEpFsmDescrData_Type = SnmpAdminString
_CfprApCallhomeEpFsmDescrData_Object = MibTableColumn
cfprApCallhomeEpFsmDescrData = _CfprApCallhomeEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 6),
    _CfprApCallhomeEpFsmDescrData_Type()
)
cfprApCallhomeEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmDescrData.setDescription("Cisco Firepower callhome:EpFsm:descr managed object property")
_CfprApCallhomeEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApCallhomeEpFsmFsmStatus_Object = MibTableColumn
cfprApCallhomeEpFsmFsmStatus = _CfprApCallhomeEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 7),
    _CfprApCallhomeEpFsmFsmStatus_Type()
)
cfprApCallhomeEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmFsmStatus.setDescription("Cisco Firepower callhome:EpFsm:fsmStatus managed object property")
_CfprApCallhomeEpFsmProgress_Type = Gauge32
_CfprApCallhomeEpFsmProgress_Object = MibTableColumn
cfprApCallhomeEpFsmProgress = _CfprApCallhomeEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 8),
    _CfprApCallhomeEpFsmProgress_Type()
)
cfprApCallhomeEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmProgress.setDescription("Cisco Firepower callhome:EpFsm:progress managed object property")
_CfprApCallhomeEpFsmRmtErrCode_Type = Gauge32
_CfprApCallhomeEpFsmRmtErrCode_Object = MibTableColumn
cfprApCallhomeEpFsmRmtErrCode = _CfprApCallhomeEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 9),
    _CfprApCallhomeEpFsmRmtErrCode_Type()
)
cfprApCallhomeEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtErrCode.setDescription("Cisco Firepower callhome:EpFsm:rmtErrCode managed object property")
_CfprApCallhomeEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApCallhomeEpFsmRmtErrDescr_Object = MibTableColumn
cfprApCallhomeEpFsmRmtErrDescr = _CfprApCallhomeEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 10),
    _CfprApCallhomeEpFsmRmtErrDescr_Type()
)
cfprApCallhomeEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtErrDescr.setDescription("Cisco Firepower callhome:EpFsm:rmtErrDescr managed object property")
_CfprApCallhomeEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApCallhomeEpFsmRmtRslt_Object = MibTableColumn
cfprApCallhomeEpFsmRmtRslt = _CfprApCallhomeEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 4, 1, 11),
    _CfprApCallhomeEpFsmRmtRslt_Type()
)
cfprApCallhomeEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmRmtRslt.setDescription("Cisco Firepower callhome:EpFsm:rmtRslt managed object property")
_CfprApCallhomeEpFsmStageTable_Object = MibTable
cfprApCallhomeEpFsmStageTable = _CfprApCallhomeEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5)
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageTable.setDescription("Cisco Firepower callhome:EpFsmStage managed object table")
_CfprApCallhomeEpFsmStageEntry_Object = MibTableRow
cfprApCallhomeEpFsmStageEntry = _CfprApCallhomeEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1)
)
cfprApCallhomeEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageEntry.setDescription("Entry for the cfprApCallhomeEpFsmStageTable table.")
_CfprApCallhomeEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeEpFsmStageInstanceId_Object = MibTableColumn
cfprApCallhomeEpFsmStageInstanceId = _CfprApCallhomeEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 1),
    _CfprApCallhomeEpFsmStageInstanceId_Type()
)
cfprApCallhomeEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApCallhomeEpFsmStageDn_Object = MibTableColumn
cfprApCallhomeEpFsmStageDn = _CfprApCallhomeEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 2),
    _CfprApCallhomeEpFsmStageDn_Type()
)
cfprApCallhomeEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageDn.setDescription("Cisco Firepower callhome:EpFsmStage:dn managed object property")
_CfprApCallhomeEpFsmStageRn_Type = SnmpAdminString
_CfprApCallhomeEpFsmStageRn_Object = MibTableColumn
cfprApCallhomeEpFsmStageRn = _CfprApCallhomeEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 3),
    _CfprApCallhomeEpFsmStageRn_Type()
)
cfprApCallhomeEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageRn.setDescription("Cisco Firepower callhome:EpFsmStage:rn managed object property")
_CfprApCallhomeEpFsmStageDescrData_Type = SnmpAdminString
_CfprApCallhomeEpFsmStageDescrData_Object = MibTableColumn
cfprApCallhomeEpFsmStageDescrData = _CfprApCallhomeEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 4),
    _CfprApCallhomeEpFsmStageDescrData_Type()
)
cfprApCallhomeEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageDescrData.setDescription("Cisco Firepower callhome:EpFsmStage:descr managed object property")
_CfprApCallhomeEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApCallhomeEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApCallhomeEpFsmStageLastUpdateTime = _CfprApCallhomeEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 5),
    _CfprApCallhomeEpFsmStageLastUpdateTime_Type()
)
cfprApCallhomeEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageLastUpdateTime.setDescription("Cisco Firepower callhome:EpFsmStage:lastUpdateTime managed object property")
_CfprApCallhomeEpFsmStageName_Type = CfprApCallhomeEpFsmStageName
_CfprApCallhomeEpFsmStageName_Object = MibTableColumn
cfprApCallhomeEpFsmStageName = _CfprApCallhomeEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 6),
    _CfprApCallhomeEpFsmStageName_Type()
)
cfprApCallhomeEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageName.setDescription("Cisco Firepower callhome:EpFsmStage:name managed object property")
_CfprApCallhomeEpFsmStageOrder_Type = Gauge32
_CfprApCallhomeEpFsmStageOrder_Object = MibTableColumn
cfprApCallhomeEpFsmStageOrder = _CfprApCallhomeEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 7),
    _CfprApCallhomeEpFsmStageOrder_Type()
)
cfprApCallhomeEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageOrder.setDescription("Cisco Firepower callhome:EpFsmStage:order managed object property")
_CfprApCallhomeEpFsmStageRetry_Type = Gauge32
_CfprApCallhomeEpFsmStageRetry_Object = MibTableColumn
cfprApCallhomeEpFsmStageRetry = _CfprApCallhomeEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 8),
    _CfprApCallhomeEpFsmStageRetry_Type()
)
cfprApCallhomeEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageRetry.setDescription("Cisco Firepower callhome:EpFsmStage:retry managed object property")
_CfprApCallhomeEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApCallhomeEpFsmStageStageStatus_Object = MibTableColumn
cfprApCallhomeEpFsmStageStageStatus = _CfprApCallhomeEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 5, 1, 9),
    _CfprApCallhomeEpFsmStageStageStatus_Type()
)
cfprApCallhomeEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmStageStageStatus.setDescription("Cisco Firepower callhome:EpFsmStage:stageStatus managed object property")
_CfprApCallhomeEpFsmTaskTable_Object = MibTable
cfprApCallhomeEpFsmTaskTable = _CfprApCallhomeEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6)
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskTable.setDescription("Cisco Firepower callhome:EpFsmTask managed object table")
_CfprApCallhomeEpFsmTaskEntry_Object = MibTableRow
cfprApCallhomeEpFsmTaskEntry = _CfprApCallhomeEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1)
)
cfprApCallhomeEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskEntry.setDescription("Entry for the cfprApCallhomeEpFsmTaskTable table.")
_CfprApCallhomeEpFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeEpFsmTaskInstanceId_Object = MibTableColumn
cfprApCallhomeEpFsmTaskInstanceId = _CfprApCallhomeEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1, 1),
    _CfprApCallhomeEpFsmTaskInstanceId_Type()
)
cfprApCallhomeEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeEpFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApCallhomeEpFsmTaskDn_Object = MibTableColumn
cfprApCallhomeEpFsmTaskDn = _CfprApCallhomeEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1, 2),
    _CfprApCallhomeEpFsmTaskDn_Type()
)
cfprApCallhomeEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskDn.setDescription("Cisco Firepower callhome:EpFsmTask:dn managed object property")
_CfprApCallhomeEpFsmTaskRn_Type = SnmpAdminString
_CfprApCallhomeEpFsmTaskRn_Object = MibTableColumn
cfprApCallhomeEpFsmTaskRn = _CfprApCallhomeEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1, 3),
    _CfprApCallhomeEpFsmTaskRn_Type()
)
cfprApCallhomeEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskRn.setDescription("Cisco Firepower callhome:EpFsmTask:rn managed object property")
_CfprApCallhomeEpFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApCallhomeEpFsmTaskCompletion_Object = MibTableColumn
cfprApCallhomeEpFsmTaskCompletion = _CfprApCallhomeEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1, 4),
    _CfprApCallhomeEpFsmTaskCompletion_Type()
)
cfprApCallhomeEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskCompletion.setDescription("Cisco Firepower callhome:EpFsmTask:completion managed object property")
_CfprApCallhomeEpFsmTaskFlags_Type = CfprApFsmFlags
_CfprApCallhomeEpFsmTaskFlags_Object = MibTableColumn
cfprApCallhomeEpFsmTaskFlags = _CfprApCallhomeEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1, 5),
    _CfprApCallhomeEpFsmTaskFlags_Type()
)
cfprApCallhomeEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskFlags.setDescription("Cisco Firepower callhome:EpFsmTask:flags managed object property")
_CfprApCallhomeEpFsmTaskItem_Type = CfprApCallhomeEpFsmTaskItem
_CfprApCallhomeEpFsmTaskItem_Object = MibTableColumn
cfprApCallhomeEpFsmTaskItem = _CfprApCallhomeEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1, 6),
    _CfprApCallhomeEpFsmTaskItem_Type()
)
cfprApCallhomeEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskItem.setDescription("Cisco Firepower callhome:EpFsmTask:item managed object property")
_CfprApCallhomeEpFsmTaskSeqId_Type = Gauge32
_CfprApCallhomeEpFsmTaskSeqId_Object = MibTableColumn
cfprApCallhomeEpFsmTaskSeqId = _CfprApCallhomeEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 6, 1, 7),
    _CfprApCallhomeEpFsmTaskSeqId_Type()
)
cfprApCallhomeEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeEpFsmTaskSeqId.setDescription("Cisco Firepower callhome:EpFsmTask:seqId managed object property")
_CfprApCallhomeHttpProxyTable_Object = MibTable
cfprApCallhomeHttpProxyTable = _CfprApCallhomeHttpProxyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7)
)
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyTable.setDescription("Cisco Firepower callhome:HttpProxy managed object table")
_CfprApCallhomeHttpProxyEntry_Object = MibTableRow
cfprApCallhomeHttpProxyEntry = _CfprApCallhomeHttpProxyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7, 1)
)
cfprApCallhomeHttpProxyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeHttpProxyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyEntry.setDescription("Entry for the cfprApCallhomeHttpProxyTable table.")
_CfprApCallhomeHttpProxyInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeHttpProxyInstanceId_Object = MibTableColumn
cfprApCallhomeHttpProxyInstanceId = _CfprApCallhomeHttpProxyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7, 1, 1),
    _CfprApCallhomeHttpProxyInstanceId_Type()
)
cfprApCallhomeHttpProxyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeHttpProxyDn_Type = CfprApManagedObjectDn
_CfprApCallhomeHttpProxyDn_Object = MibTableColumn
cfprApCallhomeHttpProxyDn = _CfprApCallhomeHttpProxyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7, 1, 2),
    _CfprApCallhomeHttpProxyDn_Type()
)
cfprApCallhomeHttpProxyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyDn.setDescription("Cisco Firepower callhome:HttpProxy:dn managed object property")
_CfprApCallhomeHttpProxyRn_Type = SnmpAdminString
_CfprApCallhomeHttpProxyRn_Object = MibTableColumn
cfprApCallhomeHttpProxyRn = _CfprApCallhomeHttpProxyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7, 1, 3),
    _CfprApCallhomeHttpProxyRn_Type()
)
cfprApCallhomeHttpProxyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyRn.setDescription("Cisco Firepower callhome:HttpProxy:rn managed object property")
_CfprApCallhomeHttpProxyProxyServerEnable_Type = CfprApCallhomeHttpProxyEnable
_CfprApCallhomeHttpProxyProxyServerEnable_Object = MibTableColumn
cfprApCallhomeHttpProxyProxyServerEnable = _CfprApCallhomeHttpProxyProxyServerEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7, 1, 4),
    _CfprApCallhomeHttpProxyProxyServerEnable_Type()
)
cfprApCallhomeHttpProxyProxyServerEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyProxyServerEnable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyProxyServerEnable.setDescription("Cisco Firepower callhome:HttpProxy:proxyServerEnable managed object property")
_CfprApCallhomeHttpProxyProxyServerPort_Type = Gauge32
_CfprApCallhomeHttpProxyProxyServerPort_Object = MibTableColumn
cfprApCallhomeHttpProxyProxyServerPort = _CfprApCallhomeHttpProxyProxyServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7, 1, 5),
    _CfprApCallhomeHttpProxyProxyServerPort_Type()
)
cfprApCallhomeHttpProxyProxyServerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyProxyServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyProxyServerPort.setDescription("Cisco Firepower callhome:HttpProxy:proxyServerPort managed object property")
_CfprApCallhomeHttpProxyProxyServerUrl_Type = SnmpAdminString
_CfprApCallhomeHttpProxyProxyServerUrl_Object = MibTableColumn
cfprApCallhomeHttpProxyProxyServerUrl = _CfprApCallhomeHttpProxyProxyServerUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 7, 1, 6),
    _CfprApCallhomeHttpProxyProxyServerUrl_Type()
)
cfprApCallhomeHttpProxyProxyServerUrl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyProxyServerUrl.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeHttpProxyProxyServerUrl.setDescription("Cisco Firepower callhome:HttpProxy:proxyServerUrl managed object property")
_CfprApCallhomePeriodicSystemInventoryTable_Object = MibTable
cfprApCallhomePeriodicSystemInventoryTable = _CfprApCallhomePeriodicSystemInventoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8)
)
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTable.setDescription("Cisco Firepower callhome:PeriodicSystemInventory managed object table")
_CfprApCallhomePeriodicSystemInventoryEntry_Object = MibTableRow
cfprApCallhomePeriodicSystemInventoryEntry = _CfprApCallhomePeriodicSystemInventoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1)
)
cfprApCallhomePeriodicSystemInventoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomePeriodicSystemInventoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryEntry.setDescription("Entry for the cfprApCallhomePeriodicSystemInventoryTable table.")
_CfprApCallhomePeriodicSystemInventoryInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomePeriodicSystemInventoryInstanceId_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryInstanceId = _CfprApCallhomePeriodicSystemInventoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 1),
    _CfprApCallhomePeriodicSystemInventoryInstanceId_Type()
)
cfprApCallhomePeriodicSystemInventoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomePeriodicSystemInventoryDn_Type = CfprApManagedObjectDn
_CfprApCallhomePeriodicSystemInventoryDn_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryDn = _CfprApCallhomePeriodicSystemInventoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 2),
    _CfprApCallhomePeriodicSystemInventoryDn_Type()
)
cfprApCallhomePeriodicSystemInventoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryDn.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:dn managed object property")
_CfprApCallhomePeriodicSystemInventoryRn_Type = SnmpAdminString
_CfprApCallhomePeriodicSystemInventoryRn_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryRn = _CfprApCallhomePeriodicSystemInventoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 3),
    _CfprApCallhomePeriodicSystemInventoryRn_Type()
)
cfprApCallhomePeriodicSystemInventoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryRn.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:rn managed object property")
_CfprApCallhomePeriodicSystemInventoryAdminState_Type = CfprApCallhomeAdminState
_CfprApCallhomePeriodicSystemInventoryAdminState_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryAdminState = _CfprApCallhomePeriodicSystemInventoryAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 4),
    _CfprApCallhomePeriodicSystemInventoryAdminState_Type()
)
cfprApCallhomePeriodicSystemInventoryAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryAdminState.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:adminState managed object property")
_CfprApCallhomePeriodicSystemInventoryIntervalDays_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryIntervalDays_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryIntervalDays = _CfprApCallhomePeriodicSystemInventoryIntervalDays_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 5),
    _CfprApCallhomePeriodicSystemInventoryIntervalDays_Type()
)
cfprApCallhomePeriodicSystemInventoryIntervalDays.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryIntervalDays.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryIntervalDays.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:intervalDays managed object property")
_CfprApCallhomePeriodicSystemInventoryLastDeadline_Type = DateAndTime
_CfprApCallhomePeriodicSystemInventoryLastDeadline_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryLastDeadline = _CfprApCallhomePeriodicSystemInventoryLastDeadline_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 6),
    _CfprApCallhomePeriodicSystemInventoryLastDeadline_Type()
)
cfprApCallhomePeriodicSystemInventoryLastDeadline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryLastDeadline.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryLastDeadline.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:lastDeadline managed object property")
_CfprApCallhomePeriodicSystemInventoryMaximumRetryCount_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryMaximumRetryCount_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryMaximumRetryCount = _CfprApCallhomePeriodicSystemInventoryMaximumRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 7),
    _CfprApCallhomePeriodicSystemInventoryMaximumRetryCount_Type()
)
cfprApCallhomePeriodicSystemInventoryMaximumRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryMaximumRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryMaximumRetryCount.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:maximumRetryCoun t managed object property")
_CfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds = _CfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 8),
    _CfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Type()
)
cfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:minimumSendNowIn tervalSeconds managed object property")
_CfprApCallhomePeriodicSystemInventoryNextDeadline_Type = DateAndTime
_CfprApCallhomePeriodicSystemInventoryNextDeadline_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryNextDeadline = _CfprApCallhomePeriodicSystemInventoryNextDeadline_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 9),
    _CfprApCallhomePeriodicSystemInventoryNextDeadline_Type()
)
cfprApCallhomePeriodicSystemInventoryNextDeadline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryNextDeadline.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryNextDeadline.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:nextDeadline managed object property")
_CfprApCallhomePeriodicSystemInventoryPollIntervalSeconds_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryPollIntervalSeconds_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryPollIntervalSeconds = _CfprApCallhomePeriodicSystemInventoryPollIntervalSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 10),
    _CfprApCallhomePeriodicSystemInventoryPollIntervalSeconds_Type()
)
cfprApCallhomePeriodicSystemInventoryPollIntervalSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryPollIntervalSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryPollIntervalSeconds.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:pollIntervalSeco nds managed object property")
_CfprApCallhomePeriodicSystemInventoryRetryCount_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryRetryCount_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryRetryCount = _CfprApCallhomePeriodicSystemInventoryRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 11),
    _CfprApCallhomePeriodicSystemInventoryRetryCount_Type()
)
cfprApCallhomePeriodicSystemInventoryRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryRetryCount.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:retryCount managed object property")
_CfprApCallhomePeriodicSystemInventoryRetryDelayMinutes_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryRetryDelayMinutes_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryRetryDelayMinutes = _CfprApCallhomePeriodicSystemInventoryRetryDelayMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 12),
    _CfprApCallhomePeriodicSystemInventoryRetryDelayMinutes_Type()
)
cfprApCallhomePeriodicSystemInventoryRetryDelayMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryRetryDelayMinutes.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryRetryDelayMinutes.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:retryDelayMinute s managed object property")
_CfprApCallhomePeriodicSystemInventorySendNow_Type = TruthValue
_CfprApCallhomePeriodicSystemInventorySendNow_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventorySendNow = _CfprApCallhomePeriodicSystemInventorySendNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 13),
    _CfprApCallhomePeriodicSystemInventorySendNow_Type()
)
cfprApCallhomePeriodicSystemInventorySendNow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventorySendNow.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventorySendNow.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:sendNow managed object property")
_CfprApCallhomePeriodicSystemInventoryTimeOfDayHour_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryTimeOfDayHour_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryTimeOfDayHour = _CfprApCallhomePeriodicSystemInventoryTimeOfDayHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 14),
    _CfprApCallhomePeriodicSystemInventoryTimeOfDayHour_Type()
)
cfprApCallhomePeriodicSystemInventoryTimeOfDayHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfDayHour.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfDayHour.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfDayHour managed object property")
_CfprApCallhomePeriodicSystemInventoryTimeOfDayMinute_Type = Gauge32
_CfprApCallhomePeriodicSystemInventoryTimeOfDayMinute_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryTimeOfDayMinute = _CfprApCallhomePeriodicSystemInventoryTimeOfDayMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 15),
    _CfprApCallhomePeriodicSystemInventoryTimeOfDayMinute_Type()
)
cfprApCallhomePeriodicSystemInventoryTimeOfDayMinute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfDayMinute.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfDayMinute.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfDayMinute managed object property")
_CfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt_Type = DateAndTime
_CfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt = _CfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 16),
    _CfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt_Type()
)
cfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfLastAttemp t managed object property")
_CfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess_Type = DateAndTime
_CfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess_Object = MibTableColumn
cfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess = _CfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 8, 1, 17),
    _CfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess_Type()
)
cfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfLastSucces s managed object property")
_CfprApCallhomePolicyTable_Object = MibTable
cfprApCallhomePolicyTable = _CfprApCallhomePolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9)
)
if mibBuilder.loadTexts:
    cfprApCallhomePolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyTable.setDescription("Cisco Firepower callhome:Policy managed object table")
_CfprApCallhomePolicyEntry_Object = MibTableRow
cfprApCallhomePolicyEntry = _CfprApCallhomePolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1)
)
cfprApCallhomePolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomePolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomePolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyEntry.setDescription("Entry for the cfprApCallhomePolicyTable table.")
_CfprApCallhomePolicyInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomePolicyInstanceId_Object = MibTableColumn
cfprApCallhomePolicyInstanceId = _CfprApCallhomePolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1, 1),
    _CfprApCallhomePolicyInstanceId_Type()
)
cfprApCallhomePolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomePolicyDn_Type = CfprApManagedObjectDn
_CfprApCallhomePolicyDn_Object = MibTableColumn
cfprApCallhomePolicyDn = _CfprApCallhomePolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1, 2),
    _CfprApCallhomePolicyDn_Type()
)
cfprApCallhomePolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyDn.setDescription("Cisco Firepower callhome:Policy:dn managed object property")
_CfprApCallhomePolicyRn_Type = SnmpAdminString
_CfprApCallhomePolicyRn_Object = MibTableColumn
cfprApCallhomePolicyRn = _CfprApCallhomePolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1, 3),
    _CfprApCallhomePolicyRn_Type()
)
cfprApCallhomePolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyRn.setDescription("Cisco Firepower callhome:Policy:rn managed object property")
_CfprApCallhomePolicyAdminState_Type = CfprApCallhomePolicyAdminState
_CfprApCallhomePolicyAdminState_Object = MibTableColumn
cfprApCallhomePolicyAdminState = _CfprApCallhomePolicyAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1, 4),
    _CfprApCallhomePolicyAdminState_Type()
)
cfprApCallhomePolicyAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyAdminState.setDescription("Cisco Firepower callhome:Policy:adminState managed object property")
_CfprApCallhomePolicyCause_Type = CfprApConditionCallHomeCause
_CfprApCallhomePolicyCause_Object = MibTableColumn
cfprApCallhomePolicyCause = _CfprApCallhomePolicyCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1, 5),
    _CfprApCallhomePolicyCause_Type()
)
cfprApCallhomePolicyCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyCause.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyCause.setDescription("Cisco Firepower callhome:Policy:cause managed object property")
_CfprApCallhomePolicyDescr_Type = SnmpAdminString
_CfprApCallhomePolicyDescr_Object = MibTableColumn
cfprApCallhomePolicyDescr = _CfprApCallhomePolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1, 6),
    _CfprApCallhomePolicyDescr_Type()
)
cfprApCallhomePolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyDescr.setDescription("Cisco Firepower callhome:Policy:descr managed object property")
_CfprApCallhomePolicyName_Type = SnmpAdminString
_CfprApCallhomePolicyName_Object = MibTableColumn
cfprApCallhomePolicyName = _CfprApCallhomePolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 9, 1, 7),
    _CfprApCallhomePolicyName_Type()
)
cfprApCallhomePolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomePolicyName.setDescription("Cisco Firepower callhome:Policy:name managed object property")
_CfprApCallhomeProfileTable_Object = MibTable
cfprApCallhomeProfileTable = _CfprApCallhomeProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10)
)
if mibBuilder.loadTexts:
    cfprApCallhomeProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileTable.setDescription("Cisco Firepower callhome:Profile managed object table")
_CfprApCallhomeProfileEntry_Object = MibTableRow
cfprApCallhomeProfileEntry = _CfprApCallhomeProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1)
)
cfprApCallhomeProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileEntry.setDescription("Entry for the cfprApCallhomeProfileTable table.")
_CfprApCallhomeProfileInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeProfileInstanceId_Object = MibTableColumn
cfprApCallhomeProfileInstanceId = _CfprApCallhomeProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 1),
    _CfprApCallhomeProfileInstanceId_Type()
)
cfprApCallhomeProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeProfileDn_Type = CfprApManagedObjectDn
_CfprApCallhomeProfileDn_Object = MibTableColumn
cfprApCallhomeProfileDn = _CfprApCallhomeProfileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 2),
    _CfprApCallhomeProfileDn_Type()
)
cfprApCallhomeProfileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileDn.setDescription("Cisco Firepower callhome:Profile:dn managed object property")
_CfprApCallhomeProfileRn_Type = SnmpAdminString
_CfprApCallhomeProfileRn_Object = MibTableColumn
cfprApCallhomeProfileRn = _CfprApCallhomeProfileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 3),
    _CfprApCallhomeProfileRn_Type()
)
cfprApCallhomeProfileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileRn.setDescription("Cisco Firepower callhome:Profile:rn managed object property")
_CfprApCallhomeProfileAlertGroups_Type = CfprApCallhomeAlertGroups
_CfprApCallhomeProfileAlertGroups_Object = MibTableColumn
cfprApCallhomeProfileAlertGroups = _CfprApCallhomeProfileAlertGroups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 4),
    _CfprApCallhomeProfileAlertGroups_Type()
)
cfprApCallhomeProfileAlertGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileAlertGroups.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileAlertGroups.setDescription("Cisco Firepower callhome:Profile:alertGroups managed object property")
_CfprApCallhomeProfileDescr_Type = SnmpAdminString
_CfprApCallhomeProfileDescr_Object = MibTableColumn
cfprApCallhomeProfileDescr = _CfprApCallhomeProfileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 5),
    _CfprApCallhomeProfileDescr_Type()
)
cfprApCallhomeProfileDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileDescr.setDescription("Cisco Firepower callhome:Profile:descr managed object property")
_CfprApCallhomeProfileFormat_Type = CfprApCallhomeFormat
_CfprApCallhomeProfileFormat_Object = MibTableColumn
cfprApCallhomeProfileFormat = _CfprApCallhomeProfileFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 6),
    _CfprApCallhomeProfileFormat_Type()
)
cfprApCallhomeProfileFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileFormat.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileFormat.setDescription("Cisco Firepower callhome:Profile:format managed object property")
_CfprApCallhomeProfileLevel_Type = CfprApCallhomeLevel
_CfprApCallhomeProfileLevel_Object = MibTableColumn
cfprApCallhomeProfileLevel = _CfprApCallhomeProfileLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 7),
    _CfprApCallhomeProfileLevel_Type()
)
cfprApCallhomeProfileLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileLevel.setDescription("Cisco Firepower callhome:Profile:level managed object property")
_CfprApCallhomeProfileMaxSize_Type = Gauge32
_CfprApCallhomeProfileMaxSize_Object = MibTableColumn
cfprApCallhomeProfileMaxSize = _CfprApCallhomeProfileMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 8),
    _CfprApCallhomeProfileMaxSize_Type()
)
cfprApCallhomeProfileMaxSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileMaxSize.setDescription("Cisco Firepower callhome:Profile:maxSize managed object property")
_CfprApCallhomeProfileName_Type = SnmpAdminString
_CfprApCallhomeProfileName_Object = MibTableColumn
cfprApCallhomeProfileName = _CfprApCallhomeProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 9),
    _CfprApCallhomeProfileName_Type()
)
cfprApCallhomeProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileName.setDescription("Cisco Firepower callhome:Profile:name managed object property")
_CfprApCallhomeProfileReporting_Type = CfprApCallhomeReportingType
_CfprApCallhomeProfileReporting_Object = MibTableColumn
cfprApCallhomeProfileReporting = _CfprApCallhomeProfileReporting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 10, 1, 10),
    _CfprApCallhomeProfileReporting_Type()
)
cfprApCallhomeProfileReporting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileReporting.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeProfileReporting.setDescription("Cisco Firepower callhome:Profile:reporting managed object property")
_CfprApCallhomeSmtpTable_Object = MibTable
cfprApCallhomeSmtpTable = _CfprApCallhomeSmtpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 11)
)
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpTable.setDescription("Cisco Firepower callhome:Smtp managed object table")
_CfprApCallhomeSmtpEntry_Object = MibTableRow
cfprApCallhomeSmtpEntry = _CfprApCallhomeSmtpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 11, 1)
)
cfprApCallhomeSmtpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeSmtpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpEntry.setDescription("Entry for the cfprApCallhomeSmtpTable table.")
_CfprApCallhomeSmtpInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeSmtpInstanceId_Object = MibTableColumn
cfprApCallhomeSmtpInstanceId = _CfprApCallhomeSmtpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 11, 1, 1),
    _CfprApCallhomeSmtpInstanceId_Type()
)
cfprApCallhomeSmtpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeSmtpDn_Type = CfprApManagedObjectDn
_CfprApCallhomeSmtpDn_Object = MibTableColumn
cfprApCallhomeSmtpDn = _CfprApCallhomeSmtpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 11, 1, 2),
    _CfprApCallhomeSmtpDn_Type()
)
cfprApCallhomeSmtpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpDn.setDescription("Cisco Firepower callhome:Smtp:dn managed object property")
_CfprApCallhomeSmtpRn_Type = SnmpAdminString
_CfprApCallhomeSmtpRn_Object = MibTableColumn
cfprApCallhomeSmtpRn = _CfprApCallhomeSmtpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 11, 1, 3),
    _CfprApCallhomeSmtpRn_Type()
)
cfprApCallhomeSmtpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpRn.setDescription("Cisco Firepower callhome:Smtp:rn managed object property")
_CfprApCallhomeSmtpHost_Type = SnmpAdminString
_CfprApCallhomeSmtpHost_Object = MibTableColumn
cfprApCallhomeSmtpHost = _CfprApCallhomeSmtpHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 11, 1, 4),
    _CfprApCallhomeSmtpHost_Type()
)
cfprApCallhomeSmtpHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpHost.setDescription("Cisco Firepower callhome:Smtp:host managed object property")
_CfprApCallhomeSmtpPort_Type = Gauge32
_CfprApCallhomeSmtpPort_Object = MibTableColumn
cfprApCallhomeSmtpPort = _CfprApCallhomeSmtpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 11, 1, 5),
    _CfprApCallhomeSmtpPort_Type()
)
cfprApCallhomeSmtpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSmtpPort.setDescription("Cisco Firepower callhome:Smtp:port managed object property")
_CfprApCallhomeSourceTable_Object = MibTable
cfprApCallhomeSourceTable = _CfprApCallhomeSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12)
)
if mibBuilder.loadTexts:
    cfprApCallhomeSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceTable.setDescription("Cisco Firepower callhome:Source managed object table")
_CfprApCallhomeSourceEntry_Object = MibTableRow
cfprApCallhomeSourceEntry = _CfprApCallhomeSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1)
)
cfprApCallhomeSourceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeSourceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceEntry.setDescription("Entry for the cfprApCallhomeSourceTable table.")
_CfprApCallhomeSourceInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeSourceInstanceId_Object = MibTableColumn
cfprApCallhomeSourceInstanceId = _CfprApCallhomeSourceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 1),
    _CfprApCallhomeSourceInstanceId_Type()
)
cfprApCallhomeSourceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeSourceDn_Type = CfprApManagedObjectDn
_CfprApCallhomeSourceDn_Object = MibTableColumn
cfprApCallhomeSourceDn = _CfprApCallhomeSourceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 2),
    _CfprApCallhomeSourceDn_Type()
)
cfprApCallhomeSourceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceDn.setDescription("Cisco Firepower callhome:Source:dn managed object property")
_CfprApCallhomeSourceRn_Type = SnmpAdminString
_CfprApCallhomeSourceRn_Object = MibTableColumn
cfprApCallhomeSourceRn = _CfprApCallhomeSourceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 3),
    _CfprApCallhomeSourceRn_Type()
)
cfprApCallhomeSourceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceRn.setDescription("Cisco Firepower callhome:Source:rn managed object property")
_CfprApCallhomeSourceAddr_Type = SnmpAdminString
_CfprApCallhomeSourceAddr_Object = MibTableColumn
cfprApCallhomeSourceAddr = _CfprApCallhomeSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 4),
    _CfprApCallhomeSourceAddr_Type()
)
cfprApCallhomeSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceAddr.setDescription("Cisco Firepower callhome:Source:addr managed object property")
_CfprApCallhomeSourceContact_Type = SnmpAdminString
_CfprApCallhomeSourceContact_Object = MibTableColumn
cfprApCallhomeSourceContact = _CfprApCallhomeSourceContact_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 5),
    _CfprApCallhomeSourceContact_Type()
)
cfprApCallhomeSourceContact.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceContact.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceContact.setDescription("Cisco Firepower callhome:Source:contact managed object property")
_CfprApCallhomeSourceContract_Type = SnmpAdminString
_CfprApCallhomeSourceContract_Object = MibTableColumn
cfprApCallhomeSourceContract = _CfprApCallhomeSourceContract_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 6),
    _CfprApCallhomeSourceContract_Type()
)
cfprApCallhomeSourceContract.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceContract.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceContract.setDescription("Cisco Firepower callhome:Source:contract managed object property")
_CfprApCallhomeSourceCustomer_Type = SnmpAdminString
_CfprApCallhomeSourceCustomer_Object = MibTableColumn
cfprApCallhomeSourceCustomer = _CfprApCallhomeSourceCustomer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 7),
    _CfprApCallhomeSourceCustomer_Type()
)
cfprApCallhomeSourceCustomer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceCustomer.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceCustomer.setDescription("Cisco Firepower callhome:Source:customer managed object property")
_CfprApCallhomeSourceEmail_Type = SnmpAdminString
_CfprApCallhomeSourceEmail_Object = MibTableColumn
cfprApCallhomeSourceEmail = _CfprApCallhomeSourceEmail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 8),
    _CfprApCallhomeSourceEmail_Type()
)
cfprApCallhomeSourceEmail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceEmail.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceEmail.setDescription("Cisco Firepower callhome:Source:email managed object property")
_CfprApCallhomeSourceFrom_Type = SnmpAdminString
_CfprApCallhomeSourceFrom_Object = MibTableColumn
cfprApCallhomeSourceFrom = _CfprApCallhomeSourceFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 9),
    _CfprApCallhomeSourceFrom_Type()
)
cfprApCallhomeSourceFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceFrom.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceFrom.setDescription("Cisco Firepower callhome:Source:from managed object property")
_CfprApCallhomeSourcePhone_Type = SnmpAdminString
_CfprApCallhomeSourcePhone_Object = MibTableColumn
cfprApCallhomeSourcePhone = _CfprApCallhomeSourcePhone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 10),
    _CfprApCallhomeSourcePhone_Type()
)
cfprApCallhomeSourcePhone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourcePhone.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourcePhone.setDescription("Cisco Firepower callhome:Source:phone managed object property")
_CfprApCallhomeSourceReplyTo_Type = SnmpAdminString
_CfprApCallhomeSourceReplyTo_Object = MibTableColumn
cfprApCallhomeSourceReplyTo = _CfprApCallhomeSourceReplyTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 11),
    _CfprApCallhomeSourceReplyTo_Type()
)
cfprApCallhomeSourceReplyTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceReplyTo.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceReplyTo.setDescription("Cisco Firepower callhome:Source:replyTo managed object property")
_CfprApCallhomeSourceSite_Type = SnmpAdminString
_CfprApCallhomeSourceSite_Object = MibTableColumn
cfprApCallhomeSourceSite = _CfprApCallhomeSourceSite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 12),
    _CfprApCallhomeSourceSite_Type()
)
cfprApCallhomeSourceSite.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceSite.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceSite.setDescription("Cisco Firepower callhome:Source:site managed object property")
_CfprApCallhomeSourceUrgency_Type = CfprApCallhomeUrgency
_CfprApCallhomeSourceUrgency_Object = MibTableColumn
cfprApCallhomeSourceUrgency = _CfprApCallhomeSourceUrgency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 12, 1, 13),
    _CfprApCallhomeSourceUrgency_Type()
)
cfprApCallhomeSourceUrgency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceUrgency.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeSourceUrgency.setDescription("Cisco Firepower callhome:Source:urgency managed object property")
_CfprApCallhomeTestAlertTable_Object = MibTable
cfprApCallhomeTestAlertTable = _CfprApCallhomeTestAlertTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13)
)
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertTable.setDescription("Cisco Firepower callhome:TestAlert managed object table")
_CfprApCallhomeTestAlertEntry_Object = MibTableRow
cfprApCallhomeTestAlertEntry = _CfprApCallhomeTestAlertEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1)
)
cfprApCallhomeTestAlertEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-CALLHOME-MIB", "cfprApCallhomeTestAlertInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertEntry.setDescription("Entry for the cfprApCallhomeTestAlertTable table.")
_CfprApCallhomeTestAlertInstanceId_Type = CfprApManagedObjectId
_CfprApCallhomeTestAlertInstanceId_Object = MibTableColumn
cfprApCallhomeTestAlertInstanceId = _CfprApCallhomeTestAlertInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 1),
    _CfprApCallhomeTestAlertInstanceId_Type()
)
cfprApCallhomeTestAlertInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCallhomeTestAlertDn_Type = CfprApManagedObjectDn
_CfprApCallhomeTestAlertDn_Object = MibTableColumn
cfprApCallhomeTestAlertDn = _CfprApCallhomeTestAlertDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 2),
    _CfprApCallhomeTestAlertDn_Type()
)
cfprApCallhomeTestAlertDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertDn.setDescription("Cisco Firepower callhome:TestAlert:dn managed object property")
_CfprApCallhomeTestAlertRn_Type = SnmpAdminString
_CfprApCallhomeTestAlertRn_Object = MibTableColumn
cfprApCallhomeTestAlertRn = _CfprApCallhomeTestAlertRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 3),
    _CfprApCallhomeTestAlertRn_Type()
)
cfprApCallhomeTestAlertRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertRn.setDescription("Cisco Firepower callhome:TestAlert:rn managed object property")
_CfprApCallhomeTestAlertDescription_Type = SnmpAdminString
_CfprApCallhomeTestAlertDescription_Object = MibTableColumn
cfprApCallhomeTestAlertDescription = _CfprApCallhomeTestAlertDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 4),
    _CfprApCallhomeTestAlertDescription_Type()
)
cfprApCallhomeTestAlertDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertDescription.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertDescription.setDescription("Cisco Firepower callhome:TestAlert:description managed object property")
_CfprApCallhomeTestAlertGroup_Type = CfprApCallhomeAlertGroup
_CfprApCallhomeTestAlertGroup_Object = MibTableColumn
cfprApCallhomeTestAlertGroup = _CfprApCallhomeTestAlertGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 5),
    _CfprApCallhomeTestAlertGroup_Type()
)
cfprApCallhomeTestAlertGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertGroup.setDescription("Cisco Firepower callhome:TestAlert:group managed object property")
_CfprApCallhomeTestAlertLevel_Type = CfprApCallhomeAlertLevel
_CfprApCallhomeTestAlertLevel_Object = MibTableColumn
cfprApCallhomeTestAlertLevel = _CfprApCallhomeTestAlertLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 6),
    _CfprApCallhomeTestAlertLevel_Type()
)
cfprApCallhomeTestAlertLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertLevel.setDescription("Cisco Firepower callhome:TestAlert:level managed object property")
_CfprApCallhomeTestAlertMessageSubtype_Type = CfprApCallhomeAlertMessageSubtype
_CfprApCallhomeTestAlertMessageSubtype_Object = MibTableColumn
cfprApCallhomeTestAlertMessageSubtype = _CfprApCallhomeTestAlertMessageSubtype_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 7),
    _CfprApCallhomeTestAlertMessageSubtype_Type()
)
cfprApCallhomeTestAlertMessageSubtype.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertMessageSubtype.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertMessageSubtype.setDescription("Cisco Firepower callhome:TestAlert:messageSubtype managed object property")
_CfprApCallhomeTestAlertMessageType_Type = CfprApCallhomeAlertMessageType
_CfprApCallhomeTestAlertMessageType_Object = MibTableColumn
cfprApCallhomeTestAlertMessageType = _CfprApCallhomeTestAlertMessageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 8),
    _CfprApCallhomeTestAlertMessageType_Type()
)
cfprApCallhomeTestAlertMessageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertMessageType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertMessageType.setDescription("Cisco Firepower callhome:TestAlert:messageType managed object property")
_CfprApCallhomeTestAlertSendNow_Type = TruthValue
_CfprApCallhomeTestAlertSendNow_Object = MibTableColumn
cfprApCallhomeTestAlertSendNow = _CfprApCallhomeTestAlertSendNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 7, 13, 1, 9),
    _CfprApCallhomeTestAlertSendNow_Type()
)
cfprApCallhomeTestAlertSendNow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertSendNow.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCallhomeTestAlertSendNow.setDescription("Cisco Firepower callhome:TestAlert:sendNow managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-CALLHOME-MIB",
    **{"cfprApCallhomeObjects": cfprApCallhomeObjects,
       "cfprApCallhomeAnonymousReportingTable": cfprApCallhomeAnonymousReportingTable,
       "cfprApCallhomeAnonymousReportingEntry": cfprApCallhomeAnonymousReportingEntry,
       "cfprApCallhomeAnonymousReportingInstanceId": cfprApCallhomeAnonymousReportingInstanceId,
       "cfprApCallhomeAnonymousReportingDn": cfprApCallhomeAnonymousReportingDn,
       "cfprApCallhomeAnonymousReportingRn": cfprApCallhomeAnonymousReportingRn,
       "cfprApCallhomeAnonymousReportingAdminState": cfprApCallhomeAnonymousReportingAdminState,
       "cfprApCallhomeAnonymousReportingCount": cfprApCallhomeAnonymousReportingCount,
       "cfprApCallhomeAnonymousReportingSleepInterval": cfprApCallhomeAnonymousReportingSleepInterval,
       "cfprApCallhomeAnonymousReportingUserAcknowledged": cfprApCallhomeAnonymousReportingUserAcknowledged,
       "cfprApCallhomeDestTable": cfprApCallhomeDestTable,
       "cfprApCallhomeDestEntry": cfprApCallhomeDestEntry,
       "cfprApCallhomeDestInstanceId": cfprApCallhomeDestInstanceId,
       "cfprApCallhomeDestDn": cfprApCallhomeDestDn,
       "cfprApCallhomeDestRn": cfprApCallhomeDestRn,
       "cfprApCallhomeDestAddress": cfprApCallhomeDestAddress,
       "cfprApCallhomeDestName": cfprApCallhomeDestName,
       "cfprApCallhomeDestProtocol": cfprApCallhomeDestProtocol,
       "cfprApCallhomeEpTable": cfprApCallhomeEpTable,
       "cfprApCallhomeEpEntry": cfprApCallhomeEpEntry,
       "cfprApCallhomeEpInstanceId": cfprApCallhomeEpInstanceId,
       "cfprApCallhomeEpDn": cfprApCallhomeEpDn,
       "cfprApCallhomeEpRn": cfprApCallhomeEpRn,
       "cfprApCallhomeEpAdminState": cfprApCallhomeEpAdminState,
       "cfprApCallhomeEpAlertThrottlingAdminState": cfprApCallhomeEpAlertThrottlingAdminState,
       "cfprApCallhomeEpConfigState": cfprApCallhomeEpConfigState,
       "cfprApCallhomeEpDescr": cfprApCallhomeEpDescr,
       "cfprApCallhomeEpFsmDescr": cfprApCallhomeEpFsmDescr,
       "cfprApCallhomeEpFsmPrev": cfprApCallhomeEpFsmPrev,
       "cfprApCallhomeEpFsmProgr": cfprApCallhomeEpFsmProgr,
       "cfprApCallhomeEpFsmRmtInvErrCode": cfprApCallhomeEpFsmRmtInvErrCode,
       "cfprApCallhomeEpFsmRmtInvErrDescr": cfprApCallhomeEpFsmRmtInvErrDescr,
       "cfprApCallhomeEpFsmRmtInvRslt": cfprApCallhomeEpFsmRmtInvRslt,
       "cfprApCallhomeEpFsmStageDescr": cfprApCallhomeEpFsmStageDescr,
       "cfprApCallhomeEpFsmStamp": cfprApCallhomeEpFsmStamp,
       "cfprApCallhomeEpFsmStatus": cfprApCallhomeEpFsmStatus,
       "cfprApCallhomeEpFsmTry": cfprApCallhomeEpFsmTry,
       "cfprApCallhomeEpIntId": cfprApCallhomeEpIntId,
       "cfprApCallhomeEpName": cfprApCallhomeEpName,
       "cfprApCallhomeEpPolicyLevel": cfprApCallhomeEpPolicyLevel,
       "cfprApCallhomeEpPolicyOwner": cfprApCallhomeEpPolicyOwner,
       "cfprApCallhomeEpFsmTable": cfprApCallhomeEpFsmTable,
       "cfprApCallhomeEpFsmEntry": cfprApCallhomeEpFsmEntry,
       "cfprApCallhomeEpFsmInstanceId": cfprApCallhomeEpFsmInstanceId,
       "cfprApCallhomeEpFsmDn": cfprApCallhomeEpFsmDn,
       "cfprApCallhomeEpFsmRn": cfprApCallhomeEpFsmRn,
       "cfprApCallhomeEpFsmCompletionTime": cfprApCallhomeEpFsmCompletionTime,
       "cfprApCallhomeEpFsmCurrentFsm": cfprApCallhomeEpFsmCurrentFsm,
       "cfprApCallhomeEpFsmDescrData": cfprApCallhomeEpFsmDescrData,
       "cfprApCallhomeEpFsmFsmStatus": cfprApCallhomeEpFsmFsmStatus,
       "cfprApCallhomeEpFsmProgress": cfprApCallhomeEpFsmProgress,
       "cfprApCallhomeEpFsmRmtErrCode": cfprApCallhomeEpFsmRmtErrCode,
       "cfprApCallhomeEpFsmRmtErrDescr": cfprApCallhomeEpFsmRmtErrDescr,
       "cfprApCallhomeEpFsmRmtRslt": cfprApCallhomeEpFsmRmtRslt,
       "cfprApCallhomeEpFsmStageTable": cfprApCallhomeEpFsmStageTable,
       "cfprApCallhomeEpFsmStageEntry": cfprApCallhomeEpFsmStageEntry,
       "cfprApCallhomeEpFsmStageInstanceId": cfprApCallhomeEpFsmStageInstanceId,
       "cfprApCallhomeEpFsmStageDn": cfprApCallhomeEpFsmStageDn,
       "cfprApCallhomeEpFsmStageRn": cfprApCallhomeEpFsmStageRn,
       "cfprApCallhomeEpFsmStageDescrData": cfprApCallhomeEpFsmStageDescrData,
       "cfprApCallhomeEpFsmStageLastUpdateTime": cfprApCallhomeEpFsmStageLastUpdateTime,
       "cfprApCallhomeEpFsmStageName": cfprApCallhomeEpFsmStageName,
       "cfprApCallhomeEpFsmStageOrder": cfprApCallhomeEpFsmStageOrder,
       "cfprApCallhomeEpFsmStageRetry": cfprApCallhomeEpFsmStageRetry,
       "cfprApCallhomeEpFsmStageStageStatus": cfprApCallhomeEpFsmStageStageStatus,
       "cfprApCallhomeEpFsmTaskTable": cfprApCallhomeEpFsmTaskTable,
       "cfprApCallhomeEpFsmTaskEntry": cfprApCallhomeEpFsmTaskEntry,
       "cfprApCallhomeEpFsmTaskInstanceId": cfprApCallhomeEpFsmTaskInstanceId,
       "cfprApCallhomeEpFsmTaskDn": cfprApCallhomeEpFsmTaskDn,
       "cfprApCallhomeEpFsmTaskRn": cfprApCallhomeEpFsmTaskRn,
       "cfprApCallhomeEpFsmTaskCompletion": cfprApCallhomeEpFsmTaskCompletion,
       "cfprApCallhomeEpFsmTaskFlags": cfprApCallhomeEpFsmTaskFlags,
       "cfprApCallhomeEpFsmTaskItem": cfprApCallhomeEpFsmTaskItem,
       "cfprApCallhomeEpFsmTaskSeqId": cfprApCallhomeEpFsmTaskSeqId,
       "cfprApCallhomeHttpProxyTable": cfprApCallhomeHttpProxyTable,
       "cfprApCallhomeHttpProxyEntry": cfprApCallhomeHttpProxyEntry,
       "cfprApCallhomeHttpProxyInstanceId": cfprApCallhomeHttpProxyInstanceId,
       "cfprApCallhomeHttpProxyDn": cfprApCallhomeHttpProxyDn,
       "cfprApCallhomeHttpProxyRn": cfprApCallhomeHttpProxyRn,
       "cfprApCallhomeHttpProxyProxyServerEnable": cfprApCallhomeHttpProxyProxyServerEnable,
       "cfprApCallhomeHttpProxyProxyServerPort": cfprApCallhomeHttpProxyProxyServerPort,
       "cfprApCallhomeHttpProxyProxyServerUrl": cfprApCallhomeHttpProxyProxyServerUrl,
       "cfprApCallhomePeriodicSystemInventoryTable": cfprApCallhomePeriodicSystemInventoryTable,
       "cfprApCallhomePeriodicSystemInventoryEntry": cfprApCallhomePeriodicSystemInventoryEntry,
       "cfprApCallhomePeriodicSystemInventoryInstanceId": cfprApCallhomePeriodicSystemInventoryInstanceId,
       "cfprApCallhomePeriodicSystemInventoryDn": cfprApCallhomePeriodicSystemInventoryDn,
       "cfprApCallhomePeriodicSystemInventoryRn": cfprApCallhomePeriodicSystemInventoryRn,
       "cfprApCallhomePeriodicSystemInventoryAdminState": cfprApCallhomePeriodicSystemInventoryAdminState,
       "cfprApCallhomePeriodicSystemInventoryIntervalDays": cfprApCallhomePeriodicSystemInventoryIntervalDays,
       "cfprApCallhomePeriodicSystemInventoryLastDeadline": cfprApCallhomePeriodicSystemInventoryLastDeadline,
       "cfprApCallhomePeriodicSystemInventoryMaximumRetryCount": cfprApCallhomePeriodicSystemInventoryMaximumRetryCount,
       "cfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds": cfprApCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds,
       "cfprApCallhomePeriodicSystemInventoryNextDeadline": cfprApCallhomePeriodicSystemInventoryNextDeadline,
       "cfprApCallhomePeriodicSystemInventoryPollIntervalSeconds": cfprApCallhomePeriodicSystemInventoryPollIntervalSeconds,
       "cfprApCallhomePeriodicSystemInventoryRetryCount": cfprApCallhomePeriodicSystemInventoryRetryCount,
       "cfprApCallhomePeriodicSystemInventoryRetryDelayMinutes": cfprApCallhomePeriodicSystemInventoryRetryDelayMinutes,
       "cfprApCallhomePeriodicSystemInventorySendNow": cfprApCallhomePeriodicSystemInventorySendNow,
       "cfprApCallhomePeriodicSystemInventoryTimeOfDayHour": cfprApCallhomePeriodicSystemInventoryTimeOfDayHour,
       "cfprApCallhomePeriodicSystemInventoryTimeOfDayMinute": cfprApCallhomePeriodicSystemInventoryTimeOfDayMinute,
       "cfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt": cfprApCallhomePeriodicSystemInventoryTimeOfLastAttempt,
       "cfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess": cfprApCallhomePeriodicSystemInventoryTimeOfLastSuccess,
       "cfprApCallhomePolicyTable": cfprApCallhomePolicyTable,
       "cfprApCallhomePolicyEntry": cfprApCallhomePolicyEntry,
       "cfprApCallhomePolicyInstanceId": cfprApCallhomePolicyInstanceId,
       "cfprApCallhomePolicyDn": cfprApCallhomePolicyDn,
       "cfprApCallhomePolicyRn": cfprApCallhomePolicyRn,
       "cfprApCallhomePolicyAdminState": cfprApCallhomePolicyAdminState,
       "cfprApCallhomePolicyCause": cfprApCallhomePolicyCause,
       "cfprApCallhomePolicyDescr": cfprApCallhomePolicyDescr,
       "cfprApCallhomePolicyName": cfprApCallhomePolicyName,
       "cfprApCallhomeProfileTable": cfprApCallhomeProfileTable,
       "cfprApCallhomeProfileEntry": cfprApCallhomeProfileEntry,
       "cfprApCallhomeProfileInstanceId": cfprApCallhomeProfileInstanceId,
       "cfprApCallhomeProfileDn": cfprApCallhomeProfileDn,
       "cfprApCallhomeProfileRn": cfprApCallhomeProfileRn,
       "cfprApCallhomeProfileAlertGroups": cfprApCallhomeProfileAlertGroups,
       "cfprApCallhomeProfileDescr": cfprApCallhomeProfileDescr,
       "cfprApCallhomeProfileFormat": cfprApCallhomeProfileFormat,
       "cfprApCallhomeProfileLevel": cfprApCallhomeProfileLevel,
       "cfprApCallhomeProfileMaxSize": cfprApCallhomeProfileMaxSize,
       "cfprApCallhomeProfileName": cfprApCallhomeProfileName,
       "cfprApCallhomeProfileReporting": cfprApCallhomeProfileReporting,
       "cfprApCallhomeSmtpTable": cfprApCallhomeSmtpTable,
       "cfprApCallhomeSmtpEntry": cfprApCallhomeSmtpEntry,
       "cfprApCallhomeSmtpInstanceId": cfprApCallhomeSmtpInstanceId,
       "cfprApCallhomeSmtpDn": cfprApCallhomeSmtpDn,
       "cfprApCallhomeSmtpRn": cfprApCallhomeSmtpRn,
       "cfprApCallhomeSmtpHost": cfprApCallhomeSmtpHost,
       "cfprApCallhomeSmtpPort": cfprApCallhomeSmtpPort,
       "cfprApCallhomeSourceTable": cfprApCallhomeSourceTable,
       "cfprApCallhomeSourceEntry": cfprApCallhomeSourceEntry,
       "cfprApCallhomeSourceInstanceId": cfprApCallhomeSourceInstanceId,
       "cfprApCallhomeSourceDn": cfprApCallhomeSourceDn,
       "cfprApCallhomeSourceRn": cfprApCallhomeSourceRn,
       "cfprApCallhomeSourceAddr": cfprApCallhomeSourceAddr,
       "cfprApCallhomeSourceContact": cfprApCallhomeSourceContact,
       "cfprApCallhomeSourceContract": cfprApCallhomeSourceContract,
       "cfprApCallhomeSourceCustomer": cfprApCallhomeSourceCustomer,
       "cfprApCallhomeSourceEmail": cfprApCallhomeSourceEmail,
       "cfprApCallhomeSourceFrom": cfprApCallhomeSourceFrom,
       "cfprApCallhomeSourcePhone": cfprApCallhomeSourcePhone,
       "cfprApCallhomeSourceReplyTo": cfprApCallhomeSourceReplyTo,
       "cfprApCallhomeSourceSite": cfprApCallhomeSourceSite,
       "cfprApCallhomeSourceUrgency": cfprApCallhomeSourceUrgency,
       "cfprApCallhomeTestAlertTable": cfprApCallhomeTestAlertTable,
       "cfprApCallhomeTestAlertEntry": cfprApCallhomeTestAlertEntry,
       "cfprApCallhomeTestAlertInstanceId": cfprApCallhomeTestAlertInstanceId,
       "cfprApCallhomeTestAlertDn": cfprApCallhomeTestAlertDn,
       "cfprApCallhomeTestAlertRn": cfprApCallhomeTestAlertRn,
       "cfprApCallhomeTestAlertDescription": cfprApCallhomeTestAlertDescription,
       "cfprApCallhomeTestAlertGroup": cfprApCallhomeTestAlertGroup,
       "cfprApCallhomeTestAlertLevel": cfprApCallhomeTestAlertLevel,
       "cfprApCallhomeTestAlertMessageSubtype": cfprApCallhomeTestAlertMessageSubtype,
       "cfprApCallhomeTestAlertMessageType": cfprApCallhomeTestAlertMessageType,
       "cfprApCallhomeTestAlertSendNow": cfprApCallhomeTestAlertSendNow}
)
