# SNMP MIB module (CISCO-FIREPOWER-AP-COMM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-COMM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:19:36 2026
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

(CfprApAaaConfigState,
 CfprApCommAdminState,
 CfprApCommChannel,
 CfprApCommCipherSuiteMode,
 CfprApCommDnsProviderAdminState,
 CfprApCommNtpProviderAdminState,
 CfprApCommProtocol,
 CfprApCommShellProto,
 CfprApCommSnmpAuth,
 CfprApCommSnmpConfigState,
 CfprApCommSnmpNotificationType,
 CfprApCommSnmpProto,
 CfprApCommSnmpV3Privilege,
 CfprApCommSnmpVersion,
 CfprApCommSshAdminState,
 CfprApCommSvcEpFsmCurrentFsm,
 CfprApCommSvcEpFsmStageName,
 CfprApCommSvcEpFsmTaskFlags,
 CfprApCommSvcEpFsmTaskItem,
 CfprApCommSyslogAdminState,
 CfprApCommSyslogClientEnum,
 CfprApCommSyslogFileSize,
 CfprApCommSyslogForwardingFacility,
 CfprApCommSyslogProto,
 CfprApCommSyslogRestrictedSeverity,
 CfprApCommSyslogSeverity,
 CfprApCommSyslogSourceAudits,
 CfprApCommSyslogSourceEvents,
 CfprApCommSyslogSourceFaults,
 CfprApCommTimeZoneConfigState,
 CfprApCommWebProto,
 CfprApConditionRemoteInvRslt,
 CfprApFsmCompletion,
 CfprApFsmFsmStageStatus,
 CfprApPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApAaaConfigState",
    "CfprApCommAdminState",
    "CfprApCommChannel",
    "CfprApCommCipherSuiteMode",
    "CfprApCommDnsProviderAdminState",
    "CfprApCommNtpProviderAdminState",
    "CfprApCommProtocol",
    "CfprApCommShellProto",
    "CfprApCommSnmpAuth",
    "CfprApCommSnmpConfigState",
    "CfprApCommSnmpNotificationType",
    "CfprApCommSnmpProto",
    "CfprApCommSnmpV3Privilege",
    "CfprApCommSnmpVersion",
    "CfprApCommSshAdminState",
    "CfprApCommSvcEpFsmCurrentFsm",
    "CfprApCommSvcEpFsmStageName",
    "CfprApCommSvcEpFsmTaskFlags",
    "CfprApCommSvcEpFsmTaskItem",
    "CfprApCommSyslogAdminState",
    "CfprApCommSyslogClientEnum",
    "CfprApCommSyslogFileSize",
    "CfprApCommSyslogForwardingFacility",
    "CfprApCommSyslogProto",
    "CfprApCommSyslogRestrictedSeverity",
    "CfprApCommSyslogSeverity",
    "CfprApCommSyslogSourceAudits",
    "CfprApCommSyslogSourceEvents",
    "CfprApCommSyslogSourceFaults",
    "CfprApCommTimeZoneConfigState",
    "CfprApCommWebProto",
    "CfprApConditionRemoteInvRslt",
    "CfprApFsmCompletion",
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

cfprApCommObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11)
)
if mibBuilder.loadTexts:
    cfprApCommObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApCommObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApCommObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApCommObjects.setDescription("MIB representation of the Cisco Firepower COMM management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApCommDateTimeTable_Object = MibTable
cfprApCommDateTimeTable = _CfprApCommDateTimeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1)
)
if mibBuilder.loadTexts:
    cfprApCommDateTimeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeTable.setDescription("Cisco Firepower comm:DateTime managed object table")
_CfprApCommDateTimeEntry_Object = MibTableRow
cfprApCommDateTimeEntry = _CfprApCommDateTimeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1)
)
cfprApCommDateTimeEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommDateTimeInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommDateTimeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeEntry.setDescription("Entry for the cfprApCommDateTimeTable table.")
_CfprApCommDateTimeInstanceId_Type = CfprApManagedObjectId
_CfprApCommDateTimeInstanceId_Object = MibTableColumn
cfprApCommDateTimeInstanceId = _CfprApCommDateTimeInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 1),
    _CfprApCommDateTimeInstanceId_Type()
)
cfprApCommDateTimeInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommDateTimeInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommDateTimeDn_Type = CfprApManagedObjectDn
_CfprApCommDateTimeDn_Object = MibTableColumn
cfprApCommDateTimeDn = _CfprApCommDateTimeDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 2),
    _CfprApCommDateTimeDn_Type()
)
cfprApCommDateTimeDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeDn.setDescription("Cisco Firepower comm:DateTime:dn managed object property")
_CfprApCommDateTimeRn_Type = SnmpAdminString
_CfprApCommDateTimeRn_Object = MibTableColumn
cfprApCommDateTimeRn = _CfprApCommDateTimeRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 3),
    _CfprApCommDateTimeRn_Type()
)
cfprApCommDateTimeRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeRn.setDescription("Cisco Firepower comm:DateTime:rn managed object property")
_CfprApCommDateTimeAdminState_Type = CfprApCommAdminState
_CfprApCommDateTimeAdminState_Object = MibTableColumn
cfprApCommDateTimeAdminState = _CfprApCommDateTimeAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 4),
    _CfprApCommDateTimeAdminState_Type()
)
cfprApCommDateTimeAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeAdminState.setDescription("Cisco Firepower comm:DateTime:adminState managed object property")
_CfprApCommDateTimeConfigState_Type = CfprApCommTimeZoneConfigState
_CfprApCommDateTimeConfigState_Object = MibTableColumn
cfprApCommDateTimeConfigState = _CfprApCommDateTimeConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 5),
    _CfprApCommDateTimeConfigState_Type()
)
cfprApCommDateTimeConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeConfigState.setDescription("Cisco Firepower comm:DateTime:configState managed object property")
_CfprApCommDateTimeDate_Type = DateAndTime
_CfprApCommDateTimeDate_Object = MibTableColumn
cfprApCommDateTimeDate = _CfprApCommDateTimeDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 6),
    _CfprApCommDateTimeDate_Type()
)
cfprApCommDateTimeDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeDate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeDate.setDescription("Cisco Firepower comm:DateTime:date managed object property")
_CfprApCommDateTimeDescr_Type = SnmpAdminString
_CfprApCommDateTimeDescr_Object = MibTableColumn
cfprApCommDateTimeDescr = _CfprApCommDateTimeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 7),
    _CfprApCommDateTimeDescr_Type()
)
cfprApCommDateTimeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeDescr.setDescription("Cisco Firepower comm:DateTime:descr managed object property")
_CfprApCommDateTimeIntId_Type = SnmpAdminString
_CfprApCommDateTimeIntId_Object = MibTableColumn
cfprApCommDateTimeIntId = _CfprApCommDateTimeIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 8),
    _CfprApCommDateTimeIntId_Type()
)
cfprApCommDateTimeIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeIntId.setDescription("Cisco Firepower comm:DateTime:intId managed object property")
_CfprApCommDateTimeName_Type = SnmpAdminString
_CfprApCommDateTimeName_Object = MibTableColumn
cfprApCommDateTimeName = _CfprApCommDateTimeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 9),
    _CfprApCommDateTimeName_Type()
)
cfprApCommDateTimeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeName.setDescription("Cisco Firepower comm:DateTime:name managed object property")
_CfprApCommDateTimeOperPort_Type = Gauge32
_CfprApCommDateTimeOperPort_Object = MibTableColumn
cfprApCommDateTimeOperPort = _CfprApCommDateTimeOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 10),
    _CfprApCommDateTimeOperPort_Type()
)
cfprApCommDateTimeOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeOperPort.setDescription("Cisco Firepower comm:DateTime:operPort managed object property")
_CfprApCommDateTimeOperTimezone_Type = SnmpAdminString
_CfprApCommDateTimeOperTimezone_Object = MibTableColumn
cfprApCommDateTimeOperTimezone = _CfprApCommDateTimeOperTimezone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 11),
    _CfprApCommDateTimeOperTimezone_Type()
)
cfprApCommDateTimeOperTimezone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeOperTimezone.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeOperTimezone.setDescription("Cisco Firepower comm:DateTime:operTimezone managed object property")
_CfprApCommDateTimePolicyLevel_Type = Gauge32
_CfprApCommDateTimePolicyLevel_Object = MibTableColumn
cfprApCommDateTimePolicyLevel = _CfprApCommDateTimePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 12),
    _CfprApCommDateTimePolicyLevel_Type()
)
cfprApCommDateTimePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimePolicyLevel.setDescription("Cisco Firepower comm:DateTime:policyLevel managed object property")
_CfprApCommDateTimePolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommDateTimePolicyOwner_Object = MibTableColumn
cfprApCommDateTimePolicyOwner = _CfprApCommDateTimePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 13),
    _CfprApCommDateTimePolicyOwner_Type()
)
cfprApCommDateTimePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimePolicyOwner.setDescription("Cisco Firepower comm:DateTime:policyOwner managed object property")
_CfprApCommDateTimePort_Type = Gauge32
_CfprApCommDateTimePort_Object = MibTableColumn
cfprApCommDateTimePort = _CfprApCommDateTimePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 14),
    _CfprApCommDateTimePort_Type()
)
cfprApCommDateTimePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimePort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimePort.setDescription("Cisco Firepower comm:DateTime:port managed object property")
_CfprApCommDateTimeProto_Type = CfprApCommProtocol
_CfprApCommDateTimeProto_Object = MibTableColumn
cfprApCommDateTimeProto = _CfprApCommDateTimeProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 15),
    _CfprApCommDateTimeProto_Type()
)
cfprApCommDateTimeProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeProto.setDescription("Cisco Firepower comm:DateTime:proto managed object property")
_CfprApCommDateTimeTimezone_Type = SnmpAdminString
_CfprApCommDateTimeTimezone_Object = MibTableColumn
cfprApCommDateTimeTimezone = _CfprApCommDateTimeTimezone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 1, 1, 16),
    _CfprApCommDateTimeTimezone_Type()
)
cfprApCommDateTimeTimezone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDateTimeTimezone.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDateTimeTimezone.setDescription("Cisco Firepower comm:DateTime:timezone managed object property")
_CfprApCommDnsTable_Object = MibTable
cfprApCommDnsTable = _CfprApCommDnsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2)
)
if mibBuilder.loadTexts:
    cfprApCommDnsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsTable.setDescription("Cisco Firepower comm:Dns managed object table")
_CfprApCommDnsEntry_Object = MibTableRow
cfprApCommDnsEntry = _CfprApCommDnsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1)
)
cfprApCommDnsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommDnsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommDnsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsEntry.setDescription("Entry for the cfprApCommDnsTable table.")
_CfprApCommDnsInstanceId_Type = CfprApManagedObjectId
_CfprApCommDnsInstanceId_Object = MibTableColumn
cfprApCommDnsInstanceId = _CfprApCommDnsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 1),
    _CfprApCommDnsInstanceId_Type()
)
cfprApCommDnsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommDnsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommDnsDn_Type = CfprApManagedObjectDn
_CfprApCommDnsDn_Object = MibTableColumn
cfprApCommDnsDn = _CfprApCommDnsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 2),
    _CfprApCommDnsDn_Type()
)
cfprApCommDnsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsDn.setDescription("Cisco Firepower comm:Dns:dn managed object property")
_CfprApCommDnsRn_Type = SnmpAdminString
_CfprApCommDnsRn_Object = MibTableColumn
cfprApCommDnsRn = _CfprApCommDnsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 3),
    _CfprApCommDnsRn_Type()
)
cfprApCommDnsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsRn.setDescription("Cisco Firepower comm:Dns:rn managed object property")
_CfprApCommDnsAdminState_Type = CfprApCommAdminState
_CfprApCommDnsAdminState_Object = MibTableColumn
cfprApCommDnsAdminState = _CfprApCommDnsAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 4),
    _CfprApCommDnsAdminState_Type()
)
cfprApCommDnsAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsAdminState.setDescription("Cisco Firepower comm:Dns:adminState managed object property")
_CfprApCommDnsDescr_Type = SnmpAdminString
_CfprApCommDnsDescr_Object = MibTableColumn
cfprApCommDnsDescr = _CfprApCommDnsDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 5),
    _CfprApCommDnsDescr_Type()
)
cfprApCommDnsDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsDescr.setDescription("Cisco Firepower comm:Dns:descr managed object property")
_CfprApCommDnsDomain_Type = SnmpAdminString
_CfprApCommDnsDomain_Object = MibTableColumn
cfprApCommDnsDomain = _CfprApCommDnsDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 6),
    _CfprApCommDnsDomain_Type()
)
cfprApCommDnsDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsDomain.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsDomain.setDescription("Cisco Firepower comm:Dns:domain managed object property")
_CfprApCommDnsIntId_Type = SnmpAdminString
_CfprApCommDnsIntId_Object = MibTableColumn
cfprApCommDnsIntId = _CfprApCommDnsIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 7),
    _CfprApCommDnsIntId_Type()
)
cfprApCommDnsIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsIntId.setDescription("Cisco Firepower comm:Dns:intId managed object property")
_CfprApCommDnsName_Type = SnmpAdminString
_CfprApCommDnsName_Object = MibTableColumn
cfprApCommDnsName = _CfprApCommDnsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 8),
    _CfprApCommDnsName_Type()
)
cfprApCommDnsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsName.setDescription("Cisco Firepower comm:Dns:name managed object property")
_CfprApCommDnsOperPort_Type = Gauge32
_CfprApCommDnsOperPort_Object = MibTableColumn
cfprApCommDnsOperPort = _CfprApCommDnsOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 9),
    _CfprApCommDnsOperPort_Type()
)
cfprApCommDnsOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsOperPort.setDescription("Cisco Firepower comm:Dns:operPort managed object property")
_CfprApCommDnsPolicyLevel_Type = Gauge32
_CfprApCommDnsPolicyLevel_Object = MibTableColumn
cfprApCommDnsPolicyLevel = _CfprApCommDnsPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 10),
    _CfprApCommDnsPolicyLevel_Type()
)
cfprApCommDnsPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsPolicyLevel.setDescription("Cisco Firepower comm:Dns:policyLevel managed object property")
_CfprApCommDnsPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommDnsPolicyOwner_Object = MibTableColumn
cfprApCommDnsPolicyOwner = _CfprApCommDnsPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 11),
    _CfprApCommDnsPolicyOwner_Type()
)
cfprApCommDnsPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsPolicyOwner.setDescription("Cisco Firepower comm:Dns:policyOwner managed object property")
_CfprApCommDnsPort_Type = Gauge32
_CfprApCommDnsPort_Object = MibTableColumn
cfprApCommDnsPort = _CfprApCommDnsPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 12),
    _CfprApCommDnsPort_Type()
)
cfprApCommDnsPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsPort.setDescription("Cisco Firepower comm:Dns:port managed object property")
_CfprApCommDnsProto_Type = CfprApCommProtocol
_CfprApCommDnsProto_Object = MibTableColumn
cfprApCommDnsProto = _CfprApCommDnsProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 2, 1, 13),
    _CfprApCommDnsProto_Type()
)
cfprApCommDnsProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProto.setDescription("Cisco Firepower comm:Dns:proto managed object property")
_CfprApCommDnsProviderTable_Object = MibTable
cfprApCommDnsProviderTable = _CfprApCommDnsProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3)
)
if mibBuilder.loadTexts:
    cfprApCommDnsProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderTable.setDescription("Cisco Firepower comm:DnsProvider managed object table")
_CfprApCommDnsProviderEntry_Object = MibTableRow
cfprApCommDnsProviderEntry = _CfprApCommDnsProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1)
)
cfprApCommDnsProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommDnsProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommDnsProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderEntry.setDescription("Entry for the cfprApCommDnsProviderTable table.")
_CfprApCommDnsProviderInstanceId_Type = CfprApManagedObjectId
_CfprApCommDnsProviderInstanceId_Object = MibTableColumn
cfprApCommDnsProviderInstanceId = _CfprApCommDnsProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1, 1),
    _CfprApCommDnsProviderInstanceId_Type()
)
cfprApCommDnsProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommDnsProviderDn_Type = CfprApManagedObjectDn
_CfprApCommDnsProviderDn_Object = MibTableColumn
cfprApCommDnsProviderDn = _CfprApCommDnsProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1, 2),
    _CfprApCommDnsProviderDn_Type()
)
cfprApCommDnsProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderDn.setDescription("Cisco Firepower comm:DnsProvider:dn managed object property")
_CfprApCommDnsProviderRn_Type = SnmpAdminString
_CfprApCommDnsProviderRn_Object = MibTableColumn
cfprApCommDnsProviderRn = _CfprApCommDnsProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1, 3),
    _CfprApCommDnsProviderRn_Type()
)
cfprApCommDnsProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderRn.setDescription("Cisco Firepower comm:DnsProvider:rn managed object property")
_CfprApCommDnsProviderAdminState_Type = CfprApCommDnsProviderAdminState
_CfprApCommDnsProviderAdminState_Object = MibTableColumn
cfprApCommDnsProviderAdminState = _CfprApCommDnsProviderAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1, 4),
    _CfprApCommDnsProviderAdminState_Type()
)
cfprApCommDnsProviderAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderAdminState.setDescription("Cisco Firepower comm:DnsProvider:adminState managed object property")
_CfprApCommDnsProviderDescr_Type = SnmpAdminString
_CfprApCommDnsProviderDescr_Object = MibTableColumn
cfprApCommDnsProviderDescr = _CfprApCommDnsProviderDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1, 5),
    _CfprApCommDnsProviderDescr_Type()
)
cfprApCommDnsProviderDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderDescr.setDescription("Cisco Firepower comm:DnsProvider:descr managed object property")
_CfprApCommDnsProviderHostname_Type = SnmpAdminString
_CfprApCommDnsProviderHostname_Object = MibTableColumn
cfprApCommDnsProviderHostname = _CfprApCommDnsProviderHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1, 6),
    _CfprApCommDnsProviderHostname_Type()
)
cfprApCommDnsProviderHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderHostname.setDescription("Cisco Firepower comm:DnsProvider:hostname managed object property")
_CfprApCommDnsProviderName_Type = SnmpAdminString
_CfprApCommDnsProviderName_Object = MibTableColumn
cfprApCommDnsProviderName = _CfprApCommDnsProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 3, 1, 7),
    _CfprApCommDnsProviderName_Type()
)
cfprApCommDnsProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommDnsProviderName.setDescription("Cisco Firepower comm:DnsProvider:name managed object property")
_CfprApCommEvtChannelTable_Object = MibTable
cfprApCommEvtChannelTable = _CfprApCommEvtChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4)
)
if mibBuilder.loadTexts:
    cfprApCommEvtChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelTable.setDescription("Cisco Firepower comm:EvtChannel managed object table")
