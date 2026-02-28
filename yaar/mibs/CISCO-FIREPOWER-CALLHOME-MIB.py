# SNMP MIB module (CISCO-FIREPOWER-CALLHOME-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-CALLHOME-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:23:33 2026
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

(CfprCallhomeAdminState,
 CfprCallhomeAlertGroup,
 CfprCallhomeAlertGroups,
 CfprCallhomeAlertLevel,
 CfprCallhomeAlertMessageSubtype,
 CfprCallhomeAlertMessageType,
 CfprCallhomeAlertThrottlingAdminState,
 CfprCallhomeAnonymousReportingAdminState,
 CfprCallhomeCallhomeProtocol,
 CfprCallhomeEpConfigState,
 CfprCallhomeEpFsmCurrentFsm,
 CfprCallhomeEpFsmStageName,
 CfprCallhomeEpFsmTaskItem,
 CfprCallhomeFormat,
 CfprCallhomeHttpProxyEnable,
 CfprCallhomeLevel,
 CfprCallhomePolicyAdminState,
 CfprCallhomeReportingType,
 CfprCallhomeUrgency,
 CfprConditionCallHomeCause,
 CfprConditionRemoteInvRslt,
 CfprFsmCompletion,
 CfprFsmFlags,
 CfprFsmFsmStageStatus,
 CfprPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprCallhomeAdminState",
    "CfprCallhomeAlertGroup",
    "CfprCallhomeAlertGroups",
    "CfprCallhomeAlertLevel",
    "CfprCallhomeAlertMessageSubtype",
    "CfprCallhomeAlertMessageType",
    "CfprCallhomeAlertThrottlingAdminState",
    "CfprCallhomeAnonymousReportingAdminState",
    "CfprCallhomeCallhomeProtocol",
    "CfprCallhomeEpConfigState",
    "CfprCallhomeEpFsmCurrentFsm",
    "CfprCallhomeEpFsmStageName",
    "CfprCallhomeEpFsmTaskItem",
    "CfprCallhomeFormat",
    "CfprCallhomeHttpProxyEnable",
    "CfprCallhomeLevel",
    "CfprCallhomePolicyAdminState",
    "CfprCallhomeReportingType",
    "CfprCallhomeUrgency",
    "CfprConditionCallHomeCause",
    "CfprConditionRemoteInvRslt",
    "CfprFsmCompletion",
    "CfprFsmFlags",
    "CfprFsmFsmStageStatus",
    "CfprPolicyPolicyOwner")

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

cfprCallhomeObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7)
)
if mibBuilder.loadTexts:
    cfprCallhomeObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprCallhomeObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprCallhomeObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprCallhomeObjects.setDescription("MIB representation of the Cisco Firepower CALLHOME management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprCallhomeAnonymousReportingTable_Object = MibTable
cfprCallhomeAnonymousReportingTable = _CfprCallhomeAnonymousReportingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingTable.setDescription("Cisco Firepower callhome:AnonymousReporting managed object table")
_CfprCallhomeAnonymousReportingEntry_Object = MibTableRow
cfprCallhomeAnonymousReportingEntry = _CfprCallhomeAnonymousReportingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1)
)
cfprCallhomeAnonymousReportingEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeAnonymousReportingInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingEntry.setDescription("Entry for the cfprCallhomeAnonymousReportingTable table.")
_CfprCallhomeAnonymousReportingInstanceId_Type = CfprManagedObjectId
_CfprCallhomeAnonymousReportingInstanceId_Object = MibTableColumn
cfprCallhomeAnonymousReportingInstanceId = _CfprCallhomeAnonymousReportingInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1, 1),
    _CfprCallhomeAnonymousReportingInstanceId_Type()
)
cfprCallhomeAnonymousReportingInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeAnonymousReportingDn_Type = CfprManagedObjectDn
_CfprCallhomeAnonymousReportingDn_Object = MibTableColumn
cfprCallhomeAnonymousReportingDn = _CfprCallhomeAnonymousReportingDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1, 2),
    _CfprCallhomeAnonymousReportingDn_Type()
)
cfprCallhomeAnonymousReportingDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingDn.setDescription("Cisco Firepower callhome:AnonymousReporting:dn managed object property")
_CfprCallhomeAnonymousReportingRn_Type = SnmpAdminString
_CfprCallhomeAnonymousReportingRn_Object = MibTableColumn
cfprCallhomeAnonymousReportingRn = _CfprCallhomeAnonymousReportingRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1, 3),
    _CfprCallhomeAnonymousReportingRn_Type()
)
cfprCallhomeAnonymousReportingRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingRn.setDescription("Cisco Firepower callhome:AnonymousReporting:rn managed object property")
_CfprCallhomeAnonymousReportingAdminState_Type = CfprCallhomeAnonymousReportingAdminState
_CfprCallhomeAnonymousReportingAdminState_Object = MibTableColumn
cfprCallhomeAnonymousReportingAdminState = _CfprCallhomeAnonymousReportingAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1, 4),
    _CfprCallhomeAnonymousReportingAdminState_Type()
)
cfprCallhomeAnonymousReportingAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingAdminState.setDescription("Cisco Firepower callhome:AnonymousReporting:adminState managed object property")
_CfprCallhomeAnonymousReportingCount_Type = Gauge32
_CfprCallhomeAnonymousReportingCount_Object = MibTableColumn
cfprCallhomeAnonymousReportingCount = _CfprCallhomeAnonymousReportingCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1, 5),
    _CfprCallhomeAnonymousReportingCount_Type()
)
cfprCallhomeAnonymousReportingCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingCount.setDescription("Cisco Firepower callhome:AnonymousReporting:count managed object property")
_CfprCallhomeAnonymousReportingSleepInterval_Type = Gauge32
_CfprCallhomeAnonymousReportingSleepInterval_Object = MibTableColumn
cfprCallhomeAnonymousReportingSleepInterval = _CfprCallhomeAnonymousReportingSleepInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1, 6),
    _CfprCallhomeAnonymousReportingSleepInterval_Type()
)
cfprCallhomeAnonymousReportingSleepInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingSleepInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingSleepInterval.setDescription("Cisco Firepower callhome:AnonymousReporting:sleepInterval managed object property")
_CfprCallhomeAnonymousReportingUserAcknowledged_Type = TruthValue
_CfprCallhomeAnonymousReportingUserAcknowledged_Object = MibTableColumn
cfprCallhomeAnonymousReportingUserAcknowledged = _CfprCallhomeAnonymousReportingUserAcknowledged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 1, 1, 7),
    _CfprCallhomeAnonymousReportingUserAcknowledged_Type()
)
cfprCallhomeAnonymousReportingUserAcknowledged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingUserAcknowledged.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeAnonymousReportingUserAcknowledged.setDescription("Cisco Firepower callhome:AnonymousReporting:userAcknowledged managed object property")
_CfprCallhomeDestTable_Object = MibTable
cfprCallhomeDestTable = _CfprCallhomeDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cfprCallhomeDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestTable.setDescription("Cisco Firepower callhome:Dest managed object table")
_CfprCallhomeDestEntry_Object = MibTableRow
cfprCallhomeDestEntry = _CfprCallhomeDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2, 1)
)
cfprCallhomeDestEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeDestInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestEntry.setDescription("Entry for the cfprCallhomeDestTable table.")
_CfprCallhomeDestInstanceId_Type = CfprManagedObjectId
_CfprCallhomeDestInstanceId_Object = MibTableColumn
cfprCallhomeDestInstanceId = _CfprCallhomeDestInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2, 1, 1),
    _CfprCallhomeDestInstanceId_Type()
)
cfprCallhomeDestInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeDestInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeDestDn_Type = CfprManagedObjectDn
_CfprCallhomeDestDn_Object = MibTableColumn
cfprCallhomeDestDn = _CfprCallhomeDestDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2, 1, 2),
    _CfprCallhomeDestDn_Type()
)
cfprCallhomeDestDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeDestDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestDn.setDescription("Cisco Firepower callhome:Dest:dn managed object property")
_CfprCallhomeDestRn_Type = SnmpAdminString
_CfprCallhomeDestRn_Object = MibTableColumn
cfprCallhomeDestRn = _CfprCallhomeDestRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2, 1, 3),
    _CfprCallhomeDestRn_Type()
)
cfprCallhomeDestRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeDestRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestRn.setDescription("Cisco Firepower callhome:Dest:rn managed object property")
_CfprCallhomeDestAddress_Type = SnmpAdminString
_CfprCallhomeDestAddress_Object = MibTableColumn
cfprCallhomeDestAddress = _CfprCallhomeDestAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2, 1, 4),
    _CfprCallhomeDestAddress_Type()
)
cfprCallhomeDestAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeDestAddress.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestAddress.setDescription("Cisco Firepower callhome:Dest:address managed object property")
_CfprCallhomeDestName_Type = SnmpAdminString
_CfprCallhomeDestName_Object = MibTableColumn
cfprCallhomeDestName = _CfprCallhomeDestName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2, 1, 5),
    _CfprCallhomeDestName_Type()
)
cfprCallhomeDestName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeDestName.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestName.setDescription("Cisco Firepower callhome:Dest:name managed object property")
_CfprCallhomeDestProtocol_Type = CfprCallhomeCallhomeProtocol
_CfprCallhomeDestProtocol_Object = MibTableColumn
cfprCallhomeDestProtocol = _CfprCallhomeDestProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 2, 1, 6),
    _CfprCallhomeDestProtocol_Type()
)
cfprCallhomeDestProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeDestProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeDestProtocol.setDescription("Cisco Firepower callhome:Dest:protocol managed object property")
_CfprCallhomeEpTable_Object = MibTable
cfprCallhomeEpTable = _CfprCallhomeEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cfprCallhomeEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpTable.setDescription("Cisco Firepower callhome:Ep managed object table")
_CfprCallhomeEpEntry_Object = MibTableRow
cfprCallhomeEpEntry = _CfprCallhomeEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1)
)
cfprCallhomeEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpEntry.setDescription("Entry for the cfprCallhomeEpTable table.")
_CfprCallhomeEpInstanceId_Type = CfprManagedObjectId
_CfprCallhomeEpInstanceId_Object = MibTableColumn
cfprCallhomeEpInstanceId = _CfprCallhomeEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 1),
    _CfprCallhomeEpInstanceId_Type()
)
cfprCallhomeEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeEpDn_Type = CfprManagedObjectDn
_CfprCallhomeEpDn_Object = MibTableColumn
cfprCallhomeEpDn = _CfprCallhomeEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 2),
    _CfprCallhomeEpDn_Type()
)
cfprCallhomeEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpDn.setDescription("Cisco Firepower callhome:Ep:dn managed object property")
_CfprCallhomeEpRn_Type = SnmpAdminString
_CfprCallhomeEpRn_Object = MibTableColumn
cfprCallhomeEpRn = _CfprCallhomeEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 3),
    _CfprCallhomeEpRn_Type()
)
cfprCallhomeEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpRn.setDescription("Cisco Firepower callhome:Ep:rn managed object property")
_CfprCallhomeEpAdminState_Type = CfprCallhomeAdminState
_CfprCallhomeEpAdminState_Object = MibTableColumn
cfprCallhomeEpAdminState = _CfprCallhomeEpAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 4),
    _CfprCallhomeEpAdminState_Type()
)
cfprCallhomeEpAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpAdminState.setDescription("Cisco Firepower callhome:Ep:adminState managed object property")
_CfprCallhomeEpAlertThrottlingAdminState_Type = CfprCallhomeAlertThrottlingAdminState
_CfprCallhomeEpAlertThrottlingAdminState_Object = MibTableColumn
cfprCallhomeEpAlertThrottlingAdminState = _CfprCallhomeEpAlertThrottlingAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 5),
    _CfprCallhomeEpAlertThrottlingAdminState_Type()
)
cfprCallhomeEpAlertThrottlingAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpAlertThrottlingAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpAlertThrottlingAdminState.setDescription("Cisco Firepower callhome:Ep:alertThrottlingAdminState managed object property")
_CfprCallhomeEpConfigState_Type = CfprCallhomeEpConfigState
_CfprCallhomeEpConfigState_Object = MibTableColumn
cfprCallhomeEpConfigState = _CfprCallhomeEpConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 6),
    _CfprCallhomeEpConfigState_Type()
)
cfprCallhomeEpConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpConfigState.setDescription("Cisco Firepower callhome:Ep:configState managed object property")
_CfprCallhomeEpDescr_Type = SnmpAdminString
_CfprCallhomeEpDescr_Object = MibTableColumn
cfprCallhomeEpDescr = _CfprCallhomeEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 7),
    _CfprCallhomeEpDescr_Type()
)
cfprCallhomeEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpDescr.setDescription("Cisco Firepower callhome:Ep:descr managed object property")
_CfprCallhomeEpFsmDescr_Type = SnmpAdminString
_CfprCallhomeEpFsmDescr_Object = MibTableColumn
cfprCallhomeEpFsmDescr = _CfprCallhomeEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 8),
    _CfprCallhomeEpFsmDescr_Type()
)
cfprCallhomeEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmDescr.setDescription("Cisco Firepower callhome:Ep:fsmDescr managed object property")
_CfprCallhomeEpFsmPrev_Type = SnmpAdminString
_CfprCallhomeEpFsmPrev_Object = MibTableColumn
cfprCallhomeEpFsmPrev = _CfprCallhomeEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 9),
    _CfprCallhomeEpFsmPrev_Type()
)
cfprCallhomeEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmPrev.setDescription("Cisco Firepower callhome:Ep:fsmPrev managed object property")
_CfprCallhomeEpFsmProgr_Type = Gauge32
_CfprCallhomeEpFsmProgr_Object = MibTableColumn
cfprCallhomeEpFsmProgr = _CfprCallhomeEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 10),
    _CfprCallhomeEpFsmProgr_Type()
)
cfprCallhomeEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmProgr.setDescription("Cisco Firepower callhome:Ep:fsmProgr managed object property")
_CfprCallhomeEpFsmRmtInvErrCode_Type = Gauge32
_CfprCallhomeEpFsmRmtInvErrCode_Object = MibTableColumn
cfprCallhomeEpFsmRmtInvErrCode = _CfprCallhomeEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 11),
    _CfprCallhomeEpFsmRmtInvErrCode_Type()
)
cfprCallhomeEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtInvErrCode.setDescription("Cisco Firepower callhome:Ep:fsmRmtInvErrCode managed object property")
_CfprCallhomeEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprCallhomeEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprCallhomeEpFsmRmtInvErrDescr = _CfprCallhomeEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 12),
    _CfprCallhomeEpFsmRmtInvErrDescr_Type()
)
cfprCallhomeEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtInvErrDescr.setDescription("Cisco Firepower callhome:Ep:fsmRmtInvErrDescr managed object property")
_CfprCallhomeEpFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprCallhomeEpFsmRmtInvRslt_Object = MibTableColumn
cfprCallhomeEpFsmRmtInvRslt = _CfprCallhomeEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 13),
    _CfprCallhomeEpFsmRmtInvRslt_Type()
)
cfprCallhomeEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtInvRslt.setDescription("Cisco Firepower callhome:Ep:fsmRmtInvRslt managed object property")
_CfprCallhomeEpFsmStageDescr_Type = SnmpAdminString
_CfprCallhomeEpFsmStageDescr_Object = MibTableColumn
cfprCallhomeEpFsmStageDescr = _CfprCallhomeEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 14),
    _CfprCallhomeEpFsmStageDescr_Type()
)
cfprCallhomeEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageDescr.setDescription("Cisco Firepower callhome:Ep:fsmStageDescr managed object property")
_CfprCallhomeEpFsmStamp_Type = DateAndTime
_CfprCallhomeEpFsmStamp_Object = MibTableColumn
cfprCallhomeEpFsmStamp = _CfprCallhomeEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 15),
    _CfprCallhomeEpFsmStamp_Type()
)
cfprCallhomeEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStamp.setDescription("Cisco Firepower callhome:Ep:fsmStamp managed object property")
_CfprCallhomeEpFsmStatus_Type = SnmpAdminString
_CfprCallhomeEpFsmStatus_Object = MibTableColumn
cfprCallhomeEpFsmStatus = _CfprCallhomeEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 16),
    _CfprCallhomeEpFsmStatus_Type()
)
cfprCallhomeEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStatus.setDescription("Cisco Firepower callhome:Ep:fsmStatus managed object property")
_CfprCallhomeEpFsmTry_Type = Gauge32
_CfprCallhomeEpFsmTry_Object = MibTableColumn
cfprCallhomeEpFsmTry = _CfprCallhomeEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 17),
    _CfprCallhomeEpFsmTry_Type()
)
cfprCallhomeEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTry.setDescription("Cisco Firepower callhome:Ep:fsmTry managed object property")
_CfprCallhomeEpIntId_Type = SnmpAdminString
_CfprCallhomeEpIntId_Object = MibTableColumn
cfprCallhomeEpIntId = _CfprCallhomeEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 18),
    _CfprCallhomeEpIntId_Type()
)
cfprCallhomeEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpIntId.setDescription("Cisco Firepower callhome:Ep:intId managed object property")
_CfprCallhomeEpName_Type = SnmpAdminString
_CfprCallhomeEpName_Object = MibTableColumn
cfprCallhomeEpName = _CfprCallhomeEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 19),
    _CfprCallhomeEpName_Type()
)
cfprCallhomeEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpName.setDescription("Cisco Firepower callhome:Ep:name managed object property")
_CfprCallhomeEpPolicyLevel_Type = Gauge32
_CfprCallhomeEpPolicyLevel_Object = MibTableColumn
cfprCallhomeEpPolicyLevel = _CfprCallhomeEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 20),
    _CfprCallhomeEpPolicyLevel_Type()
)
cfprCallhomeEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpPolicyLevel.setDescription("Cisco Firepower callhome:Ep:policyLevel managed object property")
_CfprCallhomeEpPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprCallhomeEpPolicyOwner_Object = MibTableColumn
cfprCallhomeEpPolicyOwner = _CfprCallhomeEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 3, 1, 21),
    _CfprCallhomeEpPolicyOwner_Type()
)
cfprCallhomeEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpPolicyOwner.setDescription("Cisco Firepower callhome:Ep:policyOwner managed object property")
_CfprCallhomeEpFsmTable_Object = MibTable
cfprCallhomeEpFsmTable = _CfprCallhomeEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4)
)
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTable.setDescription("Cisco Firepower callhome:EpFsm managed object table")
_CfprCallhomeEpFsmEntry_Object = MibTableRow
cfprCallhomeEpFsmEntry = _CfprCallhomeEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1)
)
cfprCallhomeEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmEntry.setDescription("Entry for the cfprCallhomeEpFsmTable table.")
_CfprCallhomeEpFsmInstanceId_Type = CfprManagedObjectId
_CfprCallhomeEpFsmInstanceId_Object = MibTableColumn
cfprCallhomeEpFsmInstanceId = _CfprCallhomeEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 1),
    _CfprCallhomeEpFsmInstanceId_Type()
)
cfprCallhomeEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeEpFsmDn_Type = CfprManagedObjectDn
_CfprCallhomeEpFsmDn_Object = MibTableColumn
cfprCallhomeEpFsmDn = _CfprCallhomeEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 2),
    _CfprCallhomeEpFsmDn_Type()
)
cfprCallhomeEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmDn.setDescription("Cisco Firepower callhome:EpFsm:dn managed object property")
_CfprCallhomeEpFsmRn_Type = SnmpAdminString
_CfprCallhomeEpFsmRn_Object = MibTableColumn
cfprCallhomeEpFsmRn = _CfprCallhomeEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 3),
    _CfprCallhomeEpFsmRn_Type()
)
cfprCallhomeEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRn.setDescription("Cisco Firepower callhome:EpFsm:rn managed object property")
_CfprCallhomeEpFsmCompletionTime_Type = DateAndTime
_CfprCallhomeEpFsmCompletionTime_Object = MibTableColumn
cfprCallhomeEpFsmCompletionTime = _CfprCallhomeEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 4),
    _CfprCallhomeEpFsmCompletionTime_Type()
)
cfprCallhomeEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmCompletionTime.setDescription("Cisco Firepower callhome:EpFsm:completionTime managed object property")
_CfprCallhomeEpFsmCurrentFsm_Type = CfprCallhomeEpFsmCurrentFsm
_CfprCallhomeEpFsmCurrentFsm_Object = MibTableColumn
cfprCallhomeEpFsmCurrentFsm = _CfprCallhomeEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 5),
    _CfprCallhomeEpFsmCurrentFsm_Type()
)
cfprCallhomeEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmCurrentFsm.setDescription("Cisco Firepower callhome:EpFsm:currentFsm managed object property")
_CfprCallhomeEpFsmDescrData_Type = SnmpAdminString
_CfprCallhomeEpFsmDescrData_Object = MibTableColumn
cfprCallhomeEpFsmDescrData = _CfprCallhomeEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 6),
    _CfprCallhomeEpFsmDescrData_Type()
)
cfprCallhomeEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmDescrData.setDescription("Cisco Firepower callhome:EpFsm:descr managed object property")
_CfprCallhomeEpFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprCallhomeEpFsmFsmStatus_Object = MibTableColumn
cfprCallhomeEpFsmFsmStatus = _CfprCallhomeEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 7),
    _CfprCallhomeEpFsmFsmStatus_Type()
)
cfprCallhomeEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmFsmStatus.setDescription("Cisco Firepower callhome:EpFsm:fsmStatus managed object property")
_CfprCallhomeEpFsmProgress_Type = Gauge32
_CfprCallhomeEpFsmProgress_Object = MibTableColumn
cfprCallhomeEpFsmProgress = _CfprCallhomeEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 8),
    _CfprCallhomeEpFsmProgress_Type()
)
cfprCallhomeEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmProgress.setDescription("Cisco Firepower callhome:EpFsm:progress managed object property")
_CfprCallhomeEpFsmRmtErrCode_Type = Gauge32
_CfprCallhomeEpFsmRmtErrCode_Object = MibTableColumn
cfprCallhomeEpFsmRmtErrCode = _CfprCallhomeEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 9),
    _CfprCallhomeEpFsmRmtErrCode_Type()
)
cfprCallhomeEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtErrCode.setDescription("Cisco Firepower callhome:EpFsm:rmtErrCode managed object property")
_CfprCallhomeEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprCallhomeEpFsmRmtErrDescr_Object = MibTableColumn
cfprCallhomeEpFsmRmtErrDescr = _CfprCallhomeEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 10),
    _CfprCallhomeEpFsmRmtErrDescr_Type()
)
cfprCallhomeEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtErrDescr.setDescription("Cisco Firepower callhome:EpFsm:rmtErrDescr managed object property")
_CfprCallhomeEpFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprCallhomeEpFsmRmtRslt_Object = MibTableColumn
cfprCallhomeEpFsmRmtRslt = _CfprCallhomeEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 4, 1, 11),
    _CfprCallhomeEpFsmRmtRslt_Type()
)
cfprCallhomeEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmRmtRslt.setDescription("Cisco Firepower callhome:EpFsm:rmtRslt managed object property")
_CfprCallhomeEpFsmStageTable_Object = MibTable
cfprCallhomeEpFsmStageTable = _CfprCallhomeEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5)
)
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageTable.setDescription("Cisco Firepower callhome:EpFsmStage managed object table")
_CfprCallhomeEpFsmStageEntry_Object = MibTableRow
cfprCallhomeEpFsmStageEntry = _CfprCallhomeEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1)
)
cfprCallhomeEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageEntry.setDescription("Entry for the cfprCallhomeEpFsmStageTable table.")
_CfprCallhomeEpFsmStageInstanceId_Type = CfprManagedObjectId
_CfprCallhomeEpFsmStageInstanceId_Object = MibTableColumn
cfprCallhomeEpFsmStageInstanceId = _CfprCallhomeEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 1),
    _CfprCallhomeEpFsmStageInstanceId_Type()
)
cfprCallhomeEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeEpFsmStageDn_Type = CfprManagedObjectDn
_CfprCallhomeEpFsmStageDn_Object = MibTableColumn
cfprCallhomeEpFsmStageDn = _CfprCallhomeEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 2),
    _CfprCallhomeEpFsmStageDn_Type()
)
cfprCallhomeEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageDn.setDescription("Cisco Firepower callhome:EpFsmStage:dn managed object property")
_CfprCallhomeEpFsmStageRn_Type = SnmpAdminString
_CfprCallhomeEpFsmStageRn_Object = MibTableColumn
cfprCallhomeEpFsmStageRn = _CfprCallhomeEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 3),
    _CfprCallhomeEpFsmStageRn_Type()
)
cfprCallhomeEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageRn.setDescription("Cisco Firepower callhome:EpFsmStage:rn managed object property")
_CfprCallhomeEpFsmStageDescrData_Type = SnmpAdminString
_CfprCallhomeEpFsmStageDescrData_Object = MibTableColumn
cfprCallhomeEpFsmStageDescrData = _CfprCallhomeEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 4),
    _CfprCallhomeEpFsmStageDescrData_Type()
)
cfprCallhomeEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageDescrData.setDescription("Cisco Firepower callhome:EpFsmStage:descr managed object property")
_CfprCallhomeEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprCallhomeEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprCallhomeEpFsmStageLastUpdateTime = _CfprCallhomeEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 5),
    _CfprCallhomeEpFsmStageLastUpdateTime_Type()
)
cfprCallhomeEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageLastUpdateTime.setDescription("Cisco Firepower callhome:EpFsmStage:lastUpdateTime managed object property")
_CfprCallhomeEpFsmStageName_Type = CfprCallhomeEpFsmStageName
_CfprCallhomeEpFsmStageName_Object = MibTableColumn
cfprCallhomeEpFsmStageName = _CfprCallhomeEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 6),
    _CfprCallhomeEpFsmStageName_Type()
)
cfprCallhomeEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageName.setDescription("Cisco Firepower callhome:EpFsmStage:name managed object property")
_CfprCallhomeEpFsmStageOrder_Type = Gauge32
_CfprCallhomeEpFsmStageOrder_Object = MibTableColumn
cfprCallhomeEpFsmStageOrder = _CfprCallhomeEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 7),
    _CfprCallhomeEpFsmStageOrder_Type()
)
cfprCallhomeEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageOrder.setDescription("Cisco Firepower callhome:EpFsmStage:order managed object property")
_CfprCallhomeEpFsmStageRetry_Type = Gauge32
_CfprCallhomeEpFsmStageRetry_Object = MibTableColumn
cfprCallhomeEpFsmStageRetry = _CfprCallhomeEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 8),
    _CfprCallhomeEpFsmStageRetry_Type()
)
cfprCallhomeEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageRetry.setDescription("Cisco Firepower callhome:EpFsmStage:retry managed object property")
_CfprCallhomeEpFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprCallhomeEpFsmStageStageStatus_Object = MibTableColumn
cfprCallhomeEpFsmStageStageStatus = _CfprCallhomeEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 5, 1, 9),
    _CfprCallhomeEpFsmStageStageStatus_Type()
)
cfprCallhomeEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmStageStageStatus.setDescription("Cisco Firepower callhome:EpFsmStage:stageStatus managed object property")
_CfprCallhomeEpFsmTaskTable_Object = MibTable
cfprCallhomeEpFsmTaskTable = _CfprCallhomeEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6)
)
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskTable.setDescription("Cisco Firepower callhome:EpFsmTask managed object table")
_CfprCallhomeEpFsmTaskEntry_Object = MibTableRow
cfprCallhomeEpFsmTaskEntry = _CfprCallhomeEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1)
)
cfprCallhomeEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskEntry.setDescription("Entry for the cfprCallhomeEpFsmTaskTable table.")
_CfprCallhomeEpFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprCallhomeEpFsmTaskInstanceId_Object = MibTableColumn
cfprCallhomeEpFsmTaskInstanceId = _CfprCallhomeEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1, 1),
    _CfprCallhomeEpFsmTaskInstanceId_Type()
)
cfprCallhomeEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeEpFsmTaskDn_Type = CfprManagedObjectDn
_CfprCallhomeEpFsmTaskDn_Object = MibTableColumn
cfprCallhomeEpFsmTaskDn = _CfprCallhomeEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1, 2),
    _CfprCallhomeEpFsmTaskDn_Type()
)
cfprCallhomeEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskDn.setDescription("Cisco Firepower callhome:EpFsmTask:dn managed object property")
_CfprCallhomeEpFsmTaskRn_Type = SnmpAdminString
_CfprCallhomeEpFsmTaskRn_Object = MibTableColumn
cfprCallhomeEpFsmTaskRn = _CfprCallhomeEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1, 3),
    _CfprCallhomeEpFsmTaskRn_Type()
)
cfprCallhomeEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskRn.setDescription("Cisco Firepower callhome:EpFsmTask:rn managed object property")
_CfprCallhomeEpFsmTaskCompletion_Type = CfprFsmCompletion
_CfprCallhomeEpFsmTaskCompletion_Object = MibTableColumn
cfprCallhomeEpFsmTaskCompletion = _CfprCallhomeEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1, 4),
    _CfprCallhomeEpFsmTaskCompletion_Type()
)
cfprCallhomeEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskCompletion.setDescription("Cisco Firepower callhome:EpFsmTask:completion managed object property")
_CfprCallhomeEpFsmTaskFlags_Type = CfprFsmFlags
_CfprCallhomeEpFsmTaskFlags_Object = MibTableColumn
cfprCallhomeEpFsmTaskFlags = _CfprCallhomeEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1, 5),
    _CfprCallhomeEpFsmTaskFlags_Type()
)
cfprCallhomeEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskFlags.setDescription("Cisco Firepower callhome:EpFsmTask:flags managed object property")
_CfprCallhomeEpFsmTaskItem_Type = CfprCallhomeEpFsmTaskItem
_CfprCallhomeEpFsmTaskItem_Object = MibTableColumn
cfprCallhomeEpFsmTaskItem = _CfprCallhomeEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1, 6),
    _CfprCallhomeEpFsmTaskItem_Type()
)
cfprCallhomeEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskItem.setDescription("Cisco Firepower callhome:EpFsmTask:item managed object property")
_CfprCallhomeEpFsmTaskSeqId_Type = Gauge32
_CfprCallhomeEpFsmTaskSeqId_Object = MibTableColumn
cfprCallhomeEpFsmTaskSeqId = _CfprCallhomeEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 6, 1, 7),
    _CfprCallhomeEpFsmTaskSeqId_Type()
)
cfprCallhomeEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeEpFsmTaskSeqId.setDescription("Cisco Firepower callhome:EpFsmTask:seqId managed object property")
_CfprCallhomeHttpProxyTable_Object = MibTable
cfprCallhomeHttpProxyTable = _CfprCallhomeHttpProxyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7)
)
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyTable.setDescription("Cisco Firepower callhome:HttpProxy managed object table")
_CfprCallhomeHttpProxyEntry_Object = MibTableRow
cfprCallhomeHttpProxyEntry = _CfprCallhomeHttpProxyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7, 1)
)
cfprCallhomeHttpProxyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeHttpProxyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyEntry.setDescription("Entry for the cfprCallhomeHttpProxyTable table.")
_CfprCallhomeHttpProxyInstanceId_Type = CfprManagedObjectId
_CfprCallhomeHttpProxyInstanceId_Object = MibTableColumn
cfprCallhomeHttpProxyInstanceId = _CfprCallhomeHttpProxyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7, 1, 1),
    _CfprCallhomeHttpProxyInstanceId_Type()
)
cfprCallhomeHttpProxyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeHttpProxyDn_Type = CfprManagedObjectDn
_CfprCallhomeHttpProxyDn_Object = MibTableColumn
cfprCallhomeHttpProxyDn = _CfprCallhomeHttpProxyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7, 1, 2),
    _CfprCallhomeHttpProxyDn_Type()
)
cfprCallhomeHttpProxyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyDn.setDescription("Cisco Firepower callhome:HttpProxy:dn managed object property")
_CfprCallhomeHttpProxyRn_Type = SnmpAdminString
_CfprCallhomeHttpProxyRn_Object = MibTableColumn
cfprCallhomeHttpProxyRn = _CfprCallhomeHttpProxyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7, 1, 3),
    _CfprCallhomeHttpProxyRn_Type()
)
cfprCallhomeHttpProxyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyRn.setDescription("Cisco Firepower callhome:HttpProxy:rn managed object property")
_CfprCallhomeHttpProxyProxyServerEnable_Type = CfprCallhomeHttpProxyEnable
_CfprCallhomeHttpProxyProxyServerEnable_Object = MibTableColumn
cfprCallhomeHttpProxyProxyServerEnable = _CfprCallhomeHttpProxyProxyServerEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7, 1, 4),
    _CfprCallhomeHttpProxyProxyServerEnable_Type()
)
cfprCallhomeHttpProxyProxyServerEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyProxyServerEnable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyProxyServerEnable.setDescription("Cisco Firepower callhome:HttpProxy:proxyServerEnable managed object property")
_CfprCallhomeHttpProxyProxyServerPort_Type = Gauge32
_CfprCallhomeHttpProxyProxyServerPort_Object = MibTableColumn
cfprCallhomeHttpProxyProxyServerPort = _CfprCallhomeHttpProxyProxyServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7, 1, 5),
    _CfprCallhomeHttpProxyProxyServerPort_Type()
)
cfprCallhomeHttpProxyProxyServerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyProxyServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyProxyServerPort.setDescription("Cisco Firepower callhome:HttpProxy:proxyServerPort managed object property")
_CfprCallhomeHttpProxyProxyServerUrl_Type = SnmpAdminString
_CfprCallhomeHttpProxyProxyServerUrl_Object = MibTableColumn
cfprCallhomeHttpProxyProxyServerUrl = _CfprCallhomeHttpProxyProxyServerUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 7, 1, 6),
    _CfprCallhomeHttpProxyProxyServerUrl_Type()
)
cfprCallhomeHttpProxyProxyServerUrl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyProxyServerUrl.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeHttpProxyProxyServerUrl.setDescription("Cisco Firepower callhome:HttpProxy:proxyServerUrl managed object property")
_CfprCallhomePeriodicSystemInventoryTable_Object = MibTable
cfprCallhomePeriodicSystemInventoryTable = _CfprCallhomePeriodicSystemInventoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8)
)
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTable.setDescription("Cisco Firepower callhome:PeriodicSystemInventory managed object table")
_CfprCallhomePeriodicSystemInventoryEntry_Object = MibTableRow
cfprCallhomePeriodicSystemInventoryEntry = _CfprCallhomePeriodicSystemInventoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1)
)
cfprCallhomePeriodicSystemInventoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomePeriodicSystemInventoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryEntry.setDescription("Entry for the cfprCallhomePeriodicSystemInventoryTable table.")
_CfprCallhomePeriodicSystemInventoryInstanceId_Type = CfprManagedObjectId
_CfprCallhomePeriodicSystemInventoryInstanceId_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryInstanceId = _CfprCallhomePeriodicSystemInventoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 1),
    _CfprCallhomePeriodicSystemInventoryInstanceId_Type()
)
cfprCallhomePeriodicSystemInventoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomePeriodicSystemInventoryDn_Type = CfprManagedObjectDn
_CfprCallhomePeriodicSystemInventoryDn_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryDn = _CfprCallhomePeriodicSystemInventoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 2),
    _CfprCallhomePeriodicSystemInventoryDn_Type()
)
cfprCallhomePeriodicSystemInventoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryDn.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:dn managed object property")
_CfprCallhomePeriodicSystemInventoryRn_Type = SnmpAdminString
_CfprCallhomePeriodicSystemInventoryRn_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryRn = _CfprCallhomePeriodicSystemInventoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 3),
    _CfprCallhomePeriodicSystemInventoryRn_Type()
)
cfprCallhomePeriodicSystemInventoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryRn.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:rn managed object property")
_CfprCallhomePeriodicSystemInventoryAdminState_Type = CfprCallhomeAdminState
_CfprCallhomePeriodicSystemInventoryAdminState_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryAdminState = _CfprCallhomePeriodicSystemInventoryAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 4),
    _CfprCallhomePeriodicSystemInventoryAdminState_Type()
)
cfprCallhomePeriodicSystemInventoryAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryAdminState.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:adminState managed object property")
_CfprCallhomePeriodicSystemInventoryIntervalDays_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryIntervalDays_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryIntervalDays = _CfprCallhomePeriodicSystemInventoryIntervalDays_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 5),
    _CfprCallhomePeriodicSystemInventoryIntervalDays_Type()
)
cfprCallhomePeriodicSystemInventoryIntervalDays.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryIntervalDays.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryIntervalDays.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:intervalDays managed object property")
_CfprCallhomePeriodicSystemInventoryLastDeadline_Type = DateAndTime
_CfprCallhomePeriodicSystemInventoryLastDeadline_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryLastDeadline = _CfprCallhomePeriodicSystemInventoryLastDeadline_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 6),
    _CfprCallhomePeriodicSystemInventoryLastDeadline_Type()
)
cfprCallhomePeriodicSystemInventoryLastDeadline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryLastDeadline.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryLastDeadline.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:lastDeadline managed object property")
_CfprCallhomePeriodicSystemInventoryMaximumRetryCount_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryMaximumRetryCount_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryMaximumRetryCount = _CfprCallhomePeriodicSystemInventoryMaximumRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 7),
    _CfprCallhomePeriodicSystemInventoryMaximumRetryCount_Type()
)
cfprCallhomePeriodicSystemInventoryMaximumRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryMaximumRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryMaximumRetryCount.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:maximumRetryCoun t managed object property")
_CfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds = _CfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 8),
    _CfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds_Type()
)
cfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:minimumSendNowIn tervalSeconds managed object property")
_CfprCallhomePeriodicSystemInventoryNextDeadline_Type = DateAndTime
_CfprCallhomePeriodicSystemInventoryNextDeadline_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryNextDeadline = _CfprCallhomePeriodicSystemInventoryNextDeadline_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 9),
    _CfprCallhomePeriodicSystemInventoryNextDeadline_Type()
)
cfprCallhomePeriodicSystemInventoryNextDeadline.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryNextDeadline.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryNextDeadline.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:nextDeadline managed object property")
_CfprCallhomePeriodicSystemInventoryPollIntervalSeconds_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryPollIntervalSeconds_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryPollIntervalSeconds = _CfprCallhomePeriodicSystemInventoryPollIntervalSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 10),
    _CfprCallhomePeriodicSystemInventoryPollIntervalSeconds_Type()
)
cfprCallhomePeriodicSystemInventoryPollIntervalSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryPollIntervalSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryPollIntervalSeconds.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:pollIntervalSeco nds managed object property")
_CfprCallhomePeriodicSystemInventoryRetryCount_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryRetryCount_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryRetryCount = _CfprCallhomePeriodicSystemInventoryRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 11),
    _CfprCallhomePeriodicSystemInventoryRetryCount_Type()
)
cfprCallhomePeriodicSystemInventoryRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryRetryCount.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:retryCount managed object property")
_CfprCallhomePeriodicSystemInventoryRetryDelayMinutes_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryRetryDelayMinutes_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryRetryDelayMinutes = _CfprCallhomePeriodicSystemInventoryRetryDelayMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 12),
    _CfprCallhomePeriodicSystemInventoryRetryDelayMinutes_Type()
)
cfprCallhomePeriodicSystemInventoryRetryDelayMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryRetryDelayMinutes.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryRetryDelayMinutes.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:retryDelayMinute s managed object property")
_CfprCallhomePeriodicSystemInventorySendNow_Type = TruthValue
_CfprCallhomePeriodicSystemInventorySendNow_Object = MibTableColumn
cfprCallhomePeriodicSystemInventorySendNow = _CfprCallhomePeriodicSystemInventorySendNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 13),
    _CfprCallhomePeriodicSystemInventorySendNow_Type()
)
cfprCallhomePeriodicSystemInventorySendNow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventorySendNow.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventorySendNow.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:sendNow managed object property")
_CfprCallhomePeriodicSystemInventoryTimeOfDayHour_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryTimeOfDayHour_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryTimeOfDayHour = _CfprCallhomePeriodicSystemInventoryTimeOfDayHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 14),
    _CfprCallhomePeriodicSystemInventoryTimeOfDayHour_Type()
)
cfprCallhomePeriodicSystemInventoryTimeOfDayHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfDayHour.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfDayHour.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfDayHour managed object property")
_CfprCallhomePeriodicSystemInventoryTimeOfDayMinute_Type = Gauge32
_CfprCallhomePeriodicSystemInventoryTimeOfDayMinute_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryTimeOfDayMinute = _CfprCallhomePeriodicSystemInventoryTimeOfDayMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 15),
    _CfprCallhomePeriodicSystemInventoryTimeOfDayMinute_Type()
)
cfprCallhomePeriodicSystemInventoryTimeOfDayMinute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfDayMinute.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfDayMinute.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfDayMinute managed object property")
_CfprCallhomePeriodicSystemInventoryTimeOfLastAttempt_Type = DateAndTime
_CfprCallhomePeriodicSystemInventoryTimeOfLastAttempt_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryTimeOfLastAttempt = _CfprCallhomePeriodicSystemInventoryTimeOfLastAttempt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 16),
    _CfprCallhomePeriodicSystemInventoryTimeOfLastAttempt_Type()
)
cfprCallhomePeriodicSystemInventoryTimeOfLastAttempt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfLastAttempt.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfLastAttempt.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfLastAttemp t managed object property")
_CfprCallhomePeriodicSystemInventoryTimeOfLastSuccess_Type = DateAndTime
_CfprCallhomePeriodicSystemInventoryTimeOfLastSuccess_Object = MibTableColumn
cfprCallhomePeriodicSystemInventoryTimeOfLastSuccess = _CfprCallhomePeriodicSystemInventoryTimeOfLastSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 8, 1, 17),
    _CfprCallhomePeriodicSystemInventoryTimeOfLastSuccess_Type()
)
cfprCallhomePeriodicSystemInventoryTimeOfLastSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfLastSuccess.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePeriodicSystemInventoryTimeOfLastSuccess.setDescription("Cisco Firepower callhome:PeriodicSystemInventory:timeOfLastSucces s managed object property")
_CfprCallhomePolicyTable_Object = MibTable
cfprCallhomePolicyTable = _CfprCallhomePolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9)
)
if mibBuilder.loadTexts:
    cfprCallhomePolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyTable.setDescription("Cisco Firepower callhome:Policy managed object table")
_CfprCallhomePolicyEntry_Object = MibTableRow
cfprCallhomePolicyEntry = _CfprCallhomePolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1)
)
cfprCallhomePolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomePolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomePolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyEntry.setDescription("Entry for the cfprCallhomePolicyTable table.")
_CfprCallhomePolicyInstanceId_Type = CfprManagedObjectId
_CfprCallhomePolicyInstanceId_Object = MibTableColumn
cfprCallhomePolicyInstanceId = _CfprCallhomePolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1, 1),
    _CfprCallhomePolicyInstanceId_Type()
)
cfprCallhomePolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomePolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomePolicyDn_Type = CfprManagedObjectDn
_CfprCallhomePolicyDn_Object = MibTableColumn
cfprCallhomePolicyDn = _CfprCallhomePolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1, 2),
    _CfprCallhomePolicyDn_Type()
)
cfprCallhomePolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyDn.setDescription("Cisco Firepower callhome:Policy:dn managed object property")
_CfprCallhomePolicyRn_Type = SnmpAdminString
_CfprCallhomePolicyRn_Object = MibTableColumn
cfprCallhomePolicyRn = _CfprCallhomePolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1, 3),
    _CfprCallhomePolicyRn_Type()
)
cfprCallhomePolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyRn.setDescription("Cisco Firepower callhome:Policy:rn managed object property")
_CfprCallhomePolicyAdminState_Type = CfprCallhomePolicyAdminState
_CfprCallhomePolicyAdminState_Object = MibTableColumn
cfprCallhomePolicyAdminState = _CfprCallhomePolicyAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1, 4),
    _CfprCallhomePolicyAdminState_Type()
)
cfprCallhomePolicyAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePolicyAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyAdminState.setDescription("Cisco Firepower callhome:Policy:adminState managed object property")
_CfprCallhomePolicyCause_Type = CfprConditionCallHomeCause
_CfprCallhomePolicyCause_Object = MibTableColumn
cfprCallhomePolicyCause = _CfprCallhomePolicyCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1, 5),
    _CfprCallhomePolicyCause_Type()
)
cfprCallhomePolicyCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePolicyCause.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyCause.setDescription("Cisco Firepower callhome:Policy:cause managed object property")
_CfprCallhomePolicyDescr_Type = SnmpAdminString
_CfprCallhomePolicyDescr_Object = MibTableColumn
cfprCallhomePolicyDescr = _CfprCallhomePolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1, 6),
    _CfprCallhomePolicyDescr_Type()
)
cfprCallhomePolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyDescr.setDescription("Cisco Firepower callhome:Policy:descr managed object property")
_CfprCallhomePolicyName_Type = SnmpAdminString
_CfprCallhomePolicyName_Object = MibTableColumn
cfprCallhomePolicyName = _CfprCallhomePolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 9, 1, 7),
    _CfprCallhomePolicyName_Type()
)
cfprCallhomePolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomePolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomePolicyName.setDescription("Cisco Firepower callhome:Policy:name managed object property")
_CfprCallhomeProfileTable_Object = MibTable
cfprCallhomeProfileTable = _CfprCallhomeProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10)
)
if mibBuilder.loadTexts:
    cfprCallhomeProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileTable.setDescription("Cisco Firepower callhome:Profile managed object table")