_CfprApCommEvtChannelEntry_Object = MibTableRow
cfprApCommEvtChannelEntry = _CfprApCommEvtChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1)
)
cfprApCommEvtChannelEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommEvtChannelInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommEvtChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelEntry.setDescription("Entry for the cfprApCommEvtChannelTable table.")
_CfprApCommEvtChannelInstanceId_Type = CfprApManagedObjectId
_CfprApCommEvtChannelInstanceId_Object = MibTableColumn
cfprApCommEvtChannelInstanceId = _CfprApCommEvtChannelInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 1),
    _CfprApCommEvtChannelInstanceId_Type()
)
cfprApCommEvtChannelInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommEvtChannelDn_Type = CfprApManagedObjectDn
_CfprApCommEvtChannelDn_Object = MibTableColumn
cfprApCommEvtChannelDn = _CfprApCommEvtChannelDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 2),
    _CfprApCommEvtChannelDn_Type()
)
cfprApCommEvtChannelDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelDn.setDescription("Cisco Firepower comm:EvtChannel:dn managed object property")
_CfprApCommEvtChannelRn_Type = SnmpAdminString
_CfprApCommEvtChannelRn_Object = MibTableColumn
cfprApCommEvtChannelRn = _CfprApCommEvtChannelRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 3),
    _CfprApCommEvtChannelRn_Type()
)
cfprApCommEvtChannelRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelRn.setDescription("Cisco Firepower comm:EvtChannel:rn managed object property")
_CfprApCommEvtChannelChannelState_Type = CfprApCommChannel
_CfprApCommEvtChannelChannelState_Object = MibTableColumn
cfprApCommEvtChannelChannelState = _CfprApCommEvtChannelChannelState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 4),
    _CfprApCommEvtChannelChannelState_Type()
)
cfprApCommEvtChannelChannelState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelChannelState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelChannelState.setDescription("Cisco Firepower comm:EvtChannel:channelState managed object property")
_CfprApCommEvtChannelDescr_Type = SnmpAdminString
_CfprApCommEvtChannelDescr_Object = MibTableColumn
cfprApCommEvtChannelDescr = _CfprApCommEvtChannelDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 5),
    _CfprApCommEvtChannelDescr_Type()
)
cfprApCommEvtChannelDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelDescr.setDescription("Cisco Firepower comm:EvtChannel:descr managed object property")
_CfprApCommEvtChannelIntId_Type = SnmpAdminString
_CfprApCommEvtChannelIntId_Object = MibTableColumn
cfprApCommEvtChannelIntId = _CfprApCommEvtChannelIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 6),
    _CfprApCommEvtChannelIntId_Type()
)
cfprApCommEvtChannelIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelIntId.setDescription("Cisco Firepower comm:EvtChannel:intId managed object property")
_CfprApCommEvtChannelName_Type = SnmpAdminString
_CfprApCommEvtChannelName_Object = MibTableColumn
cfprApCommEvtChannelName = _CfprApCommEvtChannelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 7),
    _CfprApCommEvtChannelName_Type()
)
cfprApCommEvtChannelName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelName.setDescription("Cisco Firepower comm:EvtChannel:name managed object property")
_CfprApCommEvtChannelPolicyLevel_Type = Gauge32
_CfprApCommEvtChannelPolicyLevel_Object = MibTableColumn
cfprApCommEvtChannelPolicyLevel = _CfprApCommEvtChannelPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 8),
    _CfprApCommEvtChannelPolicyLevel_Type()
)
cfprApCommEvtChannelPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelPolicyLevel.setDescription("Cisco Firepower comm:EvtChannel:policyLevel managed object property")
_CfprApCommEvtChannelPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommEvtChannelPolicyOwner_Object = MibTableColumn
cfprApCommEvtChannelPolicyOwner = _CfprApCommEvtChannelPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 4, 1, 9),
    _CfprApCommEvtChannelPolicyOwner_Type()
)
cfprApCommEvtChannelPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommEvtChannelPolicyOwner.setDescription("Cisco Firepower comm:EvtChannel:policyOwner managed object property")
_CfprApCommHttpsTable_Object = MibTable
cfprApCommHttpsTable = _CfprApCommHttpsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5)
)
if mibBuilder.loadTexts:
    cfprApCommHttpsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsTable.setDescription("Cisco Firepower comm:Https managed object table")
_CfprApCommHttpsEntry_Object = MibTableRow
cfprApCommHttpsEntry = _CfprApCommHttpsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1)
)
cfprApCommHttpsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommHttpsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommHttpsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsEntry.setDescription("Entry for the cfprApCommHttpsTable table.")
_CfprApCommHttpsInstanceId_Type = CfprApManagedObjectId
_CfprApCommHttpsInstanceId_Object = MibTableColumn
cfprApCommHttpsInstanceId = _CfprApCommHttpsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 1),
    _CfprApCommHttpsInstanceId_Type()
)
cfprApCommHttpsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommHttpsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommHttpsDn_Type = CfprApManagedObjectDn
_CfprApCommHttpsDn_Object = MibTableColumn
cfprApCommHttpsDn = _CfprApCommHttpsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 2),
    _CfprApCommHttpsDn_Type()
)
cfprApCommHttpsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsDn.setDescription("Cisco Firepower comm:Https:dn managed object property")
_CfprApCommHttpsRn_Type = SnmpAdminString
_CfprApCommHttpsRn_Object = MibTableColumn
cfprApCommHttpsRn = _CfprApCommHttpsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 3),
    _CfprApCommHttpsRn_Type()
)
cfprApCommHttpsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsRn.setDescription("Cisco Firepower comm:Https:rn managed object property")
_CfprApCommHttpsAdminState_Type = CfprApCommAdminState
_CfprApCommHttpsAdminState_Object = MibTableColumn
cfprApCommHttpsAdminState = _CfprApCommHttpsAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 4),
    _CfprApCommHttpsAdminState_Type()
)
cfprApCommHttpsAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsAdminState.setDescription("Cisco Firepower comm:Https:adminState managed object property")
_CfprApCommHttpsCipherSuite_Type = SnmpAdminString
_CfprApCommHttpsCipherSuite_Object = MibTableColumn
cfprApCommHttpsCipherSuite = _CfprApCommHttpsCipherSuite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 5),
    _CfprApCommHttpsCipherSuite_Type()
)
cfprApCommHttpsCipherSuite.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsCipherSuite.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsCipherSuite.setDescription("Cisco Firepower comm:Https:cipherSuite managed object property")
_CfprApCommHttpsCipherSuiteMode_Type = CfprApCommCipherSuiteMode
_CfprApCommHttpsCipherSuiteMode_Object = MibTableColumn
cfprApCommHttpsCipherSuiteMode = _CfprApCommHttpsCipherSuiteMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 6),
    _CfprApCommHttpsCipherSuiteMode_Type()
)
cfprApCommHttpsCipherSuiteMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsCipherSuiteMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsCipherSuiteMode.setDescription("Cisco Firepower comm:Https:cipherSuiteMode managed object property")
_CfprApCommHttpsDescr_Type = SnmpAdminString
_CfprApCommHttpsDescr_Object = MibTableColumn
cfprApCommHttpsDescr = _CfprApCommHttpsDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 7),
    _CfprApCommHttpsDescr_Type()
)
cfprApCommHttpsDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsDescr.setDescription("Cisco Firepower comm:Https:descr managed object property")
_CfprApCommHttpsIntId_Type = SnmpAdminString
_CfprApCommHttpsIntId_Object = MibTableColumn
cfprApCommHttpsIntId = _CfprApCommHttpsIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 8),
    _CfprApCommHttpsIntId_Type()
)
cfprApCommHttpsIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsIntId.setDescription("Cisco Firepower comm:Https:intId managed object property")
_CfprApCommHttpsKeyRing_Type = SnmpAdminString
_CfprApCommHttpsKeyRing_Object = MibTableColumn
cfprApCommHttpsKeyRing = _CfprApCommHttpsKeyRing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 9),
    _CfprApCommHttpsKeyRing_Type()
)
cfprApCommHttpsKeyRing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsKeyRing.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsKeyRing.setDescription("Cisco Firepower comm:Https:keyRing managed object property")
_CfprApCommHttpsName_Type = SnmpAdminString
_CfprApCommHttpsName_Object = MibTableColumn
cfprApCommHttpsName = _CfprApCommHttpsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 10),
    _CfprApCommHttpsName_Type()
)
cfprApCommHttpsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsName.setDescription("Cisco Firepower comm:Https:name managed object property")
_CfprApCommHttpsOperPort_Type = Gauge32
_CfprApCommHttpsOperPort_Object = MibTableColumn
cfprApCommHttpsOperPort = _CfprApCommHttpsOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 11),
    _CfprApCommHttpsOperPort_Type()
)
cfprApCommHttpsOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsOperPort.setDescription("Cisco Firepower comm:Https:operPort managed object property")
_CfprApCommHttpsPolicyLevel_Type = Gauge32
_CfprApCommHttpsPolicyLevel_Object = MibTableColumn
cfprApCommHttpsPolicyLevel = _CfprApCommHttpsPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 12),
    _CfprApCommHttpsPolicyLevel_Type()
)
cfprApCommHttpsPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsPolicyLevel.setDescription("Cisco Firepower comm:Https:policyLevel managed object property")
_CfprApCommHttpsPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommHttpsPolicyOwner_Object = MibTableColumn
cfprApCommHttpsPolicyOwner = _CfprApCommHttpsPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 13),
    _CfprApCommHttpsPolicyOwner_Type()
)
cfprApCommHttpsPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsPolicyOwner.setDescription("Cisco Firepower comm:Https:policyOwner managed object property")
_CfprApCommHttpsPort_Type = Gauge32
_CfprApCommHttpsPort_Object = MibTableColumn
cfprApCommHttpsPort = _CfprApCommHttpsPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 14),
    _CfprApCommHttpsPort_Type()
)
cfprApCommHttpsPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsPort.setDescription("Cisco Firepower comm:Https:port managed object property")
_CfprApCommHttpsProto_Type = CfprApCommWebProto
_CfprApCommHttpsProto_Object = MibTableColumn
cfprApCommHttpsProto = _CfprApCommHttpsProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 5, 1, 15),
    _CfprApCommHttpsProto_Type()
)
cfprApCommHttpsProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommHttpsProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommHttpsProto.setDescription("Cisco Firepower comm:Https:proto managed object property")
_CfprApCommNtpProviderTable_Object = MibTable
cfprApCommNtpProviderTable = _CfprApCommNtpProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6)
)
if mibBuilder.loadTexts:
    cfprApCommNtpProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderTable.setDescription("Cisco Firepower comm:NtpProvider managed object table")
_CfprApCommNtpProviderEntry_Object = MibTableRow
cfprApCommNtpProviderEntry = _CfprApCommNtpProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1)
)
cfprApCommNtpProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommNtpProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommNtpProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderEntry.setDescription("Entry for the cfprApCommNtpProviderTable table.")
_CfprApCommNtpProviderInstanceId_Type = CfprApManagedObjectId
_CfprApCommNtpProviderInstanceId_Object = MibTableColumn
cfprApCommNtpProviderInstanceId = _CfprApCommNtpProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1, 1),
    _CfprApCommNtpProviderInstanceId_Type()
)
cfprApCommNtpProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommNtpProviderDn_Type = CfprApManagedObjectDn
_CfprApCommNtpProviderDn_Object = MibTableColumn
cfprApCommNtpProviderDn = _CfprApCommNtpProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1, 2),
    _CfprApCommNtpProviderDn_Type()
)
cfprApCommNtpProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderDn.setDescription("Cisco Firepower comm:NtpProvider:dn managed object property")
_CfprApCommNtpProviderRn_Type = SnmpAdminString
_CfprApCommNtpProviderRn_Object = MibTableColumn
cfprApCommNtpProviderRn = _CfprApCommNtpProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1, 3),
    _CfprApCommNtpProviderRn_Type()
)
cfprApCommNtpProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderRn.setDescription("Cisco Firepower comm:NtpProvider:rn managed object property")
_CfprApCommNtpProviderAdminState_Type = CfprApCommNtpProviderAdminState
_CfprApCommNtpProviderAdminState_Object = MibTableColumn
cfprApCommNtpProviderAdminState = _CfprApCommNtpProviderAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1, 4),
    _CfprApCommNtpProviderAdminState_Type()
)
cfprApCommNtpProviderAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderAdminState.setDescription("Cisco Firepower comm:NtpProvider:adminState managed object property")
_CfprApCommNtpProviderDescr_Type = SnmpAdminString
_CfprApCommNtpProviderDescr_Object = MibTableColumn
cfprApCommNtpProviderDescr = _CfprApCommNtpProviderDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1, 5),
    _CfprApCommNtpProviderDescr_Type()
)
cfprApCommNtpProviderDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderDescr.setDescription("Cisco Firepower comm:NtpProvider:descr managed object property")
_CfprApCommNtpProviderHostname_Type = SnmpAdminString
_CfprApCommNtpProviderHostname_Object = MibTableColumn
cfprApCommNtpProviderHostname = _CfprApCommNtpProviderHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1, 6),
    _CfprApCommNtpProviderHostname_Type()
)
cfprApCommNtpProviderHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderHostname.setDescription("Cisco Firepower comm:NtpProvider:hostname managed object property")
_CfprApCommNtpProviderName_Type = SnmpAdminString
_CfprApCommNtpProviderName_Object = MibTableColumn
cfprApCommNtpProviderName = _CfprApCommNtpProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 6, 1, 7),
    _CfprApCommNtpProviderName_Type()
)
cfprApCommNtpProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommNtpProviderName.setDescription("Cisco Firepower comm:NtpProvider:name managed object property")
_CfprApCommShellSvcLimitsTable_Object = MibTable
cfprApCommShellSvcLimitsTable = _CfprApCommShellSvcLimitsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7)
)
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsTable.setDescription("Cisco Firepower comm:ShellSvcLimits managed object table")
_CfprApCommShellSvcLimitsEntry_Object = MibTableRow
cfprApCommShellSvcLimitsEntry = _CfprApCommShellSvcLimitsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1)
)
cfprApCommShellSvcLimitsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommShellSvcLimitsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsEntry.setDescription("Entry for the cfprApCommShellSvcLimitsTable table.")
_CfprApCommShellSvcLimitsInstanceId_Type = CfprApManagedObjectId
_CfprApCommShellSvcLimitsInstanceId_Object = MibTableColumn
cfprApCommShellSvcLimitsInstanceId = _CfprApCommShellSvcLimitsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 1),
    _CfprApCommShellSvcLimitsInstanceId_Type()
)
cfprApCommShellSvcLimitsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommShellSvcLimitsDn_Type = CfprApManagedObjectDn
_CfprApCommShellSvcLimitsDn_Object = MibTableColumn
cfprApCommShellSvcLimitsDn = _CfprApCommShellSvcLimitsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 2),
    _CfprApCommShellSvcLimitsDn_Type()
)
cfprApCommShellSvcLimitsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsDn.setDescription("Cisco Firepower comm:ShellSvcLimits:dn managed object property")
_CfprApCommShellSvcLimitsRn_Type = SnmpAdminString
_CfprApCommShellSvcLimitsRn_Object = MibTableColumn
cfprApCommShellSvcLimitsRn = _CfprApCommShellSvcLimitsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 3),
    _CfprApCommShellSvcLimitsRn_Type()
)
cfprApCommShellSvcLimitsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsRn.setDescription("Cisco Firepower comm:ShellSvcLimits:rn managed object property")
_CfprApCommShellSvcLimitsDescr_Type = SnmpAdminString
_CfprApCommShellSvcLimitsDescr_Object = MibTableColumn
cfprApCommShellSvcLimitsDescr = _CfprApCommShellSvcLimitsDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 4),
    _CfprApCommShellSvcLimitsDescr_Type()
)
cfprApCommShellSvcLimitsDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsDescr.setDescription("Cisco Firepower comm:ShellSvcLimits:descr managed object property")
_CfprApCommShellSvcLimitsIntId_Type = SnmpAdminString
_CfprApCommShellSvcLimitsIntId_Object = MibTableColumn
cfprApCommShellSvcLimitsIntId = _CfprApCommShellSvcLimitsIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 5),
    _CfprApCommShellSvcLimitsIntId_Type()
)
cfprApCommShellSvcLimitsIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsIntId.setDescription("Cisco Firepower comm:ShellSvcLimits:intId managed object property")
_CfprApCommShellSvcLimitsName_Type = SnmpAdminString
_CfprApCommShellSvcLimitsName_Object = MibTableColumn
cfprApCommShellSvcLimitsName = _CfprApCommShellSvcLimitsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 6),
    _CfprApCommShellSvcLimitsName_Type()
)
cfprApCommShellSvcLimitsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsName.setDescription("Cisco Firepower comm:ShellSvcLimits:name managed object property")
_CfprApCommShellSvcLimitsPolicyLevel_Type = Gauge32
_CfprApCommShellSvcLimitsPolicyLevel_Object = MibTableColumn
cfprApCommShellSvcLimitsPolicyLevel = _CfprApCommShellSvcLimitsPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 7),
    _CfprApCommShellSvcLimitsPolicyLevel_Type()
)
cfprApCommShellSvcLimitsPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsPolicyLevel.setDescription("Cisco Firepower comm:ShellSvcLimits:policyLevel managed object property")
_CfprApCommShellSvcLimitsPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommShellSvcLimitsPolicyOwner_Object = MibTableColumn
cfprApCommShellSvcLimitsPolicyOwner = _CfprApCommShellSvcLimitsPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 8),
    _CfprApCommShellSvcLimitsPolicyOwner_Type()
)
cfprApCommShellSvcLimitsPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsPolicyOwner.setDescription("Cisco Firepower comm:ShellSvcLimits:policyOwner managed object property")
_CfprApCommShellSvcLimitsSessionsPerUser_Type = Gauge32
_CfprApCommShellSvcLimitsSessionsPerUser_Object = MibTableColumn
cfprApCommShellSvcLimitsSessionsPerUser = _CfprApCommShellSvcLimitsSessionsPerUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 9),
    _CfprApCommShellSvcLimitsSessionsPerUser_Type()
)
cfprApCommShellSvcLimitsSessionsPerUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsSessionsPerUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsSessionsPerUser.setDescription("Cisco Firepower comm:ShellSvcLimits:sessionsPerUser managed object property")
_CfprApCommShellSvcLimitsTotalSessions_Type = Gauge32
_CfprApCommShellSvcLimitsTotalSessions_Object = MibTableColumn
cfprApCommShellSvcLimitsTotalSessions = _CfprApCommShellSvcLimitsTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 7, 1, 10),
    _CfprApCommShellSvcLimitsTotalSessions_Type()
)
cfprApCommShellSvcLimitsTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommShellSvcLimitsTotalSessions.setDescription("Cisco Firepower comm:ShellSvcLimits:totalSessions managed object property")
_CfprApCommSnmpTable_Object = MibTable
cfprApCommSnmpTable = _CfprApCommSnmpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8)
)
if mibBuilder.loadTexts:
    cfprApCommSnmpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTable.setDescription("Cisco Firepower comm:Snmp managed object table")
_CfprApCommSnmpEntry_Object = MibTableRow
cfprApCommSnmpEntry = _CfprApCommSnmpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1)
)
cfprApCommSnmpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSnmpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSnmpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpEntry.setDescription("Entry for the cfprApCommSnmpTable table.")
_CfprApCommSnmpInstanceId_Type = CfprApManagedObjectId
_CfprApCommSnmpInstanceId_Object = MibTableColumn
cfprApCommSnmpInstanceId = _CfprApCommSnmpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 1),
    _CfprApCommSnmpInstanceId_Type()
)
cfprApCommSnmpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSnmpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSnmpDn_Type = CfprApManagedObjectDn
_CfprApCommSnmpDn_Object = MibTableColumn
cfprApCommSnmpDn = _CfprApCommSnmpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 2),
    _CfprApCommSnmpDn_Type()
)
cfprApCommSnmpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpDn.setDescription("Cisco Firepower comm:Snmp:dn managed object property")
_CfprApCommSnmpRn_Type = SnmpAdminString
_CfprApCommSnmpRn_Object = MibTableColumn
cfprApCommSnmpRn = _CfprApCommSnmpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 3),
    _CfprApCommSnmpRn_Type()
)
cfprApCommSnmpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpRn.setDescription("Cisco Firepower comm:Snmp:rn managed object property")
_CfprApCommSnmpAdminState_Type = CfprApCommAdminState
_CfprApCommSnmpAdminState_Object = MibTableColumn
cfprApCommSnmpAdminState = _CfprApCommSnmpAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 4),
    _CfprApCommSnmpAdminState_Type()
)
cfprApCommSnmpAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpAdminState.setDescription("Cisco Firepower comm:Snmp:adminState managed object property")
_CfprApCommSnmpCommunity_Type = SnmpAdminString
_CfprApCommSnmpCommunity_Object = MibTableColumn
cfprApCommSnmpCommunity = _CfprApCommSnmpCommunity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 5),
    _CfprApCommSnmpCommunity_Type()
)
cfprApCommSnmpCommunity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpCommunity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpCommunity.setDescription("Cisco Firepower comm:Snmp:community managed object property")
_CfprApCommSnmpConfigState_Type = CfprApCommSnmpConfigState
_CfprApCommSnmpConfigState_Object = MibTableColumn
cfprApCommSnmpConfigState = _CfprApCommSnmpConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 6),
    _CfprApCommSnmpConfigState_Type()
)
cfprApCommSnmpConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpConfigState.setDescription("Cisco Firepower comm:Snmp:configState managed object property")
_CfprApCommSnmpDescr_Type = SnmpAdminString
_CfprApCommSnmpDescr_Object = MibTableColumn
cfprApCommSnmpDescr = _CfprApCommSnmpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 7),
    _CfprApCommSnmpDescr_Type()
)
cfprApCommSnmpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpDescr.setDescription("Cisco Firepower comm:Snmp:descr managed object property")
_CfprApCommSnmpIntId_Type = SnmpAdminString
_CfprApCommSnmpIntId_Object = MibTableColumn
cfprApCommSnmpIntId = _CfprApCommSnmpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 8),
    _CfprApCommSnmpIntId_Type()
)
cfprApCommSnmpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpIntId.setDescription("Cisco Firepower comm:Snmp:intId managed object property")
_CfprApCommSnmpIsSetSnmpSecure_Type = TruthValue
_CfprApCommSnmpIsSetSnmpSecure_Object = MibTableColumn
cfprApCommSnmpIsSetSnmpSecure = _CfprApCommSnmpIsSetSnmpSecure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 9),
    _CfprApCommSnmpIsSetSnmpSecure_Type()
)
cfprApCommSnmpIsSetSnmpSecure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpIsSetSnmpSecure.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpIsSetSnmpSecure.setDescription("Cisco Firepower comm:Snmp:isSetSnmpSecure managed object property")
_CfprApCommSnmpName_Type = SnmpAdminString
_CfprApCommSnmpName_Object = MibTableColumn
cfprApCommSnmpName = _CfprApCommSnmpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 10),
    _CfprApCommSnmpName_Type()
)
cfprApCommSnmpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpName.setDescription("Cisco Firepower comm:Snmp:name managed object property")
_CfprApCommSnmpOperPort_Type = Gauge32
_CfprApCommSnmpOperPort_Object = MibTableColumn
cfprApCommSnmpOperPort = _CfprApCommSnmpOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 11),
    _CfprApCommSnmpOperPort_Type()
)
cfprApCommSnmpOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpOperPort.setDescription("Cisco Firepower comm:Snmp:operPort managed object property")
_CfprApCommSnmpPolicyLevel_Type = Gauge32
_CfprApCommSnmpPolicyLevel_Object = MibTableColumn
cfprApCommSnmpPolicyLevel = _CfprApCommSnmpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 12),
    _CfprApCommSnmpPolicyLevel_Type()
)
cfprApCommSnmpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpPolicyLevel.setDescription("Cisco Firepower comm:Snmp:policyLevel managed object property")
_CfprApCommSnmpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommSnmpPolicyOwner_Object = MibTableColumn
cfprApCommSnmpPolicyOwner = _CfprApCommSnmpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 13),
    _CfprApCommSnmpPolicyOwner_Type()
)
cfprApCommSnmpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpPolicyOwner.setDescription("Cisco Firepower comm:Snmp:policyOwner managed object property")
_CfprApCommSnmpPort_Type = Gauge32
_CfprApCommSnmpPort_Object = MibTableColumn
cfprApCommSnmpPort = _CfprApCommSnmpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 14),
    _CfprApCommSnmpPort_Type()
)
cfprApCommSnmpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpPort.setDescription("Cisco Firepower comm:Snmp:port managed object property")
_CfprApCommSnmpProto_Type = CfprApCommSnmpProto
_CfprApCommSnmpProto_Object = MibTableColumn
cfprApCommSnmpProto = _CfprApCommSnmpProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 15),
    _CfprApCommSnmpProto_Type()
)
cfprApCommSnmpProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpProto.setDescription("Cisco Firepower comm:Snmp:proto managed object property")
_CfprApCommSnmpSysContact_Type = SnmpAdminString
_CfprApCommSnmpSysContact_Object = MibTableColumn
cfprApCommSnmpSysContact = _CfprApCommSnmpSysContact_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 16),
    _CfprApCommSnmpSysContact_Type()
)
cfprApCommSnmpSysContact.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpSysContact.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpSysContact.setDescription("Cisco Firepower comm:Snmp:sysContact managed object property")
_CfprApCommSnmpSysLocation_Type = SnmpAdminString
_CfprApCommSnmpSysLocation_Object = MibTableColumn
cfprApCommSnmpSysLocation = _CfprApCommSnmpSysLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 8, 1, 17),
    _CfprApCommSnmpSysLocation_Type()
)
cfprApCommSnmpSysLocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpSysLocation.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpSysLocation.setDescription("Cisco Firepower comm:Snmp:sysLocation managed object property")
_CfprApCommSnmpTrapTable_Object = MibTable
cfprApCommSnmpTrapTable = _CfprApCommSnmpTrapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9)
)
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapTable.setDescription("Cisco Firepower comm:SnmpTrap managed object table")
_CfprApCommSnmpTrapEntry_Object = MibTableRow
cfprApCommSnmpTrapEntry = _CfprApCommSnmpTrapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1)
)
cfprApCommSnmpTrapEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSnmpTrapInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapEntry.setDescription("Entry for the cfprApCommSnmpTrapTable table.")
_CfprApCommSnmpTrapInstanceId_Type = CfprApManagedObjectId
_CfprApCommSnmpTrapInstanceId_Object = MibTableColumn
cfprApCommSnmpTrapInstanceId = _CfprApCommSnmpTrapInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 1),
    _CfprApCommSnmpTrapInstanceId_Type()
)
cfprApCommSnmpTrapInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSnmpTrapDn_Type = CfprApManagedObjectDn
_CfprApCommSnmpTrapDn_Object = MibTableColumn
cfprApCommSnmpTrapDn = _CfprApCommSnmpTrapDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 2),
    _CfprApCommSnmpTrapDn_Type()
)
cfprApCommSnmpTrapDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapDn.setDescription("Cisco Firepower comm:SnmpTrap:dn managed object property")
_CfprApCommSnmpTrapRn_Type = SnmpAdminString
_CfprApCommSnmpTrapRn_Object = MibTableColumn
cfprApCommSnmpTrapRn = _CfprApCommSnmpTrapRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 3),
    _CfprApCommSnmpTrapRn_Type()
)
cfprApCommSnmpTrapRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapRn.setDescription("Cisco Firepower comm:SnmpTrap:rn managed object property")
_CfprApCommSnmpTrapCommunity_Type = SnmpAdminString
_CfprApCommSnmpTrapCommunity_Object = MibTableColumn
cfprApCommSnmpTrapCommunity = _CfprApCommSnmpTrapCommunity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 4),
    _CfprApCommSnmpTrapCommunity_Type()
)
cfprApCommSnmpTrapCommunity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapCommunity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapCommunity.setDescription("Cisco Firepower comm:SnmpTrap:community managed object property")
_CfprApCommSnmpTrapHostname_Type = SnmpAdminString
_CfprApCommSnmpTrapHostname_Object = MibTableColumn
cfprApCommSnmpTrapHostname = _CfprApCommSnmpTrapHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 5),
    _CfprApCommSnmpTrapHostname_Type()
)
cfprApCommSnmpTrapHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapHostname.setDescription("Cisco Firepower comm:SnmpTrap:hostname managed object property")
_CfprApCommSnmpTrapNotificationType_Type = CfprApCommSnmpNotificationType
_CfprApCommSnmpTrapNotificationType_Object = MibTableColumn
cfprApCommSnmpTrapNotificationType = _CfprApCommSnmpTrapNotificationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 6),
    _CfprApCommSnmpTrapNotificationType_Type()
)
cfprApCommSnmpTrapNotificationType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapNotificationType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapNotificationType.setDescription("Cisco Firepower comm:SnmpTrap:notificationType managed object property")
_CfprApCommSnmpTrapPort_Type = Gauge32
_CfprApCommSnmpTrapPort_Object = MibTableColumn
cfprApCommSnmpTrapPort = _CfprApCommSnmpTrapPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 7),
    _CfprApCommSnmpTrapPort_Type()
)
cfprApCommSnmpTrapPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapPort.setDescription("Cisco Firepower comm:SnmpTrap:port managed object property")
_CfprApCommSnmpTrapV3Privilege_Type = CfprApCommSnmpV3Privilege
_CfprApCommSnmpTrapV3Privilege_Object = MibTableColumn
cfprApCommSnmpTrapV3Privilege = _CfprApCommSnmpTrapV3Privilege_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 8),
    _CfprApCommSnmpTrapV3Privilege_Type()
)
cfprApCommSnmpTrapV3Privilege.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapV3Privilege.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapV3Privilege.setDescription("Cisco Firepower comm:SnmpTrap:v3Privilege managed object property")
_CfprApCommSnmpTrapVersion_Type = CfprApCommSnmpVersion
_CfprApCommSnmpTrapVersion_Object = MibTableColumn
cfprApCommSnmpTrapVersion = _CfprApCommSnmpTrapVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 9, 1, 9),
    _CfprApCommSnmpTrapVersion_Type()
)
cfprApCommSnmpTrapVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpTrapVersion.setDescription("Cisco Firepower comm:SnmpTrap:version managed object property")
_CfprApCommSnmpUserTable_Object = MibTable
cfprApCommSnmpUserTable = _CfprApCommSnmpUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10)
)
if mibBuilder.loadTexts:
    cfprApCommSnmpUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserTable.setDescription("Cisco Firepower comm:SnmpUser managed object table")
_CfprApCommSnmpUserEntry_Object = MibTableRow
cfprApCommSnmpUserEntry = _CfprApCommSnmpUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1)
)
cfprApCommSnmpUserEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSnmpUserInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSnmpUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserEntry.setDescription("Entry for the cfprApCommSnmpUserTable table.")
_CfprApCommSnmpUserInstanceId_Type = CfprApManagedObjectId
_CfprApCommSnmpUserInstanceId_Object = MibTableColumn
cfprApCommSnmpUserInstanceId = _CfprApCommSnmpUserInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 1),
    _CfprApCommSnmpUserInstanceId_Type()
)
cfprApCommSnmpUserInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSnmpUserDn_Type = CfprApManagedObjectDn
_CfprApCommSnmpUserDn_Object = MibTableColumn
cfprApCommSnmpUserDn = _CfprApCommSnmpUserDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 2),
    _CfprApCommSnmpUserDn_Type()
)
cfprApCommSnmpUserDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserDn.setDescription("Cisco Firepower comm:SnmpUser:dn managed object property")
_CfprApCommSnmpUserRn_Type = SnmpAdminString
_CfprApCommSnmpUserRn_Object = MibTableColumn
cfprApCommSnmpUserRn = _CfprApCommSnmpUserRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 3),
    _CfprApCommSnmpUserRn_Type()
)
cfprApCommSnmpUserRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserRn.setDescription("Cisco Firepower comm:SnmpUser:rn managed object property")
_CfprApCommSnmpUserAuth_Type = CfprApCommSnmpAuth
_CfprApCommSnmpUserAuth_Object = MibTableColumn
cfprApCommSnmpUserAuth = _CfprApCommSnmpUserAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 4),
    _CfprApCommSnmpUserAuth_Type()
)
cfprApCommSnmpUserAuth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserAuth.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserAuth.setDescription("Cisco Firepower comm:SnmpUser:auth managed object property")
_CfprApCommSnmpUserConfigState_Type = CfprApAaaConfigState
_CfprApCommSnmpUserConfigState_Object = MibTableColumn
cfprApCommSnmpUserConfigState = _CfprApCommSnmpUserConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 5),
    _CfprApCommSnmpUserConfigState_Type()
)
cfprApCommSnmpUserConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserConfigState.setDescription("Cisco Firepower comm:SnmpUser:configState managed object property")
_CfprApCommSnmpUserConfigStatusMessage_Type = SnmpAdminString
_CfprApCommSnmpUserConfigStatusMessage_Object = MibTableColumn
cfprApCommSnmpUserConfigStatusMessage = _CfprApCommSnmpUserConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 6),
    _CfprApCommSnmpUserConfigStatusMessage_Type()
)
cfprApCommSnmpUserConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserConfigStatusMessage.setDescription("Cisco Firepower comm:SnmpUser:configStatusMessage managed object property")
_CfprApCommSnmpUserDescr_Type = SnmpAdminString
_CfprApCommSnmpUserDescr_Object = MibTableColumn
cfprApCommSnmpUserDescr = _CfprApCommSnmpUserDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 7),
    _CfprApCommSnmpUserDescr_Type()
)
cfprApCommSnmpUserDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserDescr.setDescription("Cisco Firepower comm:SnmpUser:descr managed object property")
_CfprApCommSnmpUserName_Type = SnmpAdminString
_CfprApCommSnmpUserName_Object = MibTableColumn
cfprApCommSnmpUserName = _CfprApCommSnmpUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 8),
    _CfprApCommSnmpUserName_Type()
)
cfprApCommSnmpUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserName.setDescription("Cisco Firepower comm:SnmpUser:name managed object property")
_CfprApCommSnmpUserPrivPwdSet_Type = TruthValue
_CfprApCommSnmpUserPrivPwdSet_Object = MibTableColumn
cfprApCommSnmpUserPrivPwdSet = _CfprApCommSnmpUserPrivPwdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 9),
    _CfprApCommSnmpUserPrivPwdSet_Type()
)
cfprApCommSnmpUserPrivPwdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPrivPwdSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPrivPwdSet.setDescription("Cisco Firepower comm:SnmpUser:privPwdSet managed object property")
_CfprApCommSnmpUserPrivpwd_Type = SnmpAdminString
_CfprApCommSnmpUserPrivpwd_Object = MibTableColumn
cfprApCommSnmpUserPrivpwd = _CfprApCommSnmpUserPrivpwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 10),
    _CfprApCommSnmpUserPrivpwd_Type()
)
cfprApCommSnmpUserPrivpwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPrivpwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPrivpwd.setDescription("Cisco Firepower comm:SnmpUser:privpwd managed object property")
_CfprApCommSnmpUserPwd_Type = SnmpAdminString
_CfprApCommSnmpUserPwd_Object = MibTableColumn
cfprApCommSnmpUserPwd = _CfprApCommSnmpUserPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 11),
    _CfprApCommSnmpUserPwd_Type()
)
cfprApCommSnmpUserPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPwd.setDescription("Cisco Firepower comm:SnmpUser:pwd managed object property")
_CfprApCommSnmpUserPwdSet_Type = TruthValue
_CfprApCommSnmpUserPwdSet_Object = MibTableColumn
cfprApCommSnmpUserPwdSet = _CfprApCommSnmpUserPwdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 12),
    _CfprApCommSnmpUserPwdSet_Type()
)
cfprApCommSnmpUserPwdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPwdSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserPwdSet.setDescription("Cisco Firepower comm:SnmpUser:pwdSet managed object property")
_CfprApCommSnmpUserUseAes_Type = TruthValue
_CfprApCommSnmpUserUseAes_Object = MibTableColumn
cfprApCommSnmpUserUseAes = _CfprApCommSnmpUserUseAes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 10, 1, 13),
    _CfprApCommSnmpUserUseAes_Type()
)
cfprApCommSnmpUserUseAes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserUseAes.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSnmpUserUseAes.setDescription("Cisco Firepower comm:SnmpUser:useAes managed object property")
_CfprApCommSshTable_Object = MibTable
cfprApCommSshTable = _CfprApCommSshTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11)
)
if mibBuilder.loadTexts:
    cfprApCommSshTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshTable.setDescription("Cisco Firepower comm:Ssh managed object table")