_CfprCallhomeProfileEntry_Object = MibTableRow
cfprCallhomeProfileEntry = _CfprCallhomeProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1)
)
cfprCallhomeProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileEntry.setDescription("Entry for the cfprCallhomeProfileTable table.")
_CfprCallhomeProfileInstanceId_Type = CfprManagedObjectId
_CfprCallhomeProfileInstanceId_Object = MibTableColumn
cfprCallhomeProfileInstanceId = _CfprCallhomeProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 1),
    _CfprCallhomeProfileInstanceId_Type()
)
cfprCallhomeProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeProfileDn_Type = CfprManagedObjectDn
_CfprCallhomeProfileDn_Object = MibTableColumn
cfprCallhomeProfileDn = _CfprCallhomeProfileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 2),
    _CfprCallhomeProfileDn_Type()
)
cfprCallhomeProfileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileDn.setDescription("Cisco Firepower callhome:Profile:dn managed object property")
_CfprCallhomeProfileRn_Type = SnmpAdminString
_CfprCallhomeProfileRn_Object = MibTableColumn
cfprCallhomeProfileRn = _CfprCallhomeProfileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 3),
    _CfprCallhomeProfileRn_Type()
)
cfprCallhomeProfileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileRn.setDescription("Cisco Firepower callhome:Profile:rn managed object property")
_CfprCallhomeProfileAlertGroups_Type = CfprCallhomeAlertGroups
_CfprCallhomeProfileAlertGroups_Object = MibTableColumn
cfprCallhomeProfileAlertGroups = _CfprCallhomeProfileAlertGroups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 4),
    _CfprCallhomeProfileAlertGroups_Type()
)
cfprCallhomeProfileAlertGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileAlertGroups.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileAlertGroups.setDescription("Cisco Firepower callhome:Profile:alertGroups managed object property")
_CfprCallhomeProfileDescr_Type = SnmpAdminString
_CfprCallhomeProfileDescr_Object = MibTableColumn
cfprCallhomeProfileDescr = _CfprCallhomeProfileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 5),
    _CfprCallhomeProfileDescr_Type()
)
cfprCallhomeProfileDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileDescr.setDescription("Cisco Firepower callhome:Profile:descr managed object property")
_CfprCallhomeProfileFormat_Type = CfprCallhomeFormat
_CfprCallhomeProfileFormat_Object = MibTableColumn
cfprCallhomeProfileFormat = _CfprCallhomeProfileFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 6),
    _CfprCallhomeProfileFormat_Type()
)
cfprCallhomeProfileFormat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileFormat.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileFormat.setDescription("Cisco Firepower callhome:Profile:format managed object property")
_CfprCallhomeProfileLevel_Type = CfprCallhomeLevel
_CfprCallhomeProfileLevel_Object = MibTableColumn
cfprCallhomeProfileLevel = _CfprCallhomeProfileLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 7),
    _CfprCallhomeProfileLevel_Type()
)
cfprCallhomeProfileLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileLevel.setDescription("Cisco Firepower callhome:Profile:level managed object property")
_CfprCallhomeProfileMaxSize_Type = Gauge32
_CfprCallhomeProfileMaxSize_Object = MibTableColumn
cfprCallhomeProfileMaxSize = _CfprCallhomeProfileMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 8),
    _CfprCallhomeProfileMaxSize_Type()
)
cfprCallhomeProfileMaxSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileMaxSize.setDescription("Cisco Firepower callhome:Profile:maxSize managed object property")
_CfprCallhomeProfileName_Type = SnmpAdminString
_CfprCallhomeProfileName_Object = MibTableColumn
cfprCallhomeProfileName = _CfprCallhomeProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 9),
    _CfprCallhomeProfileName_Type()
)
cfprCallhomeProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileName.setDescription("Cisco Firepower callhome:Profile:name managed object property")
_CfprCallhomeProfileReporting_Type = CfprCallhomeReportingType
_CfprCallhomeProfileReporting_Object = MibTableColumn
cfprCallhomeProfileReporting = _CfprCallhomeProfileReporting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 10, 1, 10),
    _CfprCallhomeProfileReporting_Type()
)
cfprCallhomeProfileReporting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeProfileReporting.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeProfileReporting.setDescription("Cisco Firepower callhome:Profile:reporting managed object property")
_CfprCallhomeSmtpTable_Object = MibTable
cfprCallhomeSmtpTable = _CfprCallhomeSmtpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 11)
)
if mibBuilder.loadTexts:
    cfprCallhomeSmtpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpTable.setDescription("Cisco Firepower callhome:Smtp managed object table")