_CfprApCommSshEntry_Object = MibTableRow
cfprApCommSshEntry = _CfprApCommSshEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1)
)
cfprApCommSshEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSshInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSshEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshEntry.setDescription("Entry for the cfprApCommSshTable table.")
_CfprApCommSshInstanceId_Type = CfprApManagedObjectId
_CfprApCommSshInstanceId_Object = MibTableColumn
cfprApCommSshInstanceId = _CfprApCommSshInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 1),
    _CfprApCommSshInstanceId_Type()
)
cfprApCommSshInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSshInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSshDn_Type = CfprApManagedObjectDn
_CfprApCommSshDn_Object = MibTableColumn
cfprApCommSshDn = _CfprApCommSshDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 2),
    _CfprApCommSshDn_Type()
)
cfprApCommSshDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshDn.setDescription("Cisco Firepower comm:Ssh:dn managed object property")
_CfprApCommSshRn_Type = SnmpAdminString
_CfprApCommSshRn_Object = MibTableColumn
cfprApCommSshRn = _CfprApCommSshRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 3),
    _CfprApCommSshRn_Type()
)
cfprApCommSshRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshRn.setDescription("Cisco Firepower comm:Ssh:rn managed object property")
_CfprApCommSshAdminState_Type = CfprApCommSshAdminState
_CfprApCommSshAdminState_Object = MibTableColumn
cfprApCommSshAdminState = _CfprApCommSshAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 4),
    _CfprApCommSshAdminState_Type()
)
cfprApCommSshAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshAdminState.setDescription("Cisco Firepower comm:Ssh:adminState managed object property")
_CfprApCommSshDescr_Type = SnmpAdminString
_CfprApCommSshDescr_Object = MibTableColumn
cfprApCommSshDescr = _CfprApCommSshDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 5),
    _CfprApCommSshDescr_Type()
)
cfprApCommSshDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshDescr.setDescription("Cisco Firepower comm:Ssh:descr managed object property")
_CfprApCommSshIntId_Type = SnmpAdminString
_CfprApCommSshIntId_Object = MibTableColumn
cfprApCommSshIntId = _CfprApCommSshIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 6),
    _CfprApCommSshIntId_Type()
)
cfprApCommSshIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshIntId.setDescription("Cisco Firepower comm:Ssh:intId managed object property")
_CfprApCommSshName_Type = SnmpAdminString
_CfprApCommSshName_Object = MibTableColumn
cfprApCommSshName = _CfprApCommSshName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 7),
    _CfprApCommSshName_Type()
)
cfprApCommSshName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshName.setDescription("Cisco Firepower comm:Ssh:name managed object property")
_CfprApCommSshOperPort_Type = Gauge32
_CfprApCommSshOperPort_Object = MibTableColumn
cfprApCommSshOperPort = _CfprApCommSshOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 8),
    _CfprApCommSshOperPort_Type()
)
cfprApCommSshOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshOperPort.setDescription("Cisco Firepower comm:Ssh:operPort managed object property")
_CfprApCommSshPolicyLevel_Type = Gauge32
_CfprApCommSshPolicyLevel_Object = MibTableColumn
cfprApCommSshPolicyLevel = _CfprApCommSshPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 9),
    _CfprApCommSshPolicyLevel_Type()
)
cfprApCommSshPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshPolicyLevel.setDescription("Cisco Firepower comm:Ssh:policyLevel managed object property")
_CfprApCommSshPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommSshPolicyOwner_Object = MibTableColumn
cfprApCommSshPolicyOwner = _CfprApCommSshPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 10),
    _CfprApCommSshPolicyOwner_Type()
)
cfprApCommSshPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshPolicyOwner.setDescription("Cisco Firepower comm:Ssh:policyOwner managed object property")
_CfprApCommSshPort_Type = Gauge32
_CfprApCommSshPort_Object = MibTableColumn
cfprApCommSshPort = _CfprApCommSshPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 11),
    _CfprApCommSshPort_Type()
)
cfprApCommSshPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshPort.setDescription("Cisco Firepower comm:Ssh:port managed object property")
_CfprApCommSshProto_Type = CfprApCommShellProto
_CfprApCommSshProto_Object = MibTableColumn
cfprApCommSshProto = _CfprApCommSshProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 11, 1, 12),
    _CfprApCommSshProto_Type()
)
cfprApCommSshProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSshProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSshProto.setDescription("Cisco Firepower comm:Ssh:proto managed object property")
_CfprApCommSvcEpTable_Object = MibTable
cfprApCommSvcEpTable = _CfprApCommSvcEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12)
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpTable.setDescription("Cisco Firepower comm:SvcEp managed object table")
_CfprApCommSvcEpEntry_Object = MibTableRow
cfprApCommSvcEpEntry = _CfprApCommSvcEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1)
)
cfprApCommSvcEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSvcEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpEntry.setDescription("Entry for the cfprApCommSvcEpTable table.")
_CfprApCommSvcEpInstanceId_Type = CfprApManagedObjectId
_CfprApCommSvcEpInstanceId_Object = MibTableColumn
cfprApCommSvcEpInstanceId = _CfprApCommSvcEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 1),
    _CfprApCommSvcEpInstanceId_Type()
)
cfprApCommSvcEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSvcEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSvcEpDn_Type = CfprApManagedObjectDn
_CfprApCommSvcEpDn_Object = MibTableColumn
cfprApCommSvcEpDn = _CfprApCommSvcEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 2),
    _CfprApCommSvcEpDn_Type()
)
cfprApCommSvcEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpDn.setDescription("Cisco Firepower comm:SvcEp:dn managed object property")
_CfprApCommSvcEpRn_Type = SnmpAdminString
_CfprApCommSvcEpRn_Object = MibTableColumn
cfprApCommSvcEpRn = _CfprApCommSvcEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 3),
    _CfprApCommSvcEpRn_Type()
)
cfprApCommSvcEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpRn.setDescription("Cisco Firepower comm:SvcEp:rn managed object property")
_CfprApCommSvcEpConfigState_Type = CfprApAaaConfigState
_CfprApCommSvcEpConfigState_Object = MibTableColumn
cfprApCommSvcEpConfigState = _CfprApCommSvcEpConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 4),
    _CfprApCommSvcEpConfigState_Type()
)
cfprApCommSvcEpConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpConfigState.setDescription("Cisco Firepower comm:SvcEp:configState managed object property")
_CfprApCommSvcEpConfigStatusMessage_Type = SnmpAdminString
_CfprApCommSvcEpConfigStatusMessage_Object = MibTableColumn
cfprApCommSvcEpConfigStatusMessage = _CfprApCommSvcEpConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 5),
    _CfprApCommSvcEpConfigStatusMessage_Type()
)
cfprApCommSvcEpConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpConfigStatusMessage.setDescription("Cisco Firepower comm:SvcEp:configStatusMessage managed object property")
_CfprApCommSvcEpDescr_Type = SnmpAdminString
_CfprApCommSvcEpDescr_Object = MibTableColumn
cfprApCommSvcEpDescr = _CfprApCommSvcEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 6),
    _CfprApCommSvcEpDescr_Type()
)
cfprApCommSvcEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpDescr.setDescription("Cisco Firepower comm:SvcEp:descr managed object property")
_CfprApCommSvcEpFsmDescr_Type = SnmpAdminString
_CfprApCommSvcEpFsmDescr_Object = MibTableColumn
cfprApCommSvcEpFsmDescr = _CfprApCommSvcEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 7),
    _CfprApCommSvcEpFsmDescr_Type()
)
cfprApCommSvcEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmDescr.setDescription("Cisco Firepower comm:SvcEp:fsmDescr managed object property")
_CfprApCommSvcEpFsmFlags_Type = SnmpAdminString
_CfprApCommSvcEpFsmFlags_Object = MibTableColumn
cfprApCommSvcEpFsmFlags = _CfprApCommSvcEpFsmFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 8),
    _CfprApCommSvcEpFsmFlags_Type()
)
cfprApCommSvcEpFsmFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmFlags.setDescription("Cisco Firepower comm:SvcEp:fsmFlags managed object property")
_CfprApCommSvcEpFsmPrev_Type = SnmpAdminString
_CfprApCommSvcEpFsmPrev_Object = MibTableColumn
cfprApCommSvcEpFsmPrev = _CfprApCommSvcEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 9),
    _CfprApCommSvcEpFsmPrev_Type()
)
cfprApCommSvcEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmPrev.setDescription("Cisco Firepower comm:SvcEp:fsmPrev managed object property")
_CfprApCommSvcEpFsmProgr_Type = Gauge32
_CfprApCommSvcEpFsmProgr_Object = MibTableColumn
cfprApCommSvcEpFsmProgr = _CfprApCommSvcEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 10),
    _CfprApCommSvcEpFsmProgr_Type()
)
cfprApCommSvcEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmProgr.setDescription("Cisco Firepower comm:SvcEp:fsmProgr managed object property")
_CfprApCommSvcEpFsmRmtInvErrCode_Type = Gauge32
_CfprApCommSvcEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApCommSvcEpFsmRmtInvErrCode = _CfprApCommSvcEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 11),
    _CfprApCommSvcEpFsmRmtInvErrCode_Type()
)
cfprApCommSvcEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtInvErrCode.setDescription("Cisco Firepower comm:SvcEp:fsmRmtInvErrCode managed object property")
_CfprApCommSvcEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApCommSvcEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApCommSvcEpFsmRmtInvErrDescr = _CfprApCommSvcEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 12),
    _CfprApCommSvcEpFsmRmtInvErrDescr_Type()
)
cfprApCommSvcEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtInvErrDescr.setDescription("Cisco Firepower comm:SvcEp:fsmRmtInvErrDescr managed object property")
_CfprApCommSvcEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApCommSvcEpFsmRmtInvRslt_Object = MibTableColumn
cfprApCommSvcEpFsmRmtInvRslt = _CfprApCommSvcEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 13),
    _CfprApCommSvcEpFsmRmtInvRslt_Type()
)
cfprApCommSvcEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtInvRslt.setDescription("Cisco Firepower comm:SvcEp:fsmRmtInvRslt managed object property")
_CfprApCommSvcEpFsmStageDescr_Type = SnmpAdminString
_CfprApCommSvcEpFsmStageDescr_Object = MibTableColumn
cfprApCommSvcEpFsmStageDescr = _CfprApCommSvcEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 14),
    _CfprApCommSvcEpFsmStageDescr_Type()
)
cfprApCommSvcEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageDescr.setDescription("Cisco Firepower comm:SvcEp:fsmStageDescr managed object property")
_CfprApCommSvcEpFsmStamp_Type = DateAndTime
_CfprApCommSvcEpFsmStamp_Object = MibTableColumn
cfprApCommSvcEpFsmStamp = _CfprApCommSvcEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 15),
    _CfprApCommSvcEpFsmStamp_Type()
)
cfprApCommSvcEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStamp.setDescription("Cisco Firepower comm:SvcEp:fsmStamp managed object property")
_CfprApCommSvcEpFsmStatus_Type = SnmpAdminString
_CfprApCommSvcEpFsmStatus_Object = MibTableColumn
cfprApCommSvcEpFsmStatus = _CfprApCommSvcEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 16),
    _CfprApCommSvcEpFsmStatus_Type()
)
cfprApCommSvcEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStatus.setDescription("Cisco Firepower comm:SvcEp:fsmStatus managed object property")
_CfprApCommSvcEpFsmTry_Type = Gauge32
_CfprApCommSvcEpFsmTry_Object = MibTableColumn
cfprApCommSvcEpFsmTry = _CfprApCommSvcEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 17),
    _CfprApCommSvcEpFsmTry_Type()
)
cfprApCommSvcEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTry.setDescription("Cisco Firepower comm:SvcEp:fsmTry managed object property")
_CfprApCommSvcEpIntId_Type = SnmpAdminString
_CfprApCommSvcEpIntId_Object = MibTableColumn
cfprApCommSvcEpIntId = _CfprApCommSvcEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 18),
    _CfprApCommSvcEpIntId_Type()
)
cfprApCommSvcEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpIntId.setDescription("Cisco Firepower comm:SvcEp:intId managed object property")
_CfprApCommSvcEpName_Type = SnmpAdminString
_CfprApCommSvcEpName_Object = MibTableColumn
cfprApCommSvcEpName = _CfprApCommSvcEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 19),
    _CfprApCommSvcEpName_Type()
)
cfprApCommSvcEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpName.setDescription("Cisco Firepower comm:SvcEp:name managed object property")
_CfprApCommSvcEpPolicyLevel_Type = Gauge32
_CfprApCommSvcEpPolicyLevel_Object = MibTableColumn
cfprApCommSvcEpPolicyLevel = _CfprApCommSvcEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 20),
    _CfprApCommSvcEpPolicyLevel_Type()
)
cfprApCommSvcEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpPolicyLevel.setDescription("Cisco Firepower comm:SvcEp:policyLevel managed object property")
_CfprApCommSvcEpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommSvcEpPolicyOwner_Object = MibTableColumn
cfprApCommSvcEpPolicyOwner = _CfprApCommSvcEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 12, 1, 21),
    _CfprApCommSvcEpPolicyOwner_Type()
)
cfprApCommSvcEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpPolicyOwner.setDescription("Cisco Firepower comm:SvcEp:policyOwner managed object property")
_CfprApCommSvcEpFsmTable_Object = MibTable
cfprApCommSvcEpFsmTable = _CfprApCommSvcEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13)
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTable.setDescription("Cisco Firepower comm:SvcEpFsm managed object table")
_CfprApCommSvcEpFsmEntry_Object = MibTableRow
cfprApCommSvcEpFsmEntry = _CfprApCommSvcEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1)
)
cfprApCommSvcEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSvcEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmEntry.setDescription("Entry for the cfprApCommSvcEpFsmTable table.")
_CfprApCommSvcEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApCommSvcEpFsmInstanceId_Object = MibTableColumn
cfprApCommSvcEpFsmInstanceId = _CfprApCommSvcEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 1),
    _CfprApCommSvcEpFsmInstanceId_Type()
)
cfprApCommSvcEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSvcEpFsmDn_Type = CfprApManagedObjectDn
_CfprApCommSvcEpFsmDn_Object = MibTableColumn
cfprApCommSvcEpFsmDn = _CfprApCommSvcEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 2),
    _CfprApCommSvcEpFsmDn_Type()
)
cfprApCommSvcEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmDn.setDescription("Cisco Firepower comm:SvcEpFsm:dn managed object property")
_CfprApCommSvcEpFsmRn_Type = SnmpAdminString
_CfprApCommSvcEpFsmRn_Object = MibTableColumn
cfprApCommSvcEpFsmRn = _CfprApCommSvcEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 3),
    _CfprApCommSvcEpFsmRn_Type()
)
cfprApCommSvcEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRn.setDescription("Cisco Firepower comm:SvcEpFsm:rn managed object property")
_CfprApCommSvcEpFsmCompletionTime_Type = DateAndTime
_CfprApCommSvcEpFsmCompletionTime_Object = MibTableColumn
cfprApCommSvcEpFsmCompletionTime = _CfprApCommSvcEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 4),
    _CfprApCommSvcEpFsmCompletionTime_Type()
)
cfprApCommSvcEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmCompletionTime.setDescription("Cisco Firepower comm:SvcEpFsm:completionTime managed object property")
_CfprApCommSvcEpFsmCurrentFsm_Type = CfprApCommSvcEpFsmCurrentFsm
_CfprApCommSvcEpFsmCurrentFsm_Object = MibTableColumn
cfprApCommSvcEpFsmCurrentFsm = _CfprApCommSvcEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 5),
    _CfprApCommSvcEpFsmCurrentFsm_Type()
)
cfprApCommSvcEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmCurrentFsm.setDescription("Cisco Firepower comm:SvcEpFsm:currentFsm managed object property")
_CfprApCommSvcEpFsmDescrData_Type = SnmpAdminString
_CfprApCommSvcEpFsmDescrData_Object = MibTableColumn
cfprApCommSvcEpFsmDescrData = _CfprApCommSvcEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 6),
    _CfprApCommSvcEpFsmDescrData_Type()
)
cfprApCommSvcEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmDescrData.setDescription("Cisco Firepower comm:SvcEpFsm:descr managed object property")
_CfprApCommSvcEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApCommSvcEpFsmFsmStatus_Object = MibTableColumn
cfprApCommSvcEpFsmFsmStatus = _CfprApCommSvcEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 7),
    _CfprApCommSvcEpFsmFsmStatus_Type()
)
cfprApCommSvcEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmFsmStatus.setDescription("Cisco Firepower comm:SvcEpFsm:fsmStatus managed object property")
_CfprApCommSvcEpFsmProgress_Type = Gauge32
_CfprApCommSvcEpFsmProgress_Object = MibTableColumn
cfprApCommSvcEpFsmProgress = _CfprApCommSvcEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 8),
    _CfprApCommSvcEpFsmProgress_Type()
)
cfprApCommSvcEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmProgress.setDescription("Cisco Firepower comm:SvcEpFsm:progress managed object property")
_CfprApCommSvcEpFsmRmtErrCode_Type = Gauge32
_CfprApCommSvcEpFsmRmtErrCode_Object = MibTableColumn
cfprApCommSvcEpFsmRmtErrCode = _CfprApCommSvcEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 9),
    _CfprApCommSvcEpFsmRmtErrCode_Type()
)
cfprApCommSvcEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtErrCode.setDescription("Cisco Firepower comm:SvcEpFsm:rmtErrCode managed object property")
_CfprApCommSvcEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApCommSvcEpFsmRmtErrDescr_Object = MibTableColumn
cfprApCommSvcEpFsmRmtErrDescr = _CfprApCommSvcEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 10),
    _CfprApCommSvcEpFsmRmtErrDescr_Type()
)
cfprApCommSvcEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtErrDescr.setDescription("Cisco Firepower comm:SvcEpFsm:rmtErrDescr managed object property")
_CfprApCommSvcEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApCommSvcEpFsmRmtRslt_Object = MibTableColumn
cfprApCommSvcEpFsmRmtRslt = _CfprApCommSvcEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 13, 1, 11),
    _CfprApCommSvcEpFsmRmtRslt_Type()
)
cfprApCommSvcEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmRmtRslt.setDescription("Cisco Firepower comm:SvcEpFsm:rmtRslt managed object property")
_CfprApCommSvcEpFsmStageTable_Object = MibTable
cfprApCommSvcEpFsmStageTable = _CfprApCommSvcEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14)
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageTable.setDescription("Cisco Firepower comm:SvcEpFsmStage managed object table")
_CfprApCommSvcEpFsmStageEntry_Object = MibTableRow
cfprApCommSvcEpFsmStageEntry = _CfprApCommSvcEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1)
)
cfprApCommSvcEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSvcEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageEntry.setDescription("Entry for the cfprApCommSvcEpFsmStageTable table.")
_CfprApCommSvcEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApCommSvcEpFsmStageInstanceId_Object = MibTableColumn
cfprApCommSvcEpFsmStageInstanceId = _CfprApCommSvcEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 1),
    _CfprApCommSvcEpFsmStageInstanceId_Type()
)
cfprApCommSvcEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSvcEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApCommSvcEpFsmStageDn_Object = MibTableColumn
cfprApCommSvcEpFsmStageDn = _CfprApCommSvcEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 2),
    _CfprApCommSvcEpFsmStageDn_Type()
)
cfprApCommSvcEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageDn.setDescription("Cisco Firepower comm:SvcEpFsmStage:dn managed object property")
_CfprApCommSvcEpFsmStageRn_Type = SnmpAdminString
_CfprApCommSvcEpFsmStageRn_Object = MibTableColumn
cfprApCommSvcEpFsmStageRn = _CfprApCommSvcEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 3),
    _CfprApCommSvcEpFsmStageRn_Type()
)
cfprApCommSvcEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageRn.setDescription("Cisco Firepower comm:SvcEpFsmStage:rn managed object property")
_CfprApCommSvcEpFsmStageDescrData_Type = SnmpAdminString
_CfprApCommSvcEpFsmStageDescrData_Object = MibTableColumn
cfprApCommSvcEpFsmStageDescrData = _CfprApCommSvcEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 4),
    _CfprApCommSvcEpFsmStageDescrData_Type()
)
cfprApCommSvcEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageDescrData.setDescription("Cisco Firepower comm:SvcEpFsmStage:descr managed object property")
_CfprApCommSvcEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApCommSvcEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApCommSvcEpFsmStageLastUpdateTime = _CfprApCommSvcEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 5),
    _CfprApCommSvcEpFsmStageLastUpdateTime_Type()
)
cfprApCommSvcEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageLastUpdateTime.setDescription("Cisco Firepower comm:SvcEpFsmStage:lastUpdateTime managed object property")
_CfprApCommSvcEpFsmStageName_Type = CfprApCommSvcEpFsmStageName
_CfprApCommSvcEpFsmStageName_Object = MibTableColumn
cfprApCommSvcEpFsmStageName = _CfprApCommSvcEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 6),
    _CfprApCommSvcEpFsmStageName_Type()
)
cfprApCommSvcEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageName.setDescription("Cisco Firepower comm:SvcEpFsmStage:name managed object property")
_CfprApCommSvcEpFsmStageOrder_Type = Gauge32
_CfprApCommSvcEpFsmStageOrder_Object = MibTableColumn
cfprApCommSvcEpFsmStageOrder = _CfprApCommSvcEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 7),
    _CfprApCommSvcEpFsmStageOrder_Type()
)
cfprApCommSvcEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageOrder.setDescription("Cisco Firepower comm:SvcEpFsmStage:order managed object property")
_CfprApCommSvcEpFsmStageRetry_Type = Gauge32
_CfprApCommSvcEpFsmStageRetry_Object = MibTableColumn
cfprApCommSvcEpFsmStageRetry = _CfprApCommSvcEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 8),
    _CfprApCommSvcEpFsmStageRetry_Type()
)
cfprApCommSvcEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageRetry.setDescription("Cisco Firepower comm:SvcEpFsmStage:retry managed object property")
_CfprApCommSvcEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApCommSvcEpFsmStageStageStatus_Object = MibTableColumn
cfprApCommSvcEpFsmStageStageStatus = _CfprApCommSvcEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 14, 1, 9),
    _CfprApCommSvcEpFsmStageStageStatus_Type()
)
cfprApCommSvcEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmStageStageStatus.setDescription("Cisco Firepower comm:SvcEpFsmStage:stageStatus managed object property")
_CfprApCommSvcEpFsmTaskTable_Object = MibTable
cfprApCommSvcEpFsmTaskTable = _CfprApCommSvcEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15)
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskTable.setDescription("Cisco Firepower comm:SvcEpFsmTask managed object table")
_CfprApCommSvcEpFsmTaskEntry_Object = MibTableRow
cfprApCommSvcEpFsmTaskEntry = _CfprApCommSvcEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1)
)
cfprApCommSvcEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSvcEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskEntry.setDescription("Entry for the cfprApCommSvcEpFsmTaskTable table.")
_CfprApCommSvcEpFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApCommSvcEpFsmTaskInstanceId_Object = MibTableColumn
cfprApCommSvcEpFsmTaskInstanceId = _CfprApCommSvcEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1, 1),
    _CfprApCommSvcEpFsmTaskInstanceId_Type()
)
cfprApCommSvcEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSvcEpFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApCommSvcEpFsmTaskDn_Object = MibTableColumn
cfprApCommSvcEpFsmTaskDn = _CfprApCommSvcEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1, 2),
    _CfprApCommSvcEpFsmTaskDn_Type()
)
cfprApCommSvcEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskDn.setDescription("Cisco Firepower comm:SvcEpFsmTask:dn managed object property")
_CfprApCommSvcEpFsmTaskRn_Type = SnmpAdminString
_CfprApCommSvcEpFsmTaskRn_Object = MibTableColumn
cfprApCommSvcEpFsmTaskRn = _CfprApCommSvcEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1, 3),
    _CfprApCommSvcEpFsmTaskRn_Type()
)
cfprApCommSvcEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskRn.setDescription("Cisco Firepower comm:SvcEpFsmTask:rn managed object property")
_CfprApCommSvcEpFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApCommSvcEpFsmTaskCompletion_Object = MibTableColumn
cfprApCommSvcEpFsmTaskCompletion = _CfprApCommSvcEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1, 4),
    _CfprApCommSvcEpFsmTaskCompletion_Type()
)
cfprApCommSvcEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskCompletion.setDescription("Cisco Firepower comm:SvcEpFsmTask:completion managed object property")
_CfprApCommSvcEpFsmTaskFlags_Type = CfprApCommSvcEpFsmTaskFlags
_CfprApCommSvcEpFsmTaskFlags_Object = MibTableColumn
cfprApCommSvcEpFsmTaskFlags = _CfprApCommSvcEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1, 5),
    _CfprApCommSvcEpFsmTaskFlags_Type()
)
cfprApCommSvcEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskFlags.setDescription("Cisco Firepower comm:SvcEpFsmTask:flags managed object property")
_CfprApCommSvcEpFsmTaskItem_Type = CfprApCommSvcEpFsmTaskItem
_CfprApCommSvcEpFsmTaskItem_Object = MibTableColumn
cfprApCommSvcEpFsmTaskItem = _CfprApCommSvcEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1, 6),
    _CfprApCommSvcEpFsmTaskItem_Type()
)
cfprApCommSvcEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskItem.setDescription("Cisco Firepower comm:SvcEpFsmTask:item managed object property")
_CfprApCommSvcEpFsmTaskSeqId_Type = Gauge32
_CfprApCommSvcEpFsmTaskSeqId_Object = MibTableColumn
cfprApCommSvcEpFsmTaskSeqId = _CfprApCommSvcEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 15, 1, 7),
    _CfprApCommSvcEpFsmTaskSeqId_Type()
)
cfprApCommSvcEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSvcEpFsmTaskSeqId.setDescription("Cisco Firepower comm:SvcEpFsmTask:seqId managed object property")
_CfprApCommSyslogTable_Object = MibTable
cfprApCommSyslogTable = _CfprApCommSyslogTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16)
)
if mibBuilder.loadTexts:
    cfprApCommSyslogTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogTable.setDescription("Cisco Firepower comm:Syslog managed object table")