_CfprCallhomeSmtpEntry_Object = MibTableRow
cfprCallhomeSmtpEntry = _CfprCallhomeSmtpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 11, 1)
)
cfprCallhomeSmtpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeSmtpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeSmtpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpEntry.setDescription("Entry for the cfprCallhomeSmtpTable table.")
_CfprCallhomeSmtpInstanceId_Type = CfprManagedObjectId
_CfprCallhomeSmtpInstanceId_Object = MibTableColumn
cfprCallhomeSmtpInstanceId = _CfprCallhomeSmtpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 11, 1, 1),
    _CfprCallhomeSmtpInstanceId_Type()
)
cfprCallhomeSmtpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeSmtpDn_Type = CfprManagedObjectDn
_CfprCallhomeSmtpDn_Object = MibTableColumn
cfprCallhomeSmtpDn = _CfprCallhomeSmtpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 11, 1, 2),
    _CfprCallhomeSmtpDn_Type()
)
cfprCallhomeSmtpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpDn.setDescription("Cisco Firepower callhome:Smtp:dn managed object property")
_CfprCallhomeSmtpRn_Type = SnmpAdminString
_CfprCallhomeSmtpRn_Object = MibTableColumn
cfprCallhomeSmtpRn = _CfprCallhomeSmtpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 11, 1, 3),
    _CfprCallhomeSmtpRn_Type()
)
cfprCallhomeSmtpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpRn.setDescription("Cisco Firepower callhome:Smtp:rn managed object property")
_CfprCallhomeSmtpHost_Type = SnmpAdminString
_CfprCallhomeSmtpHost_Object = MibTableColumn
cfprCallhomeSmtpHost = _CfprCallhomeSmtpHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 11, 1, 4),
    _CfprCallhomeSmtpHost_Type()
)
cfprCallhomeSmtpHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpHost.setDescription("Cisco Firepower callhome:Smtp:host managed object property")
_CfprCallhomeSmtpPort_Type = Gauge32
_CfprCallhomeSmtpPort_Object = MibTableColumn
cfprCallhomeSmtpPort = _CfprCallhomeSmtpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 11, 1, 5),
    _CfprCallhomeSmtpPort_Type()
)
cfprCallhomeSmtpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSmtpPort.setDescription("Cisco Firepower callhome:Smtp:port managed object property")
_CfprCallhomeSourceTable_Object = MibTable
cfprCallhomeSourceTable = _CfprCallhomeSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12)
)
if mibBuilder.loadTexts:
    cfprCallhomeSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceTable.setDescription("Cisco Firepower callhome:Source managed object table")