_CfprApCommSyslogEntry_Object = MibTableRow
cfprApCommSyslogEntry = _CfprApCommSyslogEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1)
)
cfprApCommSyslogEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSyslogInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSyslogEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogEntry.setDescription("Entry for the cfprApCommSyslogTable table.")
_CfprApCommSyslogInstanceId_Type = CfprApManagedObjectId
_CfprApCommSyslogInstanceId_Object = MibTableColumn
cfprApCommSyslogInstanceId = _CfprApCommSyslogInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 1),
    _CfprApCommSyslogInstanceId_Type()
)
cfprApCommSyslogInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSyslogInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSyslogDn_Type = CfprApManagedObjectDn
_CfprApCommSyslogDn_Object = MibTableColumn
cfprApCommSyslogDn = _CfprApCommSyslogDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 2),
    _CfprApCommSyslogDn_Type()
)
cfprApCommSyslogDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogDn.setDescription("Cisco Firepower comm:Syslog:dn managed object property")
_CfprApCommSyslogRn_Type = SnmpAdminString
_CfprApCommSyslogRn_Object = MibTableColumn
cfprApCommSyslogRn = _CfprApCommSyslogRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 3),
    _CfprApCommSyslogRn_Type()
)
cfprApCommSyslogRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogRn.setDescription("Cisco Firepower comm:Syslog:rn managed object property")
_CfprApCommSyslogAdminState_Type = CfprApCommAdminState
_CfprApCommSyslogAdminState_Object = MibTableColumn
cfprApCommSyslogAdminState = _CfprApCommSyslogAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 4),
    _CfprApCommSyslogAdminState_Type()
)
cfprApCommSyslogAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogAdminState.setDescription("Cisco Firepower comm:Syslog:adminState managed object property")
_CfprApCommSyslogDescr_Type = SnmpAdminString
_CfprApCommSyslogDescr_Object = MibTableColumn
cfprApCommSyslogDescr = _CfprApCommSyslogDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 5),
    _CfprApCommSyslogDescr_Type()
)
cfprApCommSyslogDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogDescr.setDescription("Cisco Firepower comm:Syslog:descr managed object property")
_CfprApCommSyslogIntId_Type = SnmpAdminString
_CfprApCommSyslogIntId_Object = MibTableColumn
cfprApCommSyslogIntId = _CfprApCommSyslogIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 6),
    _CfprApCommSyslogIntId_Type()
)
cfprApCommSyslogIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogIntId.setDescription("Cisco Firepower comm:Syslog:intId managed object property")
_CfprApCommSyslogName_Type = SnmpAdminString
_CfprApCommSyslogName_Object = MibTableColumn
cfprApCommSyslogName = _CfprApCommSyslogName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 7),
    _CfprApCommSyslogName_Type()
)
cfprApCommSyslogName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogName.setDescription("Cisco Firepower comm:Syslog:name managed object property")
_CfprApCommSyslogOperPort_Type = Gauge32
_CfprApCommSyslogOperPort_Object = MibTableColumn
cfprApCommSyslogOperPort = _CfprApCommSyslogOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 8),
    _CfprApCommSyslogOperPort_Type()
)
cfprApCommSyslogOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogOperPort.setDescription("Cisco Firepower comm:Syslog:operPort managed object property")
_CfprApCommSyslogPolicyLevel_Type = Gauge32
_CfprApCommSyslogPolicyLevel_Object = MibTableColumn
cfprApCommSyslogPolicyLevel = _CfprApCommSyslogPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 9),
    _CfprApCommSyslogPolicyLevel_Type()
)
cfprApCommSyslogPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogPolicyLevel.setDescription("Cisco Firepower comm:Syslog:policyLevel managed object property")
_CfprApCommSyslogPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommSyslogPolicyOwner_Object = MibTableColumn
cfprApCommSyslogPolicyOwner = _CfprApCommSyslogPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 10),
    _CfprApCommSyslogPolicyOwner_Type()
)
cfprApCommSyslogPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogPolicyOwner.setDescription("Cisco Firepower comm:Syslog:policyOwner managed object property")
_CfprApCommSyslogPort_Type = Gauge32
_CfprApCommSyslogPort_Object = MibTableColumn
cfprApCommSyslogPort = _CfprApCommSyslogPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 11),
    _CfprApCommSyslogPort_Type()
)
cfprApCommSyslogPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogPort.setDescription("Cisco Firepower comm:Syslog:port managed object property")
_CfprApCommSyslogProto_Type = CfprApCommSyslogProto
_CfprApCommSyslogProto_Object = MibTableColumn
cfprApCommSyslogProto = _CfprApCommSyslogProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 12),
    _CfprApCommSyslogProto_Type()
)
cfprApCommSyslogProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogProto.setDescription("Cisco Firepower comm:Syslog:proto managed object property")
_CfprApCommSyslogSeverity_Type = CfprApCommSyslogSeverity
_CfprApCommSyslogSeverity_Object = MibTableColumn
cfprApCommSyslogSeverity = _CfprApCommSyslogSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 16, 1, 13),
    _CfprApCommSyslogSeverity_Type()
)
cfprApCommSyslogSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSeverity.setDescription("Cisco Firepower comm:Syslog:severity managed object property")
_CfprApCommSyslogClientTable_Object = MibTable
cfprApCommSyslogClientTable = _CfprApCommSyslogClientTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17)
)
if mibBuilder.loadTexts:
    cfprApCommSyslogClientTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientTable.setDescription("Cisco Firepower comm:SyslogClient managed object table")
_CfprApCommSyslogClientEntry_Object = MibTableRow
cfprApCommSyslogClientEntry = _CfprApCommSyslogClientEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1)
)
cfprApCommSyslogClientEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSyslogClientInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSyslogClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientEntry.setDescription("Entry for the cfprApCommSyslogClientTable table.")
_CfprApCommSyslogClientInstanceId_Type = CfprApManagedObjectId
_CfprApCommSyslogClientInstanceId_Object = MibTableColumn
cfprApCommSyslogClientInstanceId = _CfprApCommSyslogClientInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 1),
    _CfprApCommSyslogClientInstanceId_Type()
)
cfprApCommSyslogClientInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSyslogClientDn_Type = CfprApManagedObjectDn
_CfprApCommSyslogClientDn_Object = MibTableColumn
cfprApCommSyslogClientDn = _CfprApCommSyslogClientDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 2),
    _CfprApCommSyslogClientDn_Type()
)
cfprApCommSyslogClientDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientDn.setDescription("Cisco Firepower comm:SyslogClient:dn managed object property")
_CfprApCommSyslogClientRn_Type = SnmpAdminString
_CfprApCommSyslogClientRn_Object = MibTableColumn
cfprApCommSyslogClientRn = _CfprApCommSyslogClientRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 3),
    _CfprApCommSyslogClientRn_Type()
)
cfprApCommSyslogClientRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientRn.setDescription("Cisco Firepower comm:SyslogClient:rn managed object property")
_CfprApCommSyslogClientAdminState_Type = CfprApCommSyslogAdminState
_CfprApCommSyslogClientAdminState_Object = MibTableColumn
cfprApCommSyslogClientAdminState = _CfprApCommSyslogClientAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 4),
    _CfprApCommSyslogClientAdminState_Type()
)
cfprApCommSyslogClientAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientAdminState.setDescription("Cisco Firepower comm:SyslogClient:adminState managed object property")
_CfprApCommSyslogClientForwardingFacility_Type = CfprApCommSyslogForwardingFacility
_CfprApCommSyslogClientForwardingFacility_Object = MibTableColumn
cfprApCommSyslogClientForwardingFacility = _CfprApCommSyslogClientForwardingFacility_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 5),
    _CfprApCommSyslogClientForwardingFacility_Type()
)
cfprApCommSyslogClientForwardingFacility.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientForwardingFacility.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientForwardingFacility.setDescription("Cisco Firepower comm:SyslogClient:forwardingFacility managed object property")
_CfprApCommSyslogClientHostname_Type = SnmpAdminString
_CfprApCommSyslogClientHostname_Object = MibTableColumn
cfprApCommSyslogClientHostname = _CfprApCommSyslogClientHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 6),
    _CfprApCommSyslogClientHostname_Type()
)
cfprApCommSyslogClientHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientHostname.setDescription("Cisco Firepower comm:SyslogClient:hostname managed object property")
_CfprApCommSyslogClientName_Type = CfprApCommSyslogClientEnum
_CfprApCommSyslogClientName_Object = MibTableColumn
cfprApCommSyslogClientName = _CfprApCommSyslogClientName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 7),
    _CfprApCommSyslogClientName_Type()
)
cfprApCommSyslogClientName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientName.setDescription("Cisco Firepower comm:SyslogClient:name managed object property")
_CfprApCommSyslogClientSeverity_Type = CfprApCommSyslogSeverity
_CfprApCommSyslogClientSeverity_Object = MibTableColumn
cfprApCommSyslogClientSeverity = _CfprApCommSyslogClientSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 17, 1, 8),
    _CfprApCommSyslogClientSeverity_Type()
)
cfprApCommSyslogClientSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogClientSeverity.setDescription("Cisco Firepower comm:SyslogClient:severity managed object property")
_CfprApCommSyslogConsoleTable_Object = MibTable
cfprApCommSyslogConsoleTable = _CfprApCommSyslogConsoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18)
)
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleTable.setDescription("Cisco Firepower comm:SyslogConsole managed object table")
_CfprApCommSyslogConsoleEntry_Object = MibTableRow
cfprApCommSyslogConsoleEntry = _CfprApCommSyslogConsoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1)
)
cfprApCommSyslogConsoleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSyslogConsoleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleEntry.setDescription("Entry for the cfprApCommSyslogConsoleTable table.")
_CfprApCommSyslogConsoleInstanceId_Type = CfprApManagedObjectId
_CfprApCommSyslogConsoleInstanceId_Object = MibTableColumn
cfprApCommSyslogConsoleInstanceId = _CfprApCommSyslogConsoleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1, 1),
    _CfprApCommSyslogConsoleInstanceId_Type()
)
cfprApCommSyslogConsoleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSyslogConsoleDn_Type = CfprApManagedObjectDn
_CfprApCommSyslogConsoleDn_Object = MibTableColumn
cfprApCommSyslogConsoleDn = _CfprApCommSyslogConsoleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1, 2),
    _CfprApCommSyslogConsoleDn_Type()
)
cfprApCommSyslogConsoleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleDn.setDescription("Cisco Firepower comm:SyslogConsole:dn managed object property")
_CfprApCommSyslogConsoleRn_Type = SnmpAdminString
_CfprApCommSyslogConsoleRn_Object = MibTableColumn
cfprApCommSyslogConsoleRn = _CfprApCommSyslogConsoleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1, 3),
    _CfprApCommSyslogConsoleRn_Type()
)
cfprApCommSyslogConsoleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleRn.setDescription("Cisco Firepower comm:SyslogConsole:rn managed object property")
_CfprApCommSyslogConsoleAdminState_Type = CfprApCommSyslogAdminState
_CfprApCommSyslogConsoleAdminState_Object = MibTableColumn
cfprApCommSyslogConsoleAdminState = _CfprApCommSyslogConsoleAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1, 4),
    _CfprApCommSyslogConsoleAdminState_Type()
)
cfprApCommSyslogConsoleAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleAdminState.setDescription("Cisco Firepower comm:SyslogConsole:adminState managed object property")
_CfprApCommSyslogConsoleDescr_Type = SnmpAdminString
_CfprApCommSyslogConsoleDescr_Object = MibTableColumn
cfprApCommSyslogConsoleDescr = _CfprApCommSyslogConsoleDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1, 5),
    _CfprApCommSyslogConsoleDescr_Type()
)
cfprApCommSyslogConsoleDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleDescr.setDescription("Cisco Firepower comm:SyslogConsole:descr managed object property")
_CfprApCommSyslogConsoleName_Type = SnmpAdminString
_CfprApCommSyslogConsoleName_Object = MibTableColumn
cfprApCommSyslogConsoleName = _CfprApCommSyslogConsoleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1, 6),
    _CfprApCommSyslogConsoleName_Type()
)
cfprApCommSyslogConsoleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleName.setDescription("Cisco Firepower comm:SyslogConsole:name managed object property")
_CfprApCommSyslogConsoleSeverity_Type = CfprApCommSyslogRestrictedSeverity
_CfprApCommSyslogConsoleSeverity_Object = MibTableColumn
cfprApCommSyslogConsoleSeverity = _CfprApCommSyslogConsoleSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 18, 1, 7),
    _CfprApCommSyslogConsoleSeverity_Type()
)
cfprApCommSyslogConsoleSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogConsoleSeverity.setDescription("Cisco Firepower comm:SyslogConsole:severity managed object property")
_CfprApCommSyslogFileTable_Object = MibTable
cfprApCommSyslogFileTable = _CfprApCommSyslogFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19)
)
if mibBuilder.loadTexts:
    cfprApCommSyslogFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileTable.setDescription("Cisco Firepower comm:SyslogFile managed object table")