_CfprCallhomeSourceEntry_Object = MibTableRow
cfprCallhomeSourceEntry = _CfprCallhomeSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1)
)
cfprCallhomeSourceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeSourceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceEntry.setDescription("Entry for the cfprCallhomeSourceTable table.")
_CfprCallhomeSourceInstanceId_Type = CfprManagedObjectId
_CfprCallhomeSourceInstanceId_Object = MibTableColumn
cfprCallhomeSourceInstanceId = _CfprCallhomeSourceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 1),
    _CfprCallhomeSourceInstanceId_Type()
)
cfprCallhomeSourceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeSourceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeSourceDn_Type = CfprManagedObjectDn
_CfprCallhomeSourceDn_Object = MibTableColumn
cfprCallhomeSourceDn = _CfprCallhomeSourceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 2),
    _CfprCallhomeSourceDn_Type()
)
cfprCallhomeSourceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceDn.setDescription("Cisco Firepower callhome:Source:dn managed object property")
_CfprCallhomeSourceRn_Type = SnmpAdminString
_CfprCallhomeSourceRn_Object = MibTableColumn
cfprCallhomeSourceRn = _CfprCallhomeSourceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 3),
    _CfprCallhomeSourceRn_Type()
)
cfprCallhomeSourceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceRn.setDescription("Cisco Firepower callhome:Source:rn managed object property")
_CfprCallhomeSourceAddr_Type = SnmpAdminString
_CfprCallhomeSourceAddr_Object = MibTableColumn
cfprCallhomeSourceAddr = _CfprCallhomeSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 4),
    _CfprCallhomeSourceAddr_Type()
)
cfprCallhomeSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceAddr.setDescription("Cisco Firepower callhome:Source:addr managed object property")
_CfprCallhomeSourceContact_Type = SnmpAdminString
_CfprCallhomeSourceContact_Object = MibTableColumn
cfprCallhomeSourceContact = _CfprCallhomeSourceContact_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 5),
    _CfprCallhomeSourceContact_Type()
)
cfprCallhomeSourceContact.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceContact.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceContact.setDescription("Cisco Firepower callhome:Source:contact managed object property")
_CfprCallhomeSourceContract_Type = SnmpAdminString
_CfprCallhomeSourceContract_Object = MibTableColumn
cfprCallhomeSourceContract = _CfprCallhomeSourceContract_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 6),
    _CfprCallhomeSourceContract_Type()
)
cfprCallhomeSourceContract.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceContract.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceContract.setDescription("Cisco Firepower callhome:Source:contract managed object property")
_CfprCallhomeSourceCustomer_Type = SnmpAdminString
_CfprCallhomeSourceCustomer_Object = MibTableColumn
cfprCallhomeSourceCustomer = _CfprCallhomeSourceCustomer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 7),
    _CfprCallhomeSourceCustomer_Type()
)
cfprCallhomeSourceCustomer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceCustomer.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceCustomer.setDescription("Cisco Firepower callhome:Source:customer managed object property")
_CfprCallhomeSourceEmail_Type = SnmpAdminString
_CfprCallhomeSourceEmail_Object = MibTableColumn
cfprCallhomeSourceEmail = _CfprCallhomeSourceEmail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 8),
    _CfprCallhomeSourceEmail_Type()
)
cfprCallhomeSourceEmail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceEmail.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceEmail.setDescription("Cisco Firepower callhome:Source:email managed object property")
_CfprCallhomeSourceFrom_Type = SnmpAdminString
_CfprCallhomeSourceFrom_Object = MibTableColumn
cfprCallhomeSourceFrom = _CfprCallhomeSourceFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 9),
    _CfprCallhomeSourceFrom_Type()
)
cfprCallhomeSourceFrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceFrom.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceFrom.setDescription("Cisco Firepower callhome:Source:from managed object property")
_CfprCallhomeSourcePhone_Type = SnmpAdminString
_CfprCallhomeSourcePhone_Object = MibTableColumn
cfprCallhomeSourcePhone = _CfprCallhomeSourcePhone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 10),
    _CfprCallhomeSourcePhone_Type()
)
cfprCallhomeSourcePhone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourcePhone.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourcePhone.setDescription("Cisco Firepower callhome:Source:phone managed object property")
_CfprCallhomeSourceReplyTo_Type = SnmpAdminString
_CfprCallhomeSourceReplyTo_Object = MibTableColumn
cfprCallhomeSourceReplyTo = _CfprCallhomeSourceReplyTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 11),
    _CfprCallhomeSourceReplyTo_Type()
)
cfprCallhomeSourceReplyTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceReplyTo.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceReplyTo.setDescription("Cisco Firepower callhome:Source:replyTo managed object property")
_CfprCallhomeSourceSite_Type = SnmpAdminString
_CfprCallhomeSourceSite_Object = MibTableColumn
cfprCallhomeSourceSite = _CfprCallhomeSourceSite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 12),
    _CfprCallhomeSourceSite_Type()
)
cfprCallhomeSourceSite.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceSite.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceSite.setDescription("Cisco Firepower callhome:Source:site managed object property")
_CfprCallhomeSourceUrgency_Type = CfprCallhomeUrgency
_CfprCallhomeSourceUrgency_Object = MibTableColumn
cfprCallhomeSourceUrgency = _CfprCallhomeSourceUrgency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 12, 1, 13),
    _CfprCallhomeSourceUrgency_Type()
)
cfprCallhomeSourceUrgency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeSourceUrgency.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeSourceUrgency.setDescription("Cisco Firepower callhome:Source:urgency managed object property")
_CfprCallhomeTestAlertTable_Object = MibTable
cfprCallhomeTestAlertTable = _CfprCallhomeTestAlertTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13)
)
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertTable.setDescription("Cisco Firepower callhome:TestAlert managed object table")
_CfprCallhomeTestAlertEntry_Object = MibTableRow
cfprCallhomeTestAlertEntry = _CfprCallhomeTestAlertEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1)
)
cfprCallhomeTestAlertEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-CALLHOME-MIB", "cfprCallhomeTestAlertInstanceId"),
)
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertEntry.setDescription("Entry for the cfprCallhomeTestAlertTable table.")
_CfprCallhomeTestAlertInstanceId_Type = CfprManagedObjectId
_CfprCallhomeTestAlertInstanceId_Object = MibTableColumn
cfprCallhomeTestAlertInstanceId = _CfprCallhomeTestAlertInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 1),
    _CfprCallhomeTestAlertInstanceId_Type()
)
cfprCallhomeTestAlertInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertInstanceId.setDescription("Instance identifier of the managed object.")
_CfprCallhomeTestAlertDn_Type = CfprManagedObjectDn
_CfprCallhomeTestAlertDn_Object = MibTableColumn
cfprCallhomeTestAlertDn = _CfprCallhomeTestAlertDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 2),
    _CfprCallhomeTestAlertDn_Type()
)
cfprCallhomeTestAlertDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertDn.setDescription("Cisco Firepower callhome:TestAlert:dn managed object property")
_CfprCallhomeTestAlertRn_Type = SnmpAdminString
_CfprCallhomeTestAlertRn_Object = MibTableColumn
cfprCallhomeTestAlertRn = _CfprCallhomeTestAlertRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 3),
    _CfprCallhomeTestAlertRn_Type()
)
cfprCallhomeTestAlertRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertRn.setDescription("Cisco Firepower callhome:TestAlert:rn managed object property")
_CfprCallhomeTestAlertDescription_Type = SnmpAdminString
_CfprCallhomeTestAlertDescription_Object = MibTableColumn
cfprCallhomeTestAlertDescription = _CfprCallhomeTestAlertDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 4),
    _CfprCallhomeTestAlertDescription_Type()
)
cfprCallhomeTestAlertDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertDescription.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertDescription.setDescription("Cisco Firepower callhome:TestAlert:description managed object property")
_CfprCallhomeTestAlertGroup_Type = CfprCallhomeAlertGroup
_CfprCallhomeTestAlertGroup_Object = MibTableColumn
cfprCallhomeTestAlertGroup = _CfprCallhomeTestAlertGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 5),
    _CfprCallhomeTestAlertGroup_Type()
)
cfprCallhomeTestAlertGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertGroup.setDescription("Cisco Firepower callhome:TestAlert:group managed object property")
_CfprCallhomeTestAlertLevel_Type = CfprCallhomeAlertLevel
_CfprCallhomeTestAlertLevel_Object = MibTableColumn
cfprCallhomeTestAlertLevel = _CfprCallhomeTestAlertLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 6),
    _CfprCallhomeTestAlertLevel_Type()
)
cfprCallhomeTestAlertLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertLevel.setDescription("Cisco Firepower callhome:TestAlert:level managed object property")
_CfprCallhomeTestAlertMessageSubtype_Type = CfprCallhomeAlertMessageSubtype
_CfprCallhomeTestAlertMessageSubtype_Object = MibTableColumn
cfprCallhomeTestAlertMessageSubtype = _CfprCallhomeTestAlertMessageSubtype_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 7),
    _CfprCallhomeTestAlertMessageSubtype_Type()
)
cfprCallhomeTestAlertMessageSubtype.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertMessageSubtype.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertMessageSubtype.setDescription("Cisco Firepower callhome:TestAlert:messageSubtype managed object property")
_CfprCallhomeTestAlertMessageType_Type = CfprCallhomeAlertMessageType
_CfprCallhomeTestAlertMessageType_Object = MibTableColumn
cfprCallhomeTestAlertMessageType = _CfprCallhomeTestAlertMessageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 8),
    _CfprCallhomeTestAlertMessageType_Type()
)
cfprCallhomeTestAlertMessageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertMessageType.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertMessageType.setDescription("Cisco Firepower callhome:TestAlert:messageType managed object property")
_CfprCallhomeTestAlertSendNow_Type = TruthValue
_CfprCallhomeTestAlertSendNow_Object = MibTableColumn
cfprCallhomeTestAlertSendNow = _CfprCallhomeTestAlertSendNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 7, 13, 1, 9),
    _CfprCallhomeTestAlertSendNow_Type()
)
cfprCallhomeTestAlertSendNow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertSendNow.setStatus("current")
if mibBuilder.loadTexts:
    cfprCallhomeTestAlertSendNow.setDescription("Cisco Firepower callhome:TestAlert:sendNow managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-CALLHOME-MIB",
    **{"cfprCallhomeObjects": cfprCallhomeObjects,
       "cfprCallhomeAnonymousReportingTable": cfprCallhomeAnonymousReportingTable,
       "cfprCallhomeAnonymousReportingEntry": cfprCallhomeAnonymousReportingEntry,
       "cfprCallhomeAnonymousReportingInstanceId": cfprCallhomeAnonymousReportingInstanceId,
       "cfprCallhomeAnonymousReportingDn": cfprCallhomeAnonymousReportingDn,
       "cfprCallhomeAnonymousReportingRn": cfprCallhomeAnonymousReportingRn,
       "cfprCallhomeAnonymousReportingAdminState": cfprCallhomeAnonymousReportingAdminState,
       "cfprCallhomeAnonymousReportingCount": cfprCallhomeAnonymousReportingCount,
       "cfprCallhomeAnonymousReportingSleepInterval": cfprCallhomeAnonymousReportingSleepInterval,
       "cfprCallhomeAnonymousReportingUserAcknowledged": cfprCallhomeAnonymousReportingUserAcknowledged,
       "cfprCallhomeDestTable": cfprCallhomeDestTable,
       "cfprCallhomeDestEntry": cfprCallhomeDestEntry,
       "cfprCallhomeDestInstanceId": cfprCallhomeDestInstanceId,
       "cfprCallhomeDestDn": cfprCallhomeDestDn,
       "cfprCallhomeDestRn": cfprCallhomeDestRn,
       "cfprCallhomeDestAddress": cfprCallhomeDestAddress,
       "cfprCallhomeDestName": cfprCallhomeDestName,
       "cfprCallhomeDestProtocol": cfprCallhomeDestProtocol,
       "cfprCallhomeEpTable": cfprCallhomeEpTable,
       "cfprCallhomeEpEntry": cfprCallhomeEpEntry,
       "cfprCallhomeEpInstanceId": cfprCallhomeEpInstanceId,
       "cfprCallhomeEpDn": cfprCallhomeEpDn,
       "cfprCallhomeEpRn": cfprCallhomeEpRn,
       "cfprCallhomeEpAdminState": cfprCallhomeEpAdminState,
       "cfprCallhomeEpAlertThrottlingAdminState": cfprCallhomeEpAlertThrottlingAdminState,
       "cfprCallhomeEpConfigState": cfprCallhomeEpConfigState,
       "cfprCallhomeEpDescr": cfprCallhomeEpDescr,
       "cfprCallhomeEpFsmDescr": cfprCallhomeEpFsmDescr,
       "cfprCallhomeEpFsmPrev": cfprCallhomeEpFsmPrev,
       "cfprCallhomeEpFsmProgr": cfprCallhomeEpFsmProgr,
       "cfprCallhomeEpFsmRmtInvErrCode": cfprCallhomeEpFsmRmtInvErrCode,
       "cfprCallhomeEpFsmRmtInvErrDescr": cfprCallhomeEpFsmRmtInvErrDescr,
       "cfprCallhomeEpFsmRmtInvRslt": cfprCallhomeEpFsmRmtInvRslt,
       "cfprCallhomeEpFsmStageDescr": cfprCallhomeEpFsmStageDescr,
       "cfprCallhomeEpFsmStamp": cfprCallhomeEpFsmStamp,
       "cfprCallhomeEpFsmStatus": cfprCallhomeEpFsmStatus,
       "cfprCallhomeEpFsmTry": cfprCallhomeEpFsmTry,
       "cfprCallhomeEpIntId": cfprCallhomeEpIntId,
       "cfprCallhomeEpName": cfprCallhomeEpName,
       "cfprCallhomeEpPolicyLevel": cfprCallhomeEpPolicyLevel,
       "cfprCallhomeEpPolicyOwner": cfprCallhomeEpPolicyOwner,
       "cfprCallhomeEpFsmTable": cfprCallhomeEpFsmTable,
       "cfprCallhomeEpFsmEntry": cfprCallhomeEpFsmEntry,
       "cfprCallhomeEpFsmInstanceId": cfprCallhomeEpFsmInstanceId,
       "cfprCallhomeEpFsmDn": cfprCallhomeEpFsmDn,
       "cfprCallhomeEpFsmRn": cfprCallhomeEpFsmRn,
       "cfprCallhomeEpFsmCompletionTime": cfprCallhomeEpFsmCompletionTime,
       "cfprCallhomeEpFsmCurrentFsm": cfprCallhomeEpFsmCurrentFsm,
       "cfprCallhomeEpFsmDescrData": cfprCallhomeEpFsmDescrData,
       "cfprCallhomeEpFsmFsmStatus": cfprCallhomeEpFsmFsmStatus,
       "cfprCallhomeEpFsmProgress": cfprCallhomeEpFsmProgress,
       "cfprCallhomeEpFsmRmtErrCode": cfprCallhomeEpFsmRmtErrCode,
       "cfprCallhomeEpFsmRmtErrDescr": cfprCallhomeEpFsmRmtErrDescr,
       "cfprCallhomeEpFsmRmtRslt": cfprCallhomeEpFsmRmtRslt,
       "cfprCallhomeEpFsmStageTable": cfprCallhomeEpFsmStageTable,
       "cfprCallhomeEpFsmStageEntry": cfprCallhomeEpFsmStageEntry,
       "cfprCallhomeEpFsmStageInstanceId": cfprCallhomeEpFsmStageInstanceId,
       "cfprCallhomeEpFsmStageDn": cfprCallhomeEpFsmStageDn,
       "cfprCallhomeEpFsmStageRn": cfprCallhomeEpFsmStageRn,
       "cfprCallhomeEpFsmStageDescrData": cfprCallhomeEpFsmStageDescrData,
       "cfprCallhomeEpFsmStageLastUpdateTime": cfprCallhomeEpFsmStageLastUpdateTime,
       "cfprCallhomeEpFsmStageName": cfprCallhomeEpFsmStageName,
       "cfprCallhomeEpFsmStageOrder": cfprCallhomeEpFsmStageOrder,
       "cfprCallhomeEpFsmStageRetry": cfprCallhomeEpFsmStageRetry,
       "cfprCallhomeEpFsmStageStageStatus": cfprCallhomeEpFsmStageStageStatus,
       "cfprCallhomeEpFsmTaskTable": cfprCallhomeEpFsmTaskTable,
       "cfprCallhomeEpFsmTaskEntry": cfprCallhomeEpFsmTaskEntry,
       "cfprCallhomeEpFsmTaskInstanceId": cfprCallhomeEpFsmTaskInstanceId,
       "cfprCallhomeEpFsmTaskDn": cfprCallhomeEpFsmTaskDn,
       "cfprCallhomeEpFsmTaskRn": cfprCallhomeEpFsmTaskRn,
       "cfprCallhomeEpFsmTaskCompletion": cfprCallhomeEpFsmTaskCompletion,
       "cfprCallhomeEpFsmTaskFlags": cfprCallhomeEpFsmTaskFlags,
       "cfprCallhomeEpFsmTaskItem": cfprCallhomeEpFsmTaskItem,
       "cfprCallhomeEpFsmTaskSeqId": cfprCallhomeEpFsmTaskSeqId,
       "cfprCallhomeHttpProxyTable": cfprCallhomeHttpProxyTable,
       "cfprCallhomeHttpProxyEntry": cfprCallhomeHttpProxyEntry,
       "cfprCallhomeHttpProxyInstanceId": cfprCallhomeHttpProxyInstanceId,
       "cfprCallhomeHttpProxyDn": cfprCallhomeHttpProxyDn,
       "cfprCallhomeHttpProxyRn": cfprCallhomeHttpProxyRn,
       "cfprCallhomeHttpProxyProxyServerEnable": cfprCallhomeHttpProxyProxyServerEnable,
       "cfprCallhomeHttpProxyProxyServerPort": cfprCallhomeHttpProxyProxyServerPort,
       "cfprCallhomeHttpProxyProxyServerUrl": cfprCallhomeHttpProxyProxyServerUrl,
       "cfprCallhomePeriodicSystemInventoryTable": cfprCallhomePeriodicSystemInventoryTable,
       "cfprCallhomePeriodicSystemInventoryEntry": cfprCallhomePeriodicSystemInventoryEntry,
       "cfprCallhomePeriodicSystemInventoryInstanceId": cfprCallhomePeriodicSystemInventoryInstanceId,
       "cfprCallhomePeriodicSystemInventoryDn": cfprCallhomePeriodicSystemInventoryDn,
       "cfprCallhomePeriodicSystemInventoryRn": cfprCallhomePeriodicSystemInventoryRn,
       "cfprCallhomePeriodicSystemInventoryAdminState": cfprCallhomePeriodicSystemInventoryAdminState,
       "cfprCallhomePeriodicSystemInventoryIntervalDays": cfprCallhomePeriodicSystemInventoryIntervalDays,
       "cfprCallhomePeriodicSystemInventoryLastDeadline": cfprCallhomePeriodicSystemInventoryLastDeadline,
       "cfprCallhomePeriodicSystemInventoryMaximumRetryCount": cfprCallhomePeriodicSystemInventoryMaximumRetryCount,
       "cfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds": cfprCallhomePeriodicSystemInventoryMinimumSendNowIntervalSeconds,
       "cfprCallhomePeriodicSystemInventoryNextDeadline": cfprCallhomePeriodicSystemInventoryNextDeadline,
       "cfprCallhomePeriodicSystemInventoryPollIntervalSeconds": cfprCallhomePeriodicSystemInventoryPollIntervalSeconds,
       "cfprCallhomePeriodicSystemInventoryRetryCount": cfprCallhomePeriodicSystemInventoryRetryCount,
       "cfprCallhomePeriodicSystemInventoryRetryDelayMinutes": cfprCallhomePeriodicSystemInventoryRetryDelayMinutes,
       "cfprCallhomePeriodicSystemInventorySendNow": cfprCallhomePeriodicSystemInventorySendNow,
       "cfprCallhomePeriodicSystemInventoryTimeOfDayHour": cfprCallhomePeriodicSystemInventoryTimeOfDayHour,
       "cfprCallhomePeriodicSystemInventoryTimeOfDayMinute": cfprCallhomePeriodicSystemInventoryTimeOfDayMinute,
       "cfprCallhomePeriodicSystemInventoryTimeOfLastAttempt": cfprCallhomePeriodicSystemInventoryTimeOfLastAttempt,
       "cfprCallhomePeriodicSystemInventoryTimeOfLastSuccess": cfprCallhomePeriodicSystemInventoryTimeOfLastSuccess,
       "cfprCallhomePolicyTable": cfprCallhomePolicyTable,
       "cfprCallhomePolicyEntry": cfprCallhomePolicyEntry,
       "cfprCallhomePolicyInstanceId": cfprCallhomePolicyInstanceId,
       "cfprCallhomePolicyDn": cfprCallhomePolicyDn,
       "cfprCallhomePolicyRn": cfprCallhomePolicyRn,
       "cfprCallhomePolicyAdminState": cfprCallhomePolicyAdminState,
       "cfprCallhomePolicyCause": cfprCallhomePolicyCause,
       "cfprCallhomePolicyDescr": cfprCallhomePolicyDescr,
       "cfprCallhomePolicyName": cfprCallhomePolicyName,
       "cfprCallhomeProfileTable": cfprCallhomeProfileTable,
       "cfprCallhomeProfileEntry": cfprCallhomeProfileEntry,
       "cfprCallhomeProfileInstanceId": cfprCallhomeProfileInstanceId,
       "cfprCallhomeProfileDn": cfprCallhomeProfileDn,
       "cfprCallhomeProfileRn": cfprCallhomeProfileRn,
       "cfprCallhomeProfileAlertGroups": cfprCallhomeProfileAlertGroups,
       "cfprCallhomeProfileDescr": cfprCallhomeProfileDescr,
       "cfprCallhomeProfileFormat": cfprCallhomeProfileFormat,
       "cfprCallhomeProfileLevel": cfprCallhomeProfileLevel,
       "cfprCallhomeProfileMaxSize": cfprCallhomeProfileMaxSize,
       "cfprCallhomeProfileName": cfprCallhomeProfileName,
       "cfprCallhomeProfileReporting": cfprCallhomeProfileReporting,
       "cfprCallhomeSmtpTable": cfprCallhomeSmtpTable,
       "cfprCallhomeSmtpEntry": cfprCallhomeSmtpEntry,
       "cfprCallhomeSmtpInstanceId": cfprCallhomeSmtpInstanceId,
       "cfprCallhomeSmtpDn": cfprCallhomeSmtpDn,
       "cfprCallhomeSmtpRn": cfprCallhomeSmtpRn,
       "cfprCallhomeSmtpHost": cfprCallhomeSmtpHost,
       "cfprCallhomeSmtpPort": cfprCallhomeSmtpPort,
       "cfprCallhomeSourceTable": cfprCallhomeSourceTable,
       "cfprCallhomeSourceEntry": cfprCallhomeSourceEntry,
       "cfprCallhomeSourceInstanceId": cfprCallhomeSourceInstanceId,
       "cfprCallhomeSourceDn": cfprCallhomeSourceDn,
       "cfprCallhomeSourceRn": cfprCallhomeSourceRn,
       "cfprCallhomeSourceAddr": cfprCallhomeSourceAddr,
       "cfprCallhomeSourceContact": cfprCallhomeSourceContact,
       "cfprCallhomeSourceContract": cfprCallhomeSourceContract,
       "cfprCallhomeSourceCustomer": cfprCallhomeSourceCustomer,
       "cfprCallhomeSourceEmail": cfprCallhomeSourceEmail,
       "cfprCallhomeSourceFrom": cfprCallhomeSourceFrom,
       "cfprCallhomeSourcePhone": cfprCallhomeSourcePhone,
       "cfprCallhomeSourceReplyTo": cfprCallhomeSourceReplyTo,
       "cfprCallhomeSourceSite": cfprCallhomeSourceSite,
       "cfprCallhomeSourceUrgency": cfprCallhomeSourceUrgency,
       "cfprCallhomeTestAlertTable": cfprCallhomeTestAlertTable,
       "cfprCallhomeTestAlertEntry": cfprCallhomeTestAlertEntry,
       "cfprCallhomeTestAlertInstanceId": cfprCallhomeTestAlertInstanceId,
       "cfprCallhomeTestAlertDn": cfprCallhomeTestAlertDn,
       "cfprCallhomeTestAlertRn": cfprCallhomeTestAlertRn,
       "cfprCallhomeTestAlertDescription": cfprCallhomeTestAlertDescription,
       "cfprCallhomeTestAlertGroup": cfprCallhomeTestAlertGroup,
       "cfprCallhomeTestAlertLevel": cfprCallhomeTestAlertLevel,
       "cfprCallhomeTestAlertMessageSubtype": cfprCallhomeTestAlertMessageSubtype,
       "cfprCallhomeTestAlertMessageType": cfprCallhomeTestAlertMessageType,
       "cfprCallhomeTestAlertSendNow": cfprCallhomeTestAlertSendNow}
)