_CfprApCommSyslogFileEntry_Object = MibTableRow
cfprApCommSyslogFileEntry = _CfprApCommSyslogFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1)
)
cfprApCommSyslogFileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSyslogFileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSyslogFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileEntry.setDescription("Entry for the cfprApCommSyslogFileTable table.")
_CfprApCommSyslogFileInstanceId_Type = CfprApManagedObjectId
_CfprApCommSyslogFileInstanceId_Object = MibTableColumn
cfprApCommSyslogFileInstanceId = _CfprApCommSyslogFileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 1),
    _CfprApCommSyslogFileInstanceId_Type()
)
cfprApCommSyslogFileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSyslogFileDn_Type = CfprApManagedObjectDn
_CfprApCommSyslogFileDn_Object = MibTableColumn
cfprApCommSyslogFileDn = _CfprApCommSyslogFileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 2),
    _CfprApCommSyslogFileDn_Type()
)
cfprApCommSyslogFileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileDn.setDescription("Cisco Firepower comm:SyslogFile:dn managed object property")
_CfprApCommSyslogFileRn_Type = SnmpAdminString
_CfprApCommSyslogFileRn_Object = MibTableColumn
cfprApCommSyslogFileRn = _CfprApCommSyslogFileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 3),
    _CfprApCommSyslogFileRn_Type()
)
cfprApCommSyslogFileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileRn.setDescription("Cisco Firepower comm:SyslogFile:rn managed object property")
_CfprApCommSyslogFileAdminState_Type = CfprApCommSyslogAdminState
_CfprApCommSyslogFileAdminState_Object = MibTableColumn
cfprApCommSyslogFileAdminState = _CfprApCommSyslogFileAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 4),
    _CfprApCommSyslogFileAdminState_Type()
)
cfprApCommSyslogFileAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileAdminState.setDescription("Cisco Firepower comm:SyslogFile:adminState managed object property")
_CfprApCommSyslogFileDescr_Type = SnmpAdminString
_CfprApCommSyslogFileDescr_Object = MibTableColumn
cfprApCommSyslogFileDescr = _CfprApCommSyslogFileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 5),
    _CfprApCommSyslogFileDescr_Type()
)
cfprApCommSyslogFileDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileDescr.setDescription("Cisco Firepower comm:SyslogFile:descr managed object property")
_CfprApCommSyslogFileName_Type = SnmpAdminString
_CfprApCommSyslogFileName_Object = MibTableColumn
cfprApCommSyslogFileName = _CfprApCommSyslogFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 6),
    _CfprApCommSyslogFileName_Type()
)
cfprApCommSyslogFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileName.setDescription("Cisco Firepower comm:SyslogFile:name managed object property")
_CfprApCommSyslogFileSeverity_Type = CfprApCommSyslogSeverity
_CfprApCommSyslogFileSeverity_Object = MibTableColumn
cfprApCommSyslogFileSeverity = _CfprApCommSyslogFileSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 7),
    _CfprApCommSyslogFileSeverity_Type()
)
cfprApCommSyslogFileSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileSeverity.setDescription("Cisco Firepower comm:SyslogFile:severity managed object property")
_CfprApCommSyslogFileSize_Type = CfprApCommSyslogFileSize
_CfprApCommSyslogFileSize_Object = MibTableColumn
cfprApCommSyslogFileSize = _CfprApCommSyslogFileSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 19, 1, 8),
    _CfprApCommSyslogFileSize_Type()
)
cfprApCommSyslogFileSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogFileSize.setDescription("Cisco Firepower comm:SyslogFile:size managed object property")
_CfprApCommSyslogMonitorTable_Object = MibTable
cfprApCommSyslogMonitorTable = _CfprApCommSyslogMonitorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20)
)
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorTable.setDescription("Cisco Firepower comm:SyslogMonitor managed object table")
_CfprApCommSyslogMonitorEntry_Object = MibTableRow
cfprApCommSyslogMonitorEntry = _CfprApCommSyslogMonitorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1)
)
cfprApCommSyslogMonitorEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSyslogMonitorInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorEntry.setDescription("Entry for the cfprApCommSyslogMonitorTable table.")
_CfprApCommSyslogMonitorInstanceId_Type = CfprApManagedObjectId
_CfprApCommSyslogMonitorInstanceId_Object = MibTableColumn
cfprApCommSyslogMonitorInstanceId = _CfprApCommSyslogMonitorInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1, 1),
    _CfprApCommSyslogMonitorInstanceId_Type()
)
cfprApCommSyslogMonitorInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSyslogMonitorDn_Type = CfprApManagedObjectDn
_CfprApCommSyslogMonitorDn_Object = MibTableColumn
cfprApCommSyslogMonitorDn = _CfprApCommSyslogMonitorDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1, 2),
    _CfprApCommSyslogMonitorDn_Type()
)
cfprApCommSyslogMonitorDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorDn.setDescription("Cisco Firepower comm:SyslogMonitor:dn managed object property")
_CfprApCommSyslogMonitorRn_Type = SnmpAdminString
_CfprApCommSyslogMonitorRn_Object = MibTableColumn
cfprApCommSyslogMonitorRn = _CfprApCommSyslogMonitorRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1, 3),
    _CfprApCommSyslogMonitorRn_Type()
)
cfprApCommSyslogMonitorRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorRn.setDescription("Cisco Firepower comm:SyslogMonitor:rn managed object property")
_CfprApCommSyslogMonitorAdminState_Type = CfprApCommSyslogAdminState
_CfprApCommSyslogMonitorAdminState_Object = MibTableColumn
cfprApCommSyslogMonitorAdminState = _CfprApCommSyslogMonitorAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1, 4),
    _CfprApCommSyslogMonitorAdminState_Type()
)
cfprApCommSyslogMonitorAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorAdminState.setDescription("Cisco Firepower comm:SyslogMonitor:adminState managed object property")
_CfprApCommSyslogMonitorDescr_Type = SnmpAdminString
_CfprApCommSyslogMonitorDescr_Object = MibTableColumn
cfprApCommSyslogMonitorDescr = _CfprApCommSyslogMonitorDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1, 5),
    _CfprApCommSyslogMonitorDescr_Type()
)
cfprApCommSyslogMonitorDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorDescr.setDescription("Cisco Firepower comm:SyslogMonitor:descr managed object property")
_CfprApCommSyslogMonitorName_Type = SnmpAdminString
_CfprApCommSyslogMonitorName_Object = MibTableColumn
cfprApCommSyslogMonitorName = _CfprApCommSyslogMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1, 6),
    _CfprApCommSyslogMonitorName_Type()
)
cfprApCommSyslogMonitorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorName.setDescription("Cisco Firepower comm:SyslogMonitor:name managed object property")
_CfprApCommSyslogMonitorSeverity_Type = CfprApCommSyslogSeverity
_CfprApCommSyslogMonitorSeverity_Object = MibTableColumn
cfprApCommSyslogMonitorSeverity = _CfprApCommSyslogMonitorSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 20, 1, 7),
    _CfprApCommSyslogMonitorSeverity_Type()
)
cfprApCommSyslogMonitorSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogMonitorSeverity.setDescription("Cisco Firepower comm:SyslogMonitor:severity managed object property")
_CfprApCommSyslogSourceTable_Object = MibTable
cfprApCommSyslogSourceTable = _CfprApCommSyslogSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21)
)
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceTable.setDescription("Cisco Firepower comm:SyslogSource managed object table")
_CfprApCommSyslogSourceEntry_Object = MibTableRow
cfprApCommSyslogSourceEntry = _CfprApCommSyslogSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1)
)
cfprApCommSyslogSourceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommSyslogSourceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceEntry.setDescription("Entry for the cfprApCommSyslogSourceTable table.")
_CfprApCommSyslogSourceInstanceId_Type = CfprApManagedObjectId
_CfprApCommSyslogSourceInstanceId_Object = MibTableColumn
cfprApCommSyslogSourceInstanceId = _CfprApCommSyslogSourceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 1),
    _CfprApCommSyslogSourceInstanceId_Type()
)
cfprApCommSyslogSourceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommSyslogSourceDn_Type = CfprApManagedObjectDn
_CfprApCommSyslogSourceDn_Object = MibTableColumn
cfprApCommSyslogSourceDn = _CfprApCommSyslogSourceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 2),
    _CfprApCommSyslogSourceDn_Type()
)
cfprApCommSyslogSourceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceDn.setDescription("Cisco Firepower comm:SyslogSource:dn managed object property")
_CfprApCommSyslogSourceRn_Type = SnmpAdminString
_CfprApCommSyslogSourceRn_Object = MibTableColumn
cfprApCommSyslogSourceRn = _CfprApCommSyslogSourceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 3),
    _CfprApCommSyslogSourceRn_Type()
)
cfprApCommSyslogSourceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceRn.setDescription("Cisco Firepower comm:SyslogSource:rn managed object property")
_CfprApCommSyslogSourceAudits_Type = CfprApCommSyslogSourceAudits
_CfprApCommSyslogSourceAudits_Object = MibTableColumn
cfprApCommSyslogSourceAudits = _CfprApCommSyslogSourceAudits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 4),
    _CfprApCommSyslogSourceAudits_Type()
)
cfprApCommSyslogSourceAudits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceAudits.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceAudits.setDescription("Cisco Firepower comm:SyslogSource:audits managed object property")
_CfprApCommSyslogSourceDescr_Type = SnmpAdminString
_CfprApCommSyslogSourceDescr_Object = MibTableColumn
cfprApCommSyslogSourceDescr = _CfprApCommSyslogSourceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 5),
    _CfprApCommSyslogSourceDescr_Type()
)
cfprApCommSyslogSourceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceDescr.setDescription("Cisco Firepower comm:SyslogSource:descr managed object property")
_CfprApCommSyslogSourceEvents_Type = CfprApCommSyslogSourceEvents
_CfprApCommSyslogSourceEvents_Object = MibTableColumn
cfprApCommSyslogSourceEvents = _CfprApCommSyslogSourceEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 6),
    _CfprApCommSyslogSourceEvents_Type()
)
cfprApCommSyslogSourceEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceEvents.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceEvents.setDescription("Cisco Firepower comm:SyslogSource:events managed object property")
_CfprApCommSyslogSourceFaults_Type = CfprApCommSyslogSourceFaults
_CfprApCommSyslogSourceFaults_Object = MibTableColumn
cfprApCommSyslogSourceFaults = _CfprApCommSyslogSourceFaults_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 7),
    _CfprApCommSyslogSourceFaults_Type()
)
cfprApCommSyslogSourceFaults.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceFaults.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceFaults.setDescription("Cisco Firepower comm:SyslogSource:faults managed object property")
_CfprApCommSyslogSourceName_Type = SnmpAdminString
_CfprApCommSyslogSourceName_Object = MibTableColumn
cfprApCommSyslogSourceName = _CfprApCommSyslogSourceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 21, 1, 8),
    _CfprApCommSyslogSourceName_Type()
)
cfprApCommSyslogSourceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommSyslogSourceName.setDescription("Cisco Firepower comm:SyslogSource:name managed object property")
_CfprApCommTelnetTable_Object = MibTable
cfprApCommTelnetTable = _CfprApCommTelnetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22)
)
if mibBuilder.loadTexts:
    cfprApCommTelnetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetTable.setDescription("Cisco Firepower comm:Telnet managed object table")
_CfprApCommTelnetEntry_Object = MibTableRow
cfprApCommTelnetEntry = _CfprApCommTelnetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1)
)
cfprApCommTelnetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommTelnetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommTelnetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetEntry.setDescription("Entry for the cfprApCommTelnetTable table.")
_CfprApCommTelnetInstanceId_Type = CfprApManagedObjectId
_CfprApCommTelnetInstanceId_Object = MibTableColumn
cfprApCommTelnetInstanceId = _CfprApCommTelnetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 1),
    _CfprApCommTelnetInstanceId_Type()
)
cfprApCommTelnetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommTelnetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommTelnetDn_Type = CfprApManagedObjectDn
_CfprApCommTelnetDn_Object = MibTableColumn
cfprApCommTelnetDn = _CfprApCommTelnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 2),
    _CfprApCommTelnetDn_Type()
)
cfprApCommTelnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetDn.setDescription("Cisco Firepower comm:Telnet:dn managed object property")
_CfprApCommTelnetRn_Type = SnmpAdminString
_CfprApCommTelnetRn_Object = MibTableColumn
cfprApCommTelnetRn = _CfprApCommTelnetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 3),
    _CfprApCommTelnetRn_Type()
)
cfprApCommTelnetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetRn.setDescription("Cisco Firepower comm:Telnet:rn managed object property")
_CfprApCommTelnetAdminState_Type = CfprApCommAdminState
_CfprApCommTelnetAdminState_Object = MibTableColumn
cfprApCommTelnetAdminState = _CfprApCommTelnetAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 4),
    _CfprApCommTelnetAdminState_Type()
)
cfprApCommTelnetAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetAdminState.setDescription("Cisco Firepower comm:Telnet:adminState managed object property")
_CfprApCommTelnetDescr_Type = SnmpAdminString
_CfprApCommTelnetDescr_Object = MibTableColumn
cfprApCommTelnetDescr = _CfprApCommTelnetDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 5),
    _CfprApCommTelnetDescr_Type()
)
cfprApCommTelnetDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetDescr.setDescription("Cisco Firepower comm:Telnet:descr managed object property")
_CfprApCommTelnetIntId_Type = SnmpAdminString
_CfprApCommTelnetIntId_Object = MibTableColumn
cfprApCommTelnetIntId = _CfprApCommTelnetIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 6),
    _CfprApCommTelnetIntId_Type()
)
cfprApCommTelnetIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetIntId.setDescription("Cisco Firepower comm:Telnet:intId managed object property")
_CfprApCommTelnetName_Type = SnmpAdminString
_CfprApCommTelnetName_Object = MibTableColumn
cfprApCommTelnetName = _CfprApCommTelnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 7),
    _CfprApCommTelnetName_Type()
)
cfprApCommTelnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetName.setDescription("Cisco Firepower comm:Telnet:name managed object property")
_CfprApCommTelnetOperPort_Type = Gauge32
_CfprApCommTelnetOperPort_Object = MibTableColumn
cfprApCommTelnetOperPort = _CfprApCommTelnetOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 8),
    _CfprApCommTelnetOperPort_Type()
)
cfprApCommTelnetOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetOperPort.setDescription("Cisco Firepower comm:Telnet:operPort managed object property")
_CfprApCommTelnetPolicyLevel_Type = Gauge32
_CfprApCommTelnetPolicyLevel_Object = MibTableColumn
cfprApCommTelnetPolicyLevel = _CfprApCommTelnetPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 9),
    _CfprApCommTelnetPolicyLevel_Type()
)
cfprApCommTelnetPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetPolicyLevel.setDescription("Cisco Firepower comm:Telnet:policyLevel managed object property")
_CfprApCommTelnetPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommTelnetPolicyOwner_Object = MibTableColumn
cfprApCommTelnetPolicyOwner = _CfprApCommTelnetPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 10),
    _CfprApCommTelnetPolicyOwner_Type()
)
cfprApCommTelnetPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetPolicyOwner.setDescription("Cisco Firepower comm:Telnet:policyOwner managed object property")
_CfprApCommTelnetPort_Type = Gauge32
_CfprApCommTelnetPort_Object = MibTableColumn
cfprApCommTelnetPort = _CfprApCommTelnetPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 11),
    _CfprApCommTelnetPort_Type()
)
cfprApCommTelnetPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetPort.setDescription("Cisco Firepower comm:Telnet:port managed object property")
_CfprApCommTelnetProto_Type = CfprApCommShellProto
_CfprApCommTelnetProto_Object = MibTableColumn
cfprApCommTelnetProto = _CfprApCommTelnetProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 22, 1, 12),
    _CfprApCommTelnetProto_Type()
)
cfprApCommTelnetProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommTelnetProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommTelnetProto.setDescription("Cisco Firepower comm:Telnet:proto managed object property")
_CfprApCommWebChannelTable_Object = MibTable
cfprApCommWebChannelTable = _CfprApCommWebChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23)
)
if mibBuilder.loadTexts:
    cfprApCommWebChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelTable.setDescription("Cisco Firepower comm:WebChannel managed object table")
_CfprApCommWebChannelEntry_Object = MibTableRow
cfprApCommWebChannelEntry = _CfprApCommWebChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1)
)
cfprApCommWebChannelEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommWebChannelInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommWebChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelEntry.setDescription("Entry for the cfprApCommWebChannelTable table.")
_CfprApCommWebChannelInstanceId_Type = CfprApManagedObjectId
_CfprApCommWebChannelInstanceId_Object = MibTableColumn
cfprApCommWebChannelInstanceId = _CfprApCommWebChannelInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 1),
    _CfprApCommWebChannelInstanceId_Type()
)
cfprApCommWebChannelInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommWebChannelInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommWebChannelDn_Type = CfprApManagedObjectDn
_CfprApCommWebChannelDn_Object = MibTableColumn
cfprApCommWebChannelDn = _CfprApCommWebChannelDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 2),
    _CfprApCommWebChannelDn_Type()
)
cfprApCommWebChannelDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelDn.setDescription("Cisco Firepower comm:WebChannel:dn managed object property")
_CfprApCommWebChannelRn_Type = SnmpAdminString
_CfprApCommWebChannelRn_Object = MibTableColumn
cfprApCommWebChannelRn = _CfprApCommWebChannelRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 3),
    _CfprApCommWebChannelRn_Type()
)
cfprApCommWebChannelRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelRn.setDescription("Cisco Firepower comm:WebChannel:rn managed object property")
_CfprApCommWebChannelChannelState_Type = CfprApCommChannel
_CfprApCommWebChannelChannelState_Object = MibTableColumn
cfprApCommWebChannelChannelState = _CfprApCommWebChannelChannelState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 4),
    _CfprApCommWebChannelChannelState_Type()
)
cfprApCommWebChannelChannelState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelChannelState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelChannelState.setDescription("Cisco Firepower comm:WebChannel:channelState managed object property")
_CfprApCommWebChannelDescr_Type = SnmpAdminString
_CfprApCommWebChannelDescr_Object = MibTableColumn
cfprApCommWebChannelDescr = _CfprApCommWebChannelDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 5),
    _CfprApCommWebChannelDescr_Type()
)
cfprApCommWebChannelDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelDescr.setDescription("Cisco Firepower comm:WebChannel:descr managed object property")
_CfprApCommWebChannelIntId_Type = SnmpAdminString
_CfprApCommWebChannelIntId_Object = MibTableColumn
cfprApCommWebChannelIntId = _CfprApCommWebChannelIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 6),
    _CfprApCommWebChannelIntId_Type()
)
cfprApCommWebChannelIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelIntId.setDescription("Cisco Firepower comm:WebChannel:intId managed object property")
_CfprApCommWebChannelName_Type = SnmpAdminString
_CfprApCommWebChannelName_Object = MibTableColumn
cfprApCommWebChannelName = _CfprApCommWebChannelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 7),
    _CfprApCommWebChannelName_Type()
)
cfprApCommWebChannelName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelName.setDescription("Cisco Firepower comm:WebChannel:name managed object property")
_CfprApCommWebChannelPolicyLevel_Type = Gauge32
_CfprApCommWebChannelPolicyLevel_Object = MibTableColumn
cfprApCommWebChannelPolicyLevel = _CfprApCommWebChannelPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 8),
    _CfprApCommWebChannelPolicyLevel_Type()
)
cfprApCommWebChannelPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelPolicyLevel.setDescription("Cisco Firepower comm:WebChannel:policyLevel managed object property")
_CfprApCommWebChannelPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommWebChannelPolicyOwner_Object = MibTableColumn
cfprApCommWebChannelPolicyOwner = _CfprApCommWebChannelPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 23, 1, 9),
    _CfprApCommWebChannelPolicyOwner_Type()
)
cfprApCommWebChannelPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebChannelPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebChannelPolicyOwner.setDescription("Cisco Firepower comm:WebChannel:policyOwner managed object property")
_CfprApCommWebSvcLimitsTable_Object = MibTable
cfprApCommWebSvcLimitsTable = _CfprApCommWebSvcLimitsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24)
)
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsTable.setDescription("Cisco Firepower comm:WebSvcLimits managed object table")
_CfprApCommWebSvcLimitsEntry_Object = MibTableRow
cfprApCommWebSvcLimitsEntry = _CfprApCommWebSvcLimitsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1)
)
cfprApCommWebSvcLimitsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommWebSvcLimitsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsEntry.setDescription("Entry for the cfprApCommWebSvcLimitsTable table.")
_CfprApCommWebSvcLimitsInstanceId_Type = CfprApManagedObjectId
_CfprApCommWebSvcLimitsInstanceId_Object = MibTableColumn
cfprApCommWebSvcLimitsInstanceId = _CfprApCommWebSvcLimitsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 1),
    _CfprApCommWebSvcLimitsInstanceId_Type()
)
cfprApCommWebSvcLimitsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommWebSvcLimitsDn_Type = CfprApManagedObjectDn
_CfprApCommWebSvcLimitsDn_Object = MibTableColumn
cfprApCommWebSvcLimitsDn = _CfprApCommWebSvcLimitsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 2),
    _CfprApCommWebSvcLimitsDn_Type()
)
cfprApCommWebSvcLimitsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsDn.setDescription("Cisco Firepower comm:WebSvcLimits:dn managed object property")
_CfprApCommWebSvcLimitsRn_Type = SnmpAdminString
_CfprApCommWebSvcLimitsRn_Object = MibTableColumn
cfprApCommWebSvcLimitsRn = _CfprApCommWebSvcLimitsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 3),
    _CfprApCommWebSvcLimitsRn_Type()
)
cfprApCommWebSvcLimitsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsRn.setDescription("Cisco Firepower comm:WebSvcLimits:rn managed object property")
_CfprApCommWebSvcLimitsDescr_Type = SnmpAdminString
_CfprApCommWebSvcLimitsDescr_Object = MibTableColumn
cfprApCommWebSvcLimitsDescr = _CfprApCommWebSvcLimitsDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 4),
    _CfprApCommWebSvcLimitsDescr_Type()
)
cfprApCommWebSvcLimitsDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsDescr.setDescription("Cisco Firepower comm:WebSvcLimits:descr managed object property")
_CfprApCommWebSvcLimitsIntId_Type = SnmpAdminString
_CfprApCommWebSvcLimitsIntId_Object = MibTableColumn
cfprApCommWebSvcLimitsIntId = _CfprApCommWebSvcLimitsIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 5),
    _CfprApCommWebSvcLimitsIntId_Type()
)
cfprApCommWebSvcLimitsIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsIntId.setDescription("Cisco Firepower comm:WebSvcLimits:intId managed object property")
_CfprApCommWebSvcLimitsName_Type = SnmpAdminString
_CfprApCommWebSvcLimitsName_Object = MibTableColumn
cfprApCommWebSvcLimitsName = _CfprApCommWebSvcLimitsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 6),
    _CfprApCommWebSvcLimitsName_Type()
)
cfprApCommWebSvcLimitsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsName.setDescription("Cisco Firepower comm:WebSvcLimits:name managed object property")
_CfprApCommWebSvcLimitsPolicyLevel_Type = Gauge32
_CfprApCommWebSvcLimitsPolicyLevel_Object = MibTableColumn
cfprApCommWebSvcLimitsPolicyLevel = _CfprApCommWebSvcLimitsPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 7),
    _CfprApCommWebSvcLimitsPolicyLevel_Type()
)
cfprApCommWebSvcLimitsPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsPolicyLevel.setDescription("Cisco Firepower comm:WebSvcLimits:policyLevel managed object property")
_CfprApCommWebSvcLimitsPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommWebSvcLimitsPolicyOwner_Object = MibTableColumn
cfprApCommWebSvcLimitsPolicyOwner = _CfprApCommWebSvcLimitsPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 8),
    _CfprApCommWebSvcLimitsPolicyOwner_Type()
)
cfprApCommWebSvcLimitsPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsPolicyOwner.setDescription("Cisco Firepower comm:WebSvcLimits:policyOwner managed object property")
_CfprApCommWebSvcLimitsSessionsPerUser_Type = Gauge32
_CfprApCommWebSvcLimitsSessionsPerUser_Object = MibTableColumn
cfprApCommWebSvcLimitsSessionsPerUser = _CfprApCommWebSvcLimitsSessionsPerUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 9),
    _CfprApCommWebSvcLimitsSessionsPerUser_Type()
)
cfprApCommWebSvcLimitsSessionsPerUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsSessionsPerUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsSessionsPerUser.setDescription("Cisco Firepower comm:WebSvcLimits:sessionsPerUser managed object property")
_CfprApCommWebSvcLimitsTotalSessions_Type = Gauge32
_CfprApCommWebSvcLimitsTotalSessions_Object = MibTableColumn
cfprApCommWebSvcLimitsTotalSessions = _CfprApCommWebSvcLimitsTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 24, 1, 10),
    _CfprApCommWebSvcLimitsTotalSessions_Type()
)
cfprApCommWebSvcLimitsTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWebSvcLimitsTotalSessions.setDescription("Cisco Firepower comm:WebSvcLimits:totalSessions managed object property")
_CfprApCommWsmanTable_Object = MibTable
cfprApCommWsmanTable = _CfprApCommWsmanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25)
)
if mibBuilder.loadTexts:
    cfprApCommWsmanTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanTable.setDescription("Cisco Firepower comm:Wsman managed object table")
_CfprApCommWsmanEntry_Object = MibTableRow
cfprApCommWsmanEntry = _CfprApCommWsmanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1)
)
cfprApCommWsmanEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-COMM-MIB", "cfprApCommWsmanInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApCommWsmanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanEntry.setDescription("Entry for the cfprApCommWsmanTable table.")
_CfprApCommWsmanInstanceId_Type = CfprApManagedObjectId
_CfprApCommWsmanInstanceId_Object = MibTableColumn
cfprApCommWsmanInstanceId = _CfprApCommWsmanInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 1),
    _CfprApCommWsmanInstanceId_Type()
)
cfprApCommWsmanInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApCommWsmanInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApCommWsmanDn_Type = CfprApManagedObjectDn
_CfprApCommWsmanDn_Object = MibTableColumn
cfprApCommWsmanDn = _CfprApCommWsmanDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 2),
    _CfprApCommWsmanDn_Type()
)
cfprApCommWsmanDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanDn.setDescription("Cisco Firepower comm:Wsman:dn managed object property")
_CfprApCommWsmanRn_Type = SnmpAdminString
_CfprApCommWsmanRn_Object = MibTableColumn
cfprApCommWsmanRn = _CfprApCommWsmanRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 3),
    _CfprApCommWsmanRn_Type()
)
cfprApCommWsmanRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanRn.setDescription("Cisco Firepower comm:Wsman:rn managed object property")
_CfprApCommWsmanAdminState_Type = CfprApCommAdminState
_CfprApCommWsmanAdminState_Object = MibTableColumn
cfprApCommWsmanAdminState = _CfprApCommWsmanAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 4),
    _CfprApCommWsmanAdminState_Type()
)
cfprApCommWsmanAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanAdminState.setDescription("Cisco Firepower comm:Wsman:adminState managed object property")
_CfprApCommWsmanDescr_Type = SnmpAdminString
_CfprApCommWsmanDescr_Object = MibTableColumn
cfprApCommWsmanDescr = _CfprApCommWsmanDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 5),
    _CfprApCommWsmanDescr_Type()
)
cfprApCommWsmanDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanDescr.setDescription("Cisco Firepower comm:Wsman:descr managed object property")
_CfprApCommWsmanIntId_Type = SnmpAdminString
_CfprApCommWsmanIntId_Object = MibTableColumn
cfprApCommWsmanIntId = _CfprApCommWsmanIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 6),
    _CfprApCommWsmanIntId_Type()
)
cfprApCommWsmanIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanIntId.setDescription("Cisco Firepower comm:Wsman:intId managed object property")
_CfprApCommWsmanName_Type = SnmpAdminString
_CfprApCommWsmanName_Object = MibTableColumn
cfprApCommWsmanName = _CfprApCommWsmanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 7),
    _CfprApCommWsmanName_Type()
)
cfprApCommWsmanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanName.setDescription("Cisco Firepower comm:Wsman:name managed object property")
_CfprApCommWsmanOperPort_Type = Gauge32
_CfprApCommWsmanOperPort_Object = MibTableColumn
cfprApCommWsmanOperPort = _CfprApCommWsmanOperPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 8),
    _CfprApCommWsmanOperPort_Type()
)
cfprApCommWsmanOperPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanOperPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanOperPort.setDescription("Cisco Firepower comm:Wsman:operPort managed object property")
_CfprApCommWsmanPolicyLevel_Type = Gauge32
_CfprApCommWsmanPolicyLevel_Object = MibTableColumn
cfprApCommWsmanPolicyLevel = _CfprApCommWsmanPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 9),
    _CfprApCommWsmanPolicyLevel_Type()
)
cfprApCommWsmanPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanPolicyLevel.setDescription("Cisco Firepower comm:Wsman:policyLevel managed object property")
_CfprApCommWsmanPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApCommWsmanPolicyOwner_Object = MibTableColumn
cfprApCommWsmanPolicyOwner = _CfprApCommWsmanPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 10),
    _CfprApCommWsmanPolicyOwner_Type()
)
cfprApCommWsmanPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanPolicyOwner.setDescription("Cisco Firepower comm:Wsman:policyOwner managed object property")
_CfprApCommWsmanPort_Type = Gauge32
_CfprApCommWsmanPort_Object = MibTableColumn
cfprApCommWsmanPort = _CfprApCommWsmanPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 11),
    _CfprApCommWsmanPort_Type()
)
cfprApCommWsmanPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanPort.setDescription("Cisco Firepower comm:Wsman:port managed object property")
_CfprApCommWsmanProto_Type = CfprApCommWebProto
_CfprApCommWsmanProto_Object = MibTableColumn
cfprApCommWsmanProto = _CfprApCommWsmanProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 11, 25, 1, 12),
    _CfprApCommWsmanProto_Type()
)
cfprApCommWsmanProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApCommWsmanProto.setStatus("current")
if mibBuilder.loadTexts:
    cfprApCommWsmanProto.setDescription("Cisco Firepower comm:Wsman:proto managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-COMM-MIB",
    **{"cfprApCommObjects": cfprApCommObjects,
       "cfprApCommDateTimeTable": cfprApCommDateTimeTable,
       "cfprApCommDateTimeEntry": cfprApCommDateTimeEntry,
       "cfprApCommDateTimeInstanceId": cfprApCommDateTimeInstanceId,
       "cfprApCommDateTimeDn": cfprApCommDateTimeDn,
       "cfprApCommDateTimeRn": cfprApCommDateTimeRn,
       "cfprApCommDateTimeAdminState": cfprApCommDateTimeAdminState,
       "cfprApCommDateTimeConfigState": cfprApCommDateTimeConfigState,
       "cfprApCommDateTimeDate": cfprApCommDateTimeDate,
       "cfprApCommDateTimeDescr": cfprApCommDateTimeDescr,
       "cfprApCommDateTimeIntId": cfprApCommDateTimeIntId,
       "cfprApCommDateTimeName": cfprApCommDateTimeName,
       "cfprApCommDateTimeOperPort": cfprApCommDateTimeOperPort,
       "cfprApCommDateTimeOperTimezone": cfprApCommDateTimeOperTimezone,
       "cfprApCommDateTimePolicyLevel": cfprApCommDateTimePolicyLevel,
       "cfprApCommDateTimePolicyOwner": cfprApCommDateTimePolicyOwner,
       "cfprApCommDateTimePort": cfprApCommDateTimePort,
       "cfprApCommDateTimeProto": cfprApCommDateTimeProto,
       "cfprApCommDateTimeTimezone": cfprApCommDateTimeTimezone,
       "cfprApCommDnsTable": cfprApCommDnsTable,
       "cfprApCommDnsEntry": cfprApCommDnsEntry,
       "cfprApCommDnsInstanceId": cfprApCommDnsInstanceId,
       "cfprApCommDnsDn": cfprApCommDnsDn,
       "cfprApCommDnsRn": cfprApCommDnsRn,
       "cfprApCommDnsAdminState": cfprApCommDnsAdminState,
       "cfprApCommDnsDescr": cfprApCommDnsDescr,
       "cfprApCommDnsDomain": cfprApCommDnsDomain,
       "cfprApCommDnsIntId": cfprApCommDnsIntId,
       "cfprApCommDnsName": cfprApCommDnsName,
       "cfprApCommDnsOperPort": cfprApCommDnsOperPort,
       "cfprApCommDnsPolicyLevel": cfprApCommDnsPolicyLevel,
       "cfprApCommDnsPolicyOwner": cfprApCommDnsPolicyOwner,
       "cfprApCommDnsPort": cfprApCommDnsPort,
       "cfprApCommDnsProto": cfprApCommDnsProto,
       "cfprApCommDnsProviderTable": cfprApCommDnsProviderTable,
       "cfprApCommDnsProviderEntry": cfprApCommDnsProviderEntry,
       "cfprApCommDnsProviderInstanceId": cfprApCommDnsProviderInstanceId,
       "cfprApCommDnsProviderDn": cfprApCommDnsProviderDn,
       "cfprApCommDnsProviderRn": cfprApCommDnsProviderRn,
       "cfprApCommDnsProviderAdminState": cfprApCommDnsProviderAdminState,
       "cfprApCommDnsProviderDescr": cfprApCommDnsProviderDescr,
       "cfprApCommDnsProviderHostname": cfprApCommDnsProviderHostname,
       "cfprApCommDnsProviderName": cfprApCommDnsProviderName,
       "cfprApCommEvtChannelTable": cfprApCommEvtChannelTable,
       "cfprApCommEvtChannelEntry": cfprApCommEvtChannelEntry,
       "cfprApCommEvtChannelInstanceId": cfprApCommEvtChannelInstanceId,
       "cfprApCommEvtChannelDn": cfprApCommEvtChannelDn,
       "cfprApCommEvtChannelRn": cfprApCommEvtChannelRn,
       "cfprApCommEvtChannelChannelState": cfprApCommEvtChannelChannelState,
       "cfprApCommEvtChannelDescr": cfprApCommEvtChannelDescr,
       "cfprApCommEvtChannelIntId": cfprApCommEvtChannelIntId,
       "cfprApCommEvtChannelName": cfprApCommEvtChannelName,
       "cfprApCommEvtChannelPolicyLevel": cfprApCommEvtChannelPolicyLevel,
       "cfprApCommEvtChannelPolicyOwner": cfprApCommEvtChannelPolicyOwner,
       "cfprApCommHttpsTable": cfprApCommHttpsTable,
       "cfprApCommHttpsEntry": cfprApCommHttpsEntry,
       "cfprApCommHttpsInstanceId": cfprApCommHttpsInstanceId,
       "cfprApCommHttpsDn": cfprApCommHttpsDn,
       "cfprApCommHttpsRn": cfprApCommHttpsRn,
       "cfprApCommHttpsAdminState": cfprApCommHttpsAdminState,
       "cfprApCommHttpsCipherSuite": cfprApCommHttpsCipherSuite,
       "cfprApCommHttpsCipherSuiteMode": cfprApCommHttpsCipherSuiteMode,
       "cfprApCommHttpsDescr": cfprApCommHttpsDescr,
       "cfprApCommHttpsIntId": cfprApCommHttpsIntId,
       "cfprApCommHttpsKeyRing": cfprApCommHttpsKeyRing,
       "cfprApCommHttpsName": cfprApCommHttpsName,
       "cfprApCommHttpsOperPort": cfprApCommHttpsOperPort,
       "cfprApCommHttpsPolicyLevel": cfprApCommHttpsPolicyLevel,
       "cfprApCommHttpsPolicyOwner": cfprApCommHttpsPolicyOwner,
       "cfprApCommHttpsPort": cfprApCommHttpsPort,
       "cfprApCommHttpsProto": cfprApCommHttpsProto,
       "cfprApCommNtpProviderTable": cfprApCommNtpProviderTable,
       "cfprApCommNtpProviderEntry": cfprApCommNtpProviderEntry,
       "cfprApCommNtpProviderInstanceId": cfprApCommNtpProviderInstanceId,
       "cfprApCommNtpProviderDn": cfprApCommNtpProviderDn,
       "cfprApCommNtpProviderRn": cfprApCommNtpProviderRn,
       "cfprApCommNtpProviderAdminState": cfprApCommNtpProviderAdminState,
       "cfprApCommNtpProviderDescr": cfprApCommNtpProviderDescr,
       "cfprApCommNtpProviderHostname": cfprApCommNtpProviderHostname,
       "cfprApCommNtpProviderName": cfprApCommNtpProviderName,
       "cfprApCommShellSvcLimitsTable": cfprApCommShellSvcLimitsTable,
       "cfprApCommShellSvcLimitsEntry": cfprApCommShellSvcLimitsEntry,
       "cfprApCommShellSvcLimitsInstanceId": cfprApCommShellSvcLimitsInstanceId,
       "cfprApCommShellSvcLimitsDn": cfprApCommShellSvcLimitsDn,
       "cfprApCommShellSvcLimitsRn": cfprApCommShellSvcLimitsRn,
       "cfprApCommShellSvcLimitsDescr": cfprApCommShellSvcLimitsDescr,
       "cfprApCommShellSvcLimitsIntId": cfprApCommShellSvcLimitsIntId,
       "cfprApCommShellSvcLimitsName": cfprApCommShellSvcLimitsName,
       "cfprApCommShellSvcLimitsPolicyLevel": cfprApCommShellSvcLimitsPolicyLevel,
       "cfprApCommShellSvcLimitsPolicyOwner": cfprApCommShellSvcLimitsPolicyOwner,
       "cfprApCommShellSvcLimitsSessionsPerUser": cfprApCommShellSvcLimitsSessionsPerUser,
       "cfprApCommShellSvcLimitsTotalSessions": cfprApCommShellSvcLimitsTotalSessions,
       "cfprApCommSnmpTable": cfprApCommSnmpTable,
       "cfprApCommSnmpEntry": cfprApCommSnmpEntry,
       "cfprApCommSnmpInstanceId": cfprApCommSnmpInstanceId,
       "cfprApCommSnmpDn": cfprApCommSnmpDn,
       "cfprApCommSnmpRn": cfprApCommSnmpRn,
       "cfprApCommSnmpAdminState": cfprApCommSnmpAdminState,
       "cfprApCommSnmpCommunity": cfprApCommSnmpCommunity,
       "cfprApCommSnmpConfigState": cfprApCommSnmpConfigState,
       "cfprApCommSnmpDescr": cfprApCommSnmpDescr,
       "cfprApCommSnmpIntId": cfprApCommSnmpIntId,
       "cfprApCommSnmpIsSetSnmpSecure": cfprApCommSnmpIsSetSnmpSecure,
       "cfprApCommSnmpName": cfprApCommSnmpName,
       "cfprApCommSnmpOperPort": cfprApCommSnmpOperPort,
       "cfprApCommSnmpPolicyLevel": cfprApCommSnmpPolicyLevel,
       "cfprApCommSnmpPolicyOwner": cfprApCommSnmpPolicyOwner,
       "cfprApCommSnmpPort": cfprApCommSnmpPort,
       "cfprApCommSnmpProto": cfprApCommSnmpProto,
       "cfprApCommSnmpSysContact": cfprApCommSnmpSysContact,
       "cfprApCommSnmpSysLocation": cfprApCommSnmpSysLocation,
       "cfprApCommSnmpTrapTable": cfprApCommSnmpTrapTable,
       "cfprApCommSnmpTrapEntry": cfprApCommSnmpTrapEntry,
       "cfprApCommSnmpTrapInstanceId": cfprApCommSnmpTrapInstanceId,
       "cfprApCommSnmpTrapDn": cfprApCommSnmpTrapDn,
       "cfprApCommSnmpTrapRn": cfprApCommSnmpTrapRn,
       "cfprApCommSnmpTrapCommunity": cfprApCommSnmpTrapCommunity,
       "cfprApCommSnmpTrapHostname": cfprApCommSnmpTrapHostname,
       "cfprApCommSnmpTrapNotificationType": cfprApCommSnmpTrapNotificationType,
       "cfprApCommSnmpTrapPort": cfprApCommSnmpTrapPort,
       "cfprApCommSnmpTrapV3Privilege": cfprApCommSnmpTrapV3Privilege,
       "cfprApCommSnmpTrapVersion": cfprApCommSnmpTrapVersion,
       "cfprApCommSnmpUserTable": cfprApCommSnmpUserTable,
       "cfprApCommSnmpUserEntry": cfprApCommSnmpUserEntry,
       "cfprApCommSnmpUserInstanceId": cfprApCommSnmpUserInstanceId,
       "cfprApCommSnmpUserDn": cfprApCommSnmpUserDn,
       "cfprApCommSnmpUserRn": cfprApCommSnmpUserRn,
       "cfprApCommSnmpUserAuth": cfprApCommSnmpUserAuth,
       "cfprApCommSnmpUserConfigState": cfprApCommSnmpUserConfigState,
       "cfprApCommSnmpUserConfigStatusMessage": cfprApCommSnmpUserConfigStatusMessage,
       "cfprApCommSnmpUserDescr": cfprApCommSnmpUserDescr,
       "cfprApCommSnmpUserName": cfprApCommSnmpUserName,
       "cfprApCommSnmpUserPrivPwdSet": cfprApCommSnmpUserPrivPwdSet,
       "cfprApCommSnmpUserPrivpwd": cfprApCommSnmpUserPrivpwd,
       "cfprApCommSnmpUserPwd": cfprApCommSnmpUserPwd,
       "cfprApCommSnmpUserPwdSet": cfprApCommSnmpUserPwdSet,
       "cfprApCommSnmpUserUseAes": cfprApCommSnmpUserUseAes,
       "cfprApCommSshTable": cfprApCommSshTable,
       "cfprApCommSshEntry": cfprApCommSshEntry,
       "cfprApCommSshInstanceId": cfprApCommSshInstanceId,
       "cfprApCommSshDn": cfprApCommSshDn,
       "cfprApCommSshRn": cfprApCommSshRn,
       "cfprApCommSshAdminState": cfprApCommSshAdminState,
       "cfprApCommSshDescr": cfprApCommSshDescr,
       "cfprApCommSshIntId": cfprApCommSshIntId,
       "cfprApCommSshName": cfprApCommSshName,
       "cfprApCommSshOperPort": cfprApCommSshOperPort,
       "cfprApCommSshPolicyLevel": cfprApCommSshPolicyLevel,
       "cfprApCommSshPolicyOwner": cfprApCommSshPolicyOwner,
       "cfprApCommSshPort": cfprApCommSshPort,
       "cfprApCommSshProto": cfprApCommSshProto,
       "cfprApCommSvcEpTable": cfprApCommSvcEpTable,
       "cfprApCommSvcEpEntry": cfprApCommSvcEpEntry,
       "cfprApCommSvcEpInstanceId": cfprApCommSvcEpInstanceId,
       "cfprApCommSvcEpDn": cfprApCommSvcEpDn,
       "cfprApCommSvcEpRn": cfprApCommSvcEpRn,
       "cfprApCommSvcEpConfigState": cfprApCommSvcEpConfigState,
       "cfprApCommSvcEpConfigStatusMessage": cfprApCommSvcEpConfigStatusMessage,
       "cfprApCommSvcEpDescr": cfprApCommSvcEpDescr,
       "cfprApCommSvcEpFsmDescr": cfprApCommSvcEpFsmDescr,
       "cfprApCommSvcEpFsmFlags": cfprApCommSvcEpFsmFlags,
       "cfprApCommSvcEpFsmPrev": cfprApCommSvcEpFsmPrev,
       "cfprApCommSvcEpFsmProgr": cfprApCommSvcEpFsmProgr,
       "cfprApCommSvcEpFsmRmtInvErrCode": cfprApCommSvcEpFsmRmtInvErrCode,
       "cfprApCommSvcEpFsmRmtInvErrDescr": cfprApCommSvcEpFsmRmtInvErrDescr,
       "cfprApCommSvcEpFsmRmtInvRslt": cfprApCommSvcEpFsmRmtInvRslt,
       "cfprApCommSvcEpFsmStageDescr": cfprApCommSvcEpFsmStageDescr,
       "cfprApCommSvcEpFsmStamp": cfprApCommSvcEpFsmStamp,
       "cfprApCommSvcEpFsmStatus": cfprApCommSvcEpFsmStatus,
       "cfprApCommSvcEpFsmTry": cfprApCommSvcEpFsmTry,
       "cfprApCommSvcEpIntId": cfprApCommSvcEpIntId,
       "cfprApCommSvcEpName": cfprApCommSvcEpName,
       "cfprApCommSvcEpPolicyLevel": cfprApCommSvcEpPolicyLevel,
       "cfprApCommSvcEpPolicyOwner": cfprApCommSvcEpPolicyOwner,
       "cfprApCommSvcEpFsmTable": cfprApCommSvcEpFsmTable,
       "cfprApCommSvcEpFsmEntry": cfprApCommSvcEpFsmEntry,
       "cfprApCommSvcEpFsmInstanceId": cfprApCommSvcEpFsmInstanceId,
       "cfprApCommSvcEpFsmDn": cfprApCommSvcEpFsmDn,
       "cfprApCommSvcEpFsmRn": cfprApCommSvcEpFsmRn,
       "cfprApCommSvcEpFsmCompletionTime": cfprApCommSvcEpFsmCompletionTime,
       "cfprApCommSvcEpFsmCurrentFsm": cfprApCommSvcEpFsmCurrentFsm,
       "cfprApCommSvcEpFsmDescrData": cfprApCommSvcEpFsmDescrData,
       "cfprApCommSvcEpFsmFsmStatus": cfprApCommSvcEpFsmFsmStatus,
       "cfprApCommSvcEpFsmProgress": cfprApCommSvcEpFsmProgress,
       "cfprApCommSvcEpFsmRmtErrCode": cfprApCommSvcEpFsmRmtErrCode,
       "cfprApCommSvcEpFsmRmtErrDescr": cfprApCommSvcEpFsmRmtErrDescr,
       "cfprApCommSvcEpFsmRmtRslt": cfprApCommSvcEpFsmRmtRslt,
       "cfprApCommSvcEpFsmStageTable": cfprApCommSvcEpFsmStageTable,
       "cfprApCommSvcEpFsmStageEntry": cfprApCommSvcEpFsmStageEntry,
       "cfprApCommSvcEpFsmStageInstanceId": cfprApCommSvcEpFsmStageInstanceId,
       "cfprApCommSvcEpFsmStageDn": cfprApCommSvcEpFsmStageDn,
       "cfprApCommSvcEpFsmStageRn": cfprApCommSvcEpFsmStageRn,
       "cfprApCommSvcEpFsmStageDescrData": cfprApCommSvcEpFsmStageDescrData,
       "cfprApCommSvcEpFsmStageLastUpdateTime": cfprApCommSvcEpFsmStageLastUpdateTime,
       "cfprApCommSvcEpFsmStageName": cfprApCommSvcEpFsmStageName,
       "cfprApCommSvcEpFsmStageOrder": cfprApCommSvcEpFsmStageOrder,
       "cfprApCommSvcEpFsmStageRetry": cfprApCommSvcEpFsmStageRetry,
       "cfprApCommSvcEpFsmStageStageStatus": cfprApCommSvcEpFsmStageStageStatus,
       "cfprApCommSvcEpFsmTaskTable": cfprApCommSvcEpFsmTaskTable,
       "cfprApCommSvcEpFsmTaskEntry": cfprApCommSvcEpFsmTaskEntry,
       "cfprApCommSvcEpFsmTaskInstanceId": cfprApCommSvcEpFsmTaskInstanceId,
       "cfprApCommSvcEpFsmTaskDn": cfprApCommSvcEpFsmTaskDn,
       "cfprApCommSvcEpFsmTaskRn": cfprApCommSvcEpFsmTaskRn,
       "cfprApCommSvcEpFsmTaskCompletion": cfprApCommSvcEpFsmTaskCompletion,
       "cfprApCommSvcEpFsmTaskFlags": cfprApCommSvcEpFsmTaskFlags,
       "cfprApCommSvcEpFsmTaskItem": cfprApCommSvcEpFsmTaskItem,
       "cfprApCommSvcEpFsmTaskSeqId": cfprApCommSvcEpFsmTaskSeqId,
       "cfprApCommSyslogTable": cfprApCommSyslogTable,
       "cfprApCommSyslogEntry": cfprApCommSyslogEntry,
       "cfprApCommSyslogInstanceId": cfprApCommSyslogInstanceId,
       "cfprApCommSyslogDn": cfprApCommSyslogDn,
       "cfprApCommSyslogRn": cfprApCommSyslogRn,
       "cfprApCommSyslogAdminState": cfprApCommSyslogAdminState,
       "cfprApCommSyslogDescr": cfprApCommSyslogDescr,
       "cfprApCommSyslogIntId": cfprApCommSyslogIntId,
       "cfprApCommSyslogName": cfprApCommSyslogName,
       "cfprApCommSyslogOperPort": cfprApCommSyslogOperPort,
       "cfprApCommSyslogPolicyLevel": cfprApCommSyslogPolicyLevel,
       "cfprApCommSyslogPolicyOwner": cfprApCommSyslogPolicyOwner,
       "cfprApCommSyslogPort": cfprApCommSyslogPort,
       "cfprApCommSyslogProto": cfprApCommSyslogProto,
       "cfprApCommSyslogSeverity": cfprApCommSyslogSeverity,
       "cfprApCommSyslogClientTable": cfprApCommSyslogClientTable,
       "cfprApCommSyslogClientEntry": cfprApCommSyslogClientEntry,
       "cfprApCommSyslogClientInstanceId": cfprApCommSyslogClientInstanceId,
       "cfprApCommSyslogClientDn": cfprApCommSyslogClientDn,
       "cfprApCommSyslogClientRn": cfprApCommSyslogClientRn,
       "cfprApCommSyslogClientAdminState": cfprApCommSyslogClientAdminState,
       "cfprApCommSyslogClientForwardingFacility": cfprApCommSyslogClientForwardingFacility,
       "cfprApCommSyslogClientHostname": cfprApCommSyslogClientHostname,
       "cfprApCommSyslogClientName": cfprApCommSyslogClientName,
       "cfprApCommSyslogClientSeverity": cfprApCommSyslogClientSeverity,
       "cfprApCommSyslogConsoleTable": cfprApCommSyslogConsoleTable,
       "cfprApCommSyslogConsoleEntry": cfprApCommSyslogConsoleEntry,
       "cfprApCommSyslogConsoleInstanceId": cfprApCommSyslogConsoleInstanceId,
       "cfprApCommSyslogConsoleDn": cfprApCommSyslogConsoleDn,
       "cfprApCommSyslogConsoleRn": cfprApCommSyslogConsoleRn,
       "cfprApCommSyslogConsoleAdminState": cfprApCommSyslogConsoleAdminState,
       "cfprApCommSyslogConsoleDescr": cfprApCommSyslogConsoleDescr,
       "cfprApCommSyslogConsoleName": cfprApCommSyslogConsoleName,
       "cfprApCommSyslogConsoleSeverity": cfprApCommSyslogConsoleSeverity,
       "cfprApCommSyslogFileTable": cfprApCommSyslogFileTable,
       "cfprApCommSyslogFileEntry": cfprApCommSyslogFileEntry,
       "cfprApCommSyslogFileInstanceId": cfprApCommSyslogFileInstanceId,
       "cfprApCommSyslogFileDn": cfprApCommSyslogFileDn,
       "cfprApCommSyslogFileRn": cfprApCommSyslogFileRn,
       "cfprApCommSyslogFileAdminState": cfprApCommSyslogFileAdminState,
       "cfprApCommSyslogFileDescr": cfprApCommSyslogFileDescr,
       "cfprApCommSyslogFileName": cfprApCommSyslogFileName,
       "cfprApCommSyslogFileSeverity": cfprApCommSyslogFileSeverity,
       "cfprApCommSyslogFileSize": cfprApCommSyslogFileSize,
       "cfprApCommSyslogMonitorTable": cfprApCommSyslogMonitorTable,
       "cfprApCommSyslogMonitorEntry": cfprApCommSyslogMonitorEntry,
       "cfprApCommSyslogMonitorInstanceId": cfprApCommSyslogMonitorInstanceId,
       "cfprApCommSyslogMonitorDn": cfprApCommSyslogMonitorDn,
       "cfprApCommSyslogMonitorRn": cfprApCommSyslogMonitorRn,
       "cfprApCommSyslogMonitorAdminState": cfprApCommSyslogMonitorAdminState,
       "cfprApCommSyslogMonitorDescr": cfprApCommSyslogMonitorDescr,
       "cfprApCommSyslogMonitorName": cfprApCommSyslogMonitorName,
       "cfprApCommSyslogMonitorSeverity": cfprApCommSyslogMonitorSeverity,
       "cfprApCommSyslogSourceTable": cfprApCommSyslogSourceTable,
       "cfprApCommSyslogSourceEntry": cfprApCommSyslogSourceEntry,
       "cfprApCommSyslogSourceInstanceId": cfprApCommSyslogSourceInstanceId,
       "cfprApCommSyslogSourceDn": cfprApCommSyslogSourceDn,
       "cfprApCommSyslogSourceRn": cfprApCommSyslogSourceRn,
       "cfprApCommSyslogSourceAudits": cfprApCommSyslogSourceAudits,
       "cfprApCommSyslogSourceDescr": cfprApCommSyslogSourceDescr,
       "cfprApCommSyslogSourceEvents": cfprApCommSyslogSourceEvents,
       "cfprApCommSyslogSourceFaults": cfprApCommSyslogSourceFaults,
       "cfprApCommSyslogSourceName": cfprApCommSyslogSourceName,
       "cfprApCommTelnetTable": cfprApCommTelnetTable,
       "cfprApCommTelnetEntry": cfprApCommTelnetEntry,
       "cfprApCommTelnetInstanceId": cfprApCommTelnetInstanceId,
       "cfprApCommTelnetDn": cfprApCommTelnetDn,
       "cfprApCommTelnetRn": cfprApCommTelnetRn,
       "cfprApCommTelnetAdminState": cfprApCommTelnetAdminState,
       "cfprApCommTelnetDescr": cfprApCommTelnetDescr,
       "cfprApCommTelnetIntId": cfprApCommTelnetIntId,
       "cfprApCommTelnetName": cfprApCommTelnetName,
       "cfprApCommTelnetOperPort": cfprApCommTelnetOperPort,
       "cfprApCommTelnetPolicyLevel": cfprApCommTelnetPolicyLevel,
       "cfprApCommTelnetPolicyOwner": cfprApCommTelnetPolicyOwner,
       "cfprApCommTelnetPort": cfprApCommTelnetPort,
       "cfprApCommTelnetProto": cfprApCommTelnetProto,
       "cfprApCommWebChannelTable": cfprApCommWebChannelTable,
       "cfprApCommWebChannelEntry": cfprApCommWebChannelEntry,
       "cfprApCommWebChannelInstanceId": cfprApCommWebChannelInstanceId,
       "cfprApCommWebChannelDn": cfprApCommWebChannelDn,
       "cfprApCommWebChannelRn": cfprApCommWebChannelRn,
       "cfprApCommWebChannelChannelState": cfprApCommWebChannelChannelState,
       "cfprApCommWebChannelDescr": cfprApCommWebChannelDescr,
       "cfprApCommWebChannelIntId": cfprApCommWebChannelIntId,
       "cfprApCommWebChannelName": cfprApCommWebChannelName,
       "cfprApCommWebChannelPolicyLevel": cfprApCommWebChannelPolicyLevel,
       "cfprApCommWebChannelPolicyOwner": cfprApCommWebChannelPolicyOwner,
       "cfprApCommWebSvcLimitsTable": cfprApCommWebSvcLimitsTable,
       "cfprApCommWebSvcLimitsEntry": cfprApCommWebSvcLimitsEntry,
       "cfprApCommWebSvcLimitsInstanceId": cfprApCommWebSvcLimitsInstanceId,
       "cfprApCommWebSvcLimitsDn": cfprApCommWebSvcLimitsDn,
       "cfprApCommWebSvcLimitsRn": cfprApCommWebSvcLimitsRn,
       "cfprApCommWebSvcLimitsDescr": cfprApCommWebSvcLimitsDescr,
       "cfprApCommWebSvcLimitsIntId": cfprApCommWebSvcLimitsIntId,
       "cfprApCommWebSvcLimitsName": cfprApCommWebSvcLimitsName,
       "cfprApCommWebSvcLimitsPolicyLevel": cfprApCommWebSvcLimitsPolicyLevel,
       "cfprApCommWebSvcLimitsPolicyOwner": cfprApCommWebSvcLimitsPolicyOwner,
       "cfprApCommWebSvcLimitsSessionsPerUser": cfprApCommWebSvcLimitsSessionsPerUser,
       "cfprApCommWebSvcLimitsTotalSessions": cfprApCommWebSvcLimitsTotalSessions,
       "cfprApCommWsmanTable": cfprApCommWsmanTable,
       "cfprApCommWsmanEntry": cfprApCommWsmanEntry,
       "cfprApCommWsmanInstanceId": cfprApCommWsmanInstanceId,
       "cfprApCommWsmanDn": cfprApCommWsmanDn,
       "cfprApCommWsmanRn": cfprApCommWsmanRn,
       "cfprApCommWsmanAdminState": cfprApCommWsmanAdminState,
       "cfprApCommWsmanDescr": cfprApCommWsmanDescr,
       "cfprApCommWsmanIntId": cfprApCommWsmanIntId,
       "cfprApCommWsmanName": cfprApCommWsmanName,
       "cfprApCommWsmanOperPort": cfprApCommWsmanOperPort,
       "cfprApCommWsmanPolicyLevel": cfprApCommWsmanPolicyLevel,
       "cfprApCommWsmanPolicyOwner": cfprApCommWsmanPolicyOwner,
       "cfprApCommWsmanPort": cfprApCommWsmanPort,
       "cfprApCommWsmanProto": cfprApCommWsmanProto}
)
