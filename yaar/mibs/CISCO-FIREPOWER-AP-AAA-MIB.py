# SNMP MIB module (CISCO-FIREPOWER-AP-AAA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-AAA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:19:14 2026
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

(CfprApAaaAccess,
 CfprApAaaAccountStatus,
 CfprApAaaAuthRealmFsmCurrentFsm,
 CfprApAaaAuthRealmFsmStageName,
 CfprApAaaCimcSessionType,
 CfprApAaaClear,
 CfprApAaaConfigState,
 CfprApAaaDomainAuthRealm,
 CfprApAaaEpAccess,
 CfprApAaaEpFsmCurrentFsm,
 CfprApAaaEpFsmStageName,
 CfprApAaaEpFsmTaskItem,
 CfprApAaaExtMgmtAccess,
 CfprApAaaIpmiOverLan,
 CfprApAaaLdapEpFsmCurrentFsm,
 CfprApAaaLdapEpFsmStageName,
 CfprApAaaLdapGroupRuleAuthorization,
 CfprApAaaLdapGroupRuleTraversal,
 CfprApAaaLdapVendor,
 CfprApAaaNoRolePolicy,
 CfprApAaaPwdPolicy,
 CfprApAaaRadiusEpFsmCurrentFsm,
 CfprApAaaRadiusEpFsmStageName,
 CfprApAaaRadiusService,
 CfprApAaaRealm,
 CfprApAaaRealmFsmCurrentFsm,
 CfprApAaaRealmFsmStageName,
 CfprApAaaRealmFsmTaskItem,
 CfprApAaaSession,
 CfprApAaaSessionState,
 CfprApAaaSshStr,
 CfprApAaaTacacsPlusEpFsmCurrentFsm,
 CfprApAaaTacacsPlusEpFsmStageName,
 CfprApAaaUserEpFsmCurrentFsm,
 CfprApAaaUserEpFsmStageName,
 CfprApAaaUserEpFsmTaskItem,
 CfprApAaaUserInterface,
 CfprApConditionActionIndicator,
 CfprApConditionCause,
 CfprApConditionCode,
 CfprApConditionRemoteInvRslt,
 CfprApConditionSeverity,
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus,
 CfprApNetworkSwitchId,
 CfprApPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApAaaAccess",
    "CfprApAaaAccountStatus",
    "CfprApAaaAuthRealmFsmCurrentFsm",
    "CfprApAaaAuthRealmFsmStageName",
    "CfprApAaaCimcSessionType",
    "CfprApAaaClear",
    "CfprApAaaConfigState",
    "CfprApAaaDomainAuthRealm",
    "CfprApAaaEpAccess",
    "CfprApAaaEpFsmCurrentFsm",
    "CfprApAaaEpFsmStageName",
    "CfprApAaaEpFsmTaskItem",
    "CfprApAaaExtMgmtAccess",
    "CfprApAaaIpmiOverLan",
    "CfprApAaaLdapEpFsmCurrentFsm",
    "CfprApAaaLdapEpFsmStageName",
    "CfprApAaaLdapGroupRuleAuthorization",
    "CfprApAaaLdapGroupRuleTraversal",
    "CfprApAaaLdapVendor",
    "CfprApAaaNoRolePolicy",
    "CfprApAaaPwdPolicy",
    "CfprApAaaRadiusEpFsmCurrentFsm",
    "CfprApAaaRadiusEpFsmStageName",
    "CfprApAaaRadiusService",
    "CfprApAaaRealm",
    "CfprApAaaRealmFsmCurrentFsm",
    "CfprApAaaRealmFsmStageName",
    "CfprApAaaRealmFsmTaskItem",
    "CfprApAaaSession",
    "CfprApAaaSessionState",
    "CfprApAaaSshStr",
    "CfprApAaaTacacsPlusEpFsmCurrentFsm",
    "CfprApAaaTacacsPlusEpFsmStageName",
    "CfprApAaaUserEpFsmCurrentFsm",
    "CfprApAaaUserEpFsmStageName",
    "CfprApAaaUserEpFsmTaskItem",
    "CfprApAaaUserInterface",
    "CfprApConditionActionIndicator",
    "CfprApConditionCause",
    "CfprApConditionCode",
    "CfprApConditionRemoteInvRslt",
    "CfprApConditionSeverity",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApNetworkSwitchId",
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

cfprApAaaObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2)
)
if mibBuilder.loadTexts:
    cfprApAaaObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApAaaObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApAaaObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApAaaObjects.setDescription("MIB representation of the Cisco Firepower AAA management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApAaaAuthRealmTable_Object = MibTable
cfprApAaaAuthRealmTable = _CfprApAaaAuthRealmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmTable.setDescription("Cisco Firepower aaa:AuthRealm managed object table")
_CfprApAaaAuthRealmEntry_Object = MibTableRow
cfprApAaaAuthRealmEntry = _CfprApAaaAuthRealmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1)
)
cfprApAaaAuthRealmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaAuthRealmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmEntry.setDescription("Entry for the cfprApAaaAuthRealmTable table.")
_CfprApAaaAuthRealmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaAuthRealmInstanceId_Object = MibTableColumn
cfprApAaaAuthRealmInstanceId = _CfprApAaaAuthRealmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 1),
    _CfprApAaaAuthRealmInstanceId_Type()
)
cfprApAaaAuthRealmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaAuthRealmDn_Type = CfprApManagedObjectDn
_CfprApAaaAuthRealmDn_Object = MibTableColumn
cfprApAaaAuthRealmDn = _CfprApAaaAuthRealmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 2),
    _CfprApAaaAuthRealmDn_Type()
)
cfprApAaaAuthRealmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDn.setDescription("Cisco Firepower aaa:AuthRealm:dn managed object property")
_CfprApAaaAuthRealmRn_Type = SnmpAdminString
_CfprApAaaAuthRealmRn_Object = MibTableColumn
cfprApAaaAuthRealmRn = _CfprApAaaAuthRealmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 3),
    _CfprApAaaAuthRealmRn_Type()
)
cfprApAaaAuthRealmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmRn.setDescription("Cisco Firepower aaa:AuthRealm:rn managed object property")
_CfprApAaaAuthRealmConLogin_Type = CfprApAaaRealm
_CfprApAaaAuthRealmConLogin_Object = MibTableColumn
cfprApAaaAuthRealmConLogin = _CfprApAaaAuthRealmConLogin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 4),
    _CfprApAaaAuthRealmConLogin_Type()
)
cfprApAaaAuthRealmConLogin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmConLogin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmConLogin.setDescription("Cisco Firepower aaa:AuthRealm:conLogin managed object property")
_CfprApAaaAuthRealmDefLogin_Type = CfprApAaaRealm
_CfprApAaaAuthRealmDefLogin_Object = MibTableColumn
cfprApAaaAuthRealmDefLogin = _CfprApAaaAuthRealmDefLogin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 5),
    _CfprApAaaAuthRealmDefLogin_Type()
)
cfprApAaaAuthRealmDefLogin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDefLogin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDefLogin.setDescription("Cisco Firepower aaa:AuthRealm:defLogin managed object property")
_CfprApAaaAuthRealmDefRolePolicy_Type = CfprApAaaNoRolePolicy
_CfprApAaaAuthRealmDefRolePolicy_Object = MibTableColumn
cfprApAaaAuthRealmDefRolePolicy = _CfprApAaaAuthRealmDefRolePolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 6),
    _CfprApAaaAuthRealmDefRolePolicy_Type()
)
cfprApAaaAuthRealmDefRolePolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDefRolePolicy.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDefRolePolicy.setDescription("Cisco Firepower aaa:AuthRealm:defRolePolicy managed object property")
_CfprApAaaAuthRealmDescr_Type = SnmpAdminString
_CfprApAaaAuthRealmDescr_Object = MibTableColumn
cfprApAaaAuthRealmDescr = _CfprApAaaAuthRealmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 7),
    _CfprApAaaAuthRealmDescr_Type()
)
cfprApAaaAuthRealmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmDescr.setDescription("Cisco Firepower aaa:AuthRealm:descr managed object property")
_CfprApAaaAuthRealmFsmDescr_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmDescr_Object = MibTableColumn
cfprApAaaAuthRealmFsmDescr = _CfprApAaaAuthRealmFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 8),
    _CfprApAaaAuthRealmFsmDescr_Type()
)
cfprApAaaAuthRealmFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmDescr.setDescription("Cisco Firepower aaa:AuthRealm:fsmDescr managed object property")
_CfprApAaaAuthRealmFsmPrev_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmPrev_Object = MibTableColumn
cfprApAaaAuthRealmFsmPrev = _CfprApAaaAuthRealmFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 9),
    _CfprApAaaAuthRealmFsmPrev_Type()
)
cfprApAaaAuthRealmFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmPrev.setDescription("Cisco Firepower aaa:AuthRealm:fsmPrev managed object property")
_CfprApAaaAuthRealmFsmProgr_Type = Gauge32
_CfprApAaaAuthRealmFsmProgr_Object = MibTableColumn
cfprApAaaAuthRealmFsmProgr = _CfprApAaaAuthRealmFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 10),
    _CfprApAaaAuthRealmFsmProgr_Type()
)
cfprApAaaAuthRealmFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmProgr.setDescription("Cisco Firepower aaa:AuthRealm:fsmProgr managed object property")
_CfprApAaaAuthRealmFsmRmtInvErrCode_Type = Gauge32
_CfprApAaaAuthRealmFsmRmtInvErrCode_Object = MibTableColumn
cfprApAaaAuthRealmFsmRmtInvErrCode = _CfprApAaaAuthRealmFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 11),
    _CfprApAaaAuthRealmFsmRmtInvErrCode_Type()
)
cfprApAaaAuthRealmFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtInvErrCode.setDescription("Cisco Firepower aaa:AuthRealm:fsmRmtInvErrCode managed object property")
_CfprApAaaAuthRealmFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmRmtInvErrDescr_Object = MibTableColumn
cfprApAaaAuthRealmFsmRmtInvErrDescr = _CfprApAaaAuthRealmFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 12),
    _CfprApAaaAuthRealmFsmRmtInvErrDescr_Type()
)
cfprApAaaAuthRealmFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtInvErrDescr.setDescription("Cisco Firepower aaa:AuthRealm:fsmRmtInvErrDescr managed object property")
_CfprApAaaAuthRealmFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaAuthRealmFsmRmtInvRslt_Object = MibTableColumn
cfprApAaaAuthRealmFsmRmtInvRslt = _CfprApAaaAuthRealmFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 13),
    _CfprApAaaAuthRealmFsmRmtInvRslt_Type()
)
cfprApAaaAuthRealmFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtInvRslt.setDescription("Cisco Firepower aaa:AuthRealm:fsmRmtInvRslt managed object property")
_CfprApAaaAuthRealmFsmStageDescr_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmStageDescr_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageDescr = _CfprApAaaAuthRealmFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 14),
    _CfprApAaaAuthRealmFsmStageDescr_Type()
)
cfprApAaaAuthRealmFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageDescr.setDescription("Cisco Firepower aaa:AuthRealm:fsmStageDescr managed object property")
_CfprApAaaAuthRealmFsmStamp_Type = DateAndTime
_CfprApAaaAuthRealmFsmStamp_Object = MibTableColumn
cfprApAaaAuthRealmFsmStamp = _CfprApAaaAuthRealmFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 15),
    _CfprApAaaAuthRealmFsmStamp_Type()
)
cfprApAaaAuthRealmFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStamp.setDescription("Cisco Firepower aaa:AuthRealm:fsmStamp managed object property")
_CfprApAaaAuthRealmFsmStatus_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmStatus_Object = MibTableColumn
cfprApAaaAuthRealmFsmStatus = _CfprApAaaAuthRealmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 16),
    _CfprApAaaAuthRealmFsmStatus_Type()
)
cfprApAaaAuthRealmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStatus.setDescription("Cisco Firepower aaa:AuthRealm:fsmStatus managed object property")
_CfprApAaaAuthRealmFsmTry_Type = Gauge32
_CfprApAaaAuthRealmFsmTry_Object = MibTableColumn
cfprApAaaAuthRealmFsmTry = _CfprApAaaAuthRealmFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 17),
    _CfprApAaaAuthRealmFsmTry_Type()
)
cfprApAaaAuthRealmFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmTry.setDescription("Cisco Firepower aaa:AuthRealm:fsmTry managed object property")
_CfprApAaaAuthRealmIntId_Type = SnmpAdminString
_CfprApAaaAuthRealmIntId_Object = MibTableColumn
cfprApAaaAuthRealmIntId = _CfprApAaaAuthRealmIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 18),
    _CfprApAaaAuthRealmIntId_Type()
)
cfprApAaaAuthRealmIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmIntId.setDescription("Cisco Firepower aaa:AuthRealm:intId managed object property")
_CfprApAaaAuthRealmName_Type = SnmpAdminString
_CfprApAaaAuthRealmName_Object = MibTableColumn
cfprApAaaAuthRealmName = _CfprApAaaAuthRealmName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 19),
    _CfprApAaaAuthRealmName_Type()
)
cfprApAaaAuthRealmName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmName.setDescription("Cisco Firepower aaa:AuthRealm:name managed object property")
_CfprApAaaAuthRealmPolicyLevel_Type = Gauge32
_CfprApAaaAuthRealmPolicyLevel_Object = MibTableColumn
cfprApAaaAuthRealmPolicyLevel = _CfprApAaaAuthRealmPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 20),
    _CfprApAaaAuthRealmPolicyLevel_Type()
)
cfprApAaaAuthRealmPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmPolicyLevel.setDescription("Cisco Firepower aaa:AuthRealm:policyLevel managed object property")
_CfprApAaaAuthRealmPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaAuthRealmPolicyOwner_Object = MibTableColumn
cfprApAaaAuthRealmPolicyOwner = _CfprApAaaAuthRealmPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 1, 1, 21),
    _CfprApAaaAuthRealmPolicyOwner_Type()
)
cfprApAaaAuthRealmPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmPolicyOwner.setDescription("Cisco Firepower aaa:AuthRealm:policyOwner managed object property")
_CfprApAaaAuthRealmFsmTable_Object = MibTable
cfprApAaaAuthRealmFsmTable = _CfprApAaaAuthRealmFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmTable.setDescription("Cisco Firepower aaa:AuthRealmFsm managed object table")
_CfprApAaaAuthRealmFsmEntry_Object = MibTableRow
cfprApAaaAuthRealmFsmEntry = _CfprApAaaAuthRealmFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1)
)
cfprApAaaAuthRealmFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaAuthRealmFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmEntry.setDescription("Entry for the cfprApAaaAuthRealmFsmTable table.")
_CfprApAaaAuthRealmFsmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaAuthRealmFsmInstanceId_Object = MibTableColumn
cfprApAaaAuthRealmFsmInstanceId = _CfprApAaaAuthRealmFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 1),
    _CfprApAaaAuthRealmFsmInstanceId_Type()
)
cfprApAaaAuthRealmFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaAuthRealmFsmDn_Type = CfprApManagedObjectDn
_CfprApAaaAuthRealmFsmDn_Object = MibTableColumn
cfprApAaaAuthRealmFsmDn = _CfprApAaaAuthRealmFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 2),
    _CfprApAaaAuthRealmFsmDn_Type()
)
cfprApAaaAuthRealmFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmDn.setDescription("Cisco Firepower aaa:AuthRealmFsm:dn managed object property")
_CfprApAaaAuthRealmFsmRn_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmRn_Object = MibTableColumn
cfprApAaaAuthRealmFsmRn = _CfprApAaaAuthRealmFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 3),
    _CfprApAaaAuthRealmFsmRn_Type()
)
cfprApAaaAuthRealmFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRn.setDescription("Cisco Firepower aaa:AuthRealmFsm:rn managed object property")
_CfprApAaaAuthRealmFsmCompletionTime_Type = DateAndTime
_CfprApAaaAuthRealmFsmCompletionTime_Object = MibTableColumn
cfprApAaaAuthRealmFsmCompletionTime = _CfprApAaaAuthRealmFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 4),
    _CfprApAaaAuthRealmFsmCompletionTime_Type()
)
cfprApAaaAuthRealmFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmCompletionTime.setDescription("Cisco Firepower aaa:AuthRealmFsm:completionTime managed object property")
_CfprApAaaAuthRealmFsmCurrentFsm_Type = CfprApAaaAuthRealmFsmCurrentFsm
_CfprApAaaAuthRealmFsmCurrentFsm_Object = MibTableColumn
cfprApAaaAuthRealmFsmCurrentFsm = _CfprApAaaAuthRealmFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 5),
    _CfprApAaaAuthRealmFsmCurrentFsm_Type()
)
cfprApAaaAuthRealmFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmCurrentFsm.setDescription("Cisco Firepower aaa:AuthRealmFsm:currentFsm managed object property")
_CfprApAaaAuthRealmFsmDescrData_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmDescrData_Object = MibTableColumn
cfprApAaaAuthRealmFsmDescrData = _CfprApAaaAuthRealmFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 6),
    _CfprApAaaAuthRealmFsmDescrData_Type()
)
cfprApAaaAuthRealmFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmDescrData.setDescription("Cisco Firepower aaa:AuthRealmFsm:descr managed object property")
_CfprApAaaAuthRealmFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaAuthRealmFsmFsmStatus_Object = MibTableColumn
cfprApAaaAuthRealmFsmFsmStatus = _CfprApAaaAuthRealmFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 7),
    _CfprApAaaAuthRealmFsmFsmStatus_Type()
)
cfprApAaaAuthRealmFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmFsmStatus.setDescription("Cisco Firepower aaa:AuthRealmFsm:fsmStatus managed object property")
_CfprApAaaAuthRealmFsmProgress_Type = Gauge32
_CfprApAaaAuthRealmFsmProgress_Object = MibTableColumn
cfprApAaaAuthRealmFsmProgress = _CfprApAaaAuthRealmFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 8),
    _CfprApAaaAuthRealmFsmProgress_Type()
)
cfprApAaaAuthRealmFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmProgress.setDescription("Cisco Firepower aaa:AuthRealmFsm:progress managed object property")
_CfprApAaaAuthRealmFsmRmtErrCode_Type = Gauge32
_CfprApAaaAuthRealmFsmRmtErrCode_Object = MibTableColumn
cfprApAaaAuthRealmFsmRmtErrCode = _CfprApAaaAuthRealmFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 9),
    _CfprApAaaAuthRealmFsmRmtErrCode_Type()
)
cfprApAaaAuthRealmFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtErrCode.setDescription("Cisco Firepower aaa:AuthRealmFsm:rmtErrCode managed object property")
_CfprApAaaAuthRealmFsmRmtErrDescr_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmRmtErrDescr_Object = MibTableColumn
cfprApAaaAuthRealmFsmRmtErrDescr = _CfprApAaaAuthRealmFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 10),
    _CfprApAaaAuthRealmFsmRmtErrDescr_Type()
)
cfprApAaaAuthRealmFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtErrDescr.setDescription("Cisco Firepower aaa:AuthRealmFsm:rmtErrDescr managed object property")
_CfprApAaaAuthRealmFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaAuthRealmFsmRmtRslt_Object = MibTableColumn
cfprApAaaAuthRealmFsmRmtRslt = _CfprApAaaAuthRealmFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 2, 1, 11),
    _CfprApAaaAuthRealmFsmRmtRslt_Type()
)
cfprApAaaAuthRealmFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmRmtRslt.setDescription("Cisco Firepower aaa:AuthRealmFsm:rmtRslt managed object property")
_CfprApAaaAuthRealmFsmStageTable_Object = MibTable
cfprApAaaAuthRealmFsmStageTable = _CfprApAaaAuthRealmFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageTable.setDescription("Cisco Firepower aaa:AuthRealmFsmStage managed object table")
_CfprApAaaAuthRealmFsmStageEntry_Object = MibTableRow
cfprApAaaAuthRealmFsmStageEntry = _CfprApAaaAuthRealmFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1)
)
cfprApAaaAuthRealmFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaAuthRealmFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageEntry.setDescription("Entry for the cfprApAaaAuthRealmFsmStageTable table.")
_CfprApAaaAuthRealmFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApAaaAuthRealmFsmStageInstanceId_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageInstanceId = _CfprApAaaAuthRealmFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 1),
    _CfprApAaaAuthRealmFsmStageInstanceId_Type()
)
cfprApAaaAuthRealmFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaAuthRealmFsmStageDn_Type = CfprApManagedObjectDn
_CfprApAaaAuthRealmFsmStageDn_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageDn = _CfprApAaaAuthRealmFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 2),
    _CfprApAaaAuthRealmFsmStageDn_Type()
)
cfprApAaaAuthRealmFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageDn.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:dn managed object property")
_CfprApAaaAuthRealmFsmStageRn_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmStageRn_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageRn = _CfprApAaaAuthRealmFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 3),
    _CfprApAaaAuthRealmFsmStageRn_Type()
)
cfprApAaaAuthRealmFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageRn.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:rn managed object property")
_CfprApAaaAuthRealmFsmStageDescrData_Type = SnmpAdminString
_CfprApAaaAuthRealmFsmStageDescrData_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageDescrData = _CfprApAaaAuthRealmFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 4),
    _CfprApAaaAuthRealmFsmStageDescrData_Type()
)
cfprApAaaAuthRealmFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageDescrData.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:descr managed object property")
_CfprApAaaAuthRealmFsmStageLastUpdateTime_Type = DateAndTime
_CfprApAaaAuthRealmFsmStageLastUpdateTime_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageLastUpdateTime = _CfprApAaaAuthRealmFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 5),
    _CfprApAaaAuthRealmFsmStageLastUpdateTime_Type()
)
cfprApAaaAuthRealmFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageLastUpdateTime.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:lastUpdateTime managed object property")
_CfprApAaaAuthRealmFsmStageName_Type = CfprApAaaAuthRealmFsmStageName
_CfprApAaaAuthRealmFsmStageName_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageName = _CfprApAaaAuthRealmFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 6),
    _CfprApAaaAuthRealmFsmStageName_Type()
)
cfprApAaaAuthRealmFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageName.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:name managed object property")
_CfprApAaaAuthRealmFsmStageOrder_Type = Gauge32
_CfprApAaaAuthRealmFsmStageOrder_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageOrder = _CfprApAaaAuthRealmFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 7),
    _CfprApAaaAuthRealmFsmStageOrder_Type()
)
cfprApAaaAuthRealmFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageOrder.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:order managed object property")
_CfprApAaaAuthRealmFsmStageRetry_Type = Gauge32
_CfprApAaaAuthRealmFsmStageRetry_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageRetry = _CfprApAaaAuthRealmFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 8),
    _CfprApAaaAuthRealmFsmStageRetry_Type()
)
cfprApAaaAuthRealmFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageRetry.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:retry managed object property")
_CfprApAaaAuthRealmFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaAuthRealmFsmStageStageStatus_Object = MibTableColumn
cfprApAaaAuthRealmFsmStageStageStatus = _CfprApAaaAuthRealmFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 3, 1, 9),
    _CfprApAaaAuthRealmFsmStageStageStatus_Type()
)
cfprApAaaAuthRealmFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaAuthRealmFsmStageStageStatus.setDescription("Cisco Firepower aaa:AuthRealmFsmStage:stageStatus managed object property")
_CfprApAaaCimcSessionTable_Object = MibTable
cfprApAaaCimcSessionTable = _CfprApAaaCimcSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionTable.setDescription("Cisco Firepower aaa:CimcSession managed object table")
_CfprApAaaCimcSessionEntry_Object = MibTableRow
cfprApAaaCimcSessionEntry = _CfprApAaaCimcSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1)
)
cfprApAaaCimcSessionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaCimcSessionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionEntry.setDescription("Entry for the cfprApAaaCimcSessionTable table.")
_CfprApAaaCimcSessionInstanceId_Type = CfprApManagedObjectId
_CfprApAaaCimcSessionInstanceId_Object = MibTableColumn
cfprApAaaCimcSessionInstanceId = _CfprApAaaCimcSessionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 1),
    _CfprApAaaCimcSessionInstanceId_Type()
)
cfprApAaaCimcSessionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaCimcSessionDn_Type = CfprApManagedObjectDn
_CfprApAaaCimcSessionDn_Object = MibTableColumn
cfprApAaaCimcSessionDn = _CfprApAaaCimcSessionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 2),
    _CfprApAaaCimcSessionDn_Type()
)
cfprApAaaCimcSessionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionDn.setDescription("Cisco Firepower aaa:CimcSession:dn managed object property")
_CfprApAaaCimcSessionRn_Type = SnmpAdminString
_CfprApAaaCimcSessionRn_Object = MibTableColumn
cfprApAaaCimcSessionRn = _CfprApAaaCimcSessionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 3),
    _CfprApAaaCimcSessionRn_Type()
)
cfprApAaaCimcSessionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionRn.setDescription("Cisco Firepower aaa:CimcSession:rn managed object property")
_CfprApAaaCimcSessionAdminState_Type = CfprApAaaSessionState
_CfprApAaaCimcSessionAdminState_Object = MibTableColumn
cfprApAaaCimcSessionAdminState = _CfprApAaaCimcSessionAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 4),
    _CfprApAaaCimcSessionAdminState_Type()
)
cfprApAaaCimcSessionAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionAdminState.setDescription("Cisco Firepower aaa:CimcSession:adminState managed object property")
_CfprApAaaCimcSessionCimcAddr_Type = SnmpAdminString
_CfprApAaaCimcSessionCimcAddr_Object = MibTableColumn
cfprApAaaCimcSessionCimcAddr = _CfprApAaaCimcSessionCimcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 5),
    _CfprApAaaCimcSessionCimcAddr_Type()
)
cfprApAaaCimcSessionCimcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionCimcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionCimcAddr.setDescription("Cisco Firepower aaa:CimcSession:cimcAddr managed object property")
_CfprApAaaCimcSessionId_Type = SnmpAdminString
_CfprApAaaCimcSessionId_Object = MibTableColumn
cfprApAaaCimcSessionId = _CfprApAaaCimcSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 6),
    _CfprApAaaCimcSessionId_Type()
)
cfprApAaaCimcSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionId.setDescription("Cisco Firepower aaa:CimcSession:id managed object property")
_CfprApAaaCimcSessionIntDel_Type = TruthValue
_CfprApAaaCimcSessionIntDel_Object = MibTableColumn
cfprApAaaCimcSessionIntDel = _CfprApAaaCimcSessionIntDel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 7),
    _CfprApAaaCimcSessionIntDel_Type()
)
cfprApAaaCimcSessionIntDel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionIntDel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionIntDel.setDescription("Cisco Firepower aaa:CimcSession:intDel managed object property")
_CfprApAaaCimcSessionIsDelete_Type = CfprApAaaClear
_CfprApAaaCimcSessionIsDelete_Object = MibTableColumn
cfprApAaaCimcSessionIsDelete = _CfprApAaaCimcSessionIsDelete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 8),
    _CfprApAaaCimcSessionIsDelete_Type()
)
cfprApAaaCimcSessionIsDelete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionIsDelete.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionIsDelete.setDescription("Cisco Firepower aaa:CimcSession:isDelete managed object property")
_CfprApAaaCimcSessionLastUpdatedTime_Type = DateAndTime
_CfprApAaaCimcSessionLastUpdatedTime_Object = MibTableColumn
cfprApAaaCimcSessionLastUpdatedTime = _CfprApAaaCimcSessionLastUpdatedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 9),
    _CfprApAaaCimcSessionLastUpdatedTime_Type()
)
cfprApAaaCimcSessionLastUpdatedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionLastUpdatedTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionLastUpdatedTime.setDescription("Cisco Firepower aaa:CimcSession:lastUpdatedTime managed object property")
_CfprApAaaCimcSessionLoginTime_Type = DateAndTime
_CfprApAaaCimcSessionLoginTime_Object = MibTableColumn
cfprApAaaCimcSessionLoginTime = _CfprApAaaCimcSessionLoginTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 10),
    _CfprApAaaCimcSessionLoginTime_Type()
)
cfprApAaaCimcSessionLoginTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionLoginTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionLoginTime.setDescription("Cisco Firepower aaa:CimcSession:loginTime managed object property")
_CfprApAaaCimcSessionLsDn_Type = SnmpAdminString
_CfprApAaaCimcSessionLsDn_Object = MibTableColumn
cfprApAaaCimcSessionLsDn = _CfprApAaaCimcSessionLsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 11),
    _CfprApAaaCimcSessionLsDn_Type()
)
cfprApAaaCimcSessionLsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionLsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionLsDn.setDescription("Cisco Firepower aaa:CimcSession:lsDn managed object property")
_CfprApAaaCimcSessionPid_Type = Gauge32
_CfprApAaaCimcSessionPid_Object = MibTableColumn
cfprApAaaCimcSessionPid = _CfprApAaaCimcSessionPid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 12),
    _CfprApAaaCimcSessionPid_Type()
)
cfprApAaaCimcSessionPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionPid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionPid.setDescription("Cisco Firepower aaa:CimcSession:pid managed object property")
_CfprApAaaCimcSessionPnDn_Type = SnmpAdminString
_CfprApAaaCimcSessionPnDn_Object = MibTableColumn
cfprApAaaCimcSessionPnDn = _CfprApAaaCimcSessionPnDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 13),
    _CfprApAaaCimcSessionPnDn_Type()
)
cfprApAaaCimcSessionPnDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionPnDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionPnDn.setDescription("Cisco Firepower aaa:CimcSession:pnDn managed object property")
_CfprApAaaCimcSessionPriv_Type = SnmpAdminString
_CfprApAaaCimcSessionPriv_Object = MibTableColumn
cfprApAaaCimcSessionPriv = _CfprApAaaCimcSessionPriv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 14),
    _CfprApAaaCimcSessionPriv_Type()
)
cfprApAaaCimcSessionPriv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionPriv.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionPriv.setDescription("Cisco Firepower aaa:CimcSession:priv managed object property")
_CfprApAaaCimcSessionSourceAddr_Type = SnmpAdminString
_CfprApAaaCimcSessionSourceAddr_Object = MibTableColumn
cfprApAaaCimcSessionSourceAddr = _CfprApAaaCimcSessionSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 15),
    _CfprApAaaCimcSessionSourceAddr_Type()
)
cfprApAaaCimcSessionSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionSourceAddr.setDescription("Cisco Firepower aaa:CimcSession:sourceAddr managed object property")
_CfprApAaaCimcSessionType_Type = CfprApAaaCimcSessionType
_CfprApAaaCimcSessionType_Object = MibTableColumn
cfprApAaaCimcSessionType = _CfprApAaaCimcSessionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 16),
    _CfprApAaaCimcSessionType_Type()
)
cfprApAaaCimcSessionType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionType.setDescription("Cisco Firepower aaa:CimcSession:type managed object property")
_CfprApAaaCimcSessionUser_Type = SnmpAdminString
_CfprApAaaCimcSessionUser_Object = MibTableColumn
cfprApAaaCimcSessionUser = _CfprApAaaCimcSessionUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 4, 1, 17),
    _CfprApAaaCimcSessionUser_Type()
)
cfprApAaaCimcSessionUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaCimcSessionUser.setDescription("Cisco Firepower aaa:CimcSession:user managed object property")
_CfprApAaaConsoleAuthTable_Object = MibTable
cfprApAaaConsoleAuthTable = _CfprApAaaConsoleAuthTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthTable.setDescription("Cisco Firepower aaa:ConsoleAuth managed object table")
_CfprApAaaConsoleAuthEntry_Object = MibTableRow
cfprApAaaConsoleAuthEntry = _CfprApAaaConsoleAuthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1)
)
cfprApAaaConsoleAuthEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaConsoleAuthInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthEntry.setDescription("Entry for the cfprApAaaConsoleAuthTable table.")
_CfprApAaaConsoleAuthInstanceId_Type = CfprApManagedObjectId
_CfprApAaaConsoleAuthInstanceId_Object = MibTableColumn
cfprApAaaConsoleAuthInstanceId = _CfprApAaaConsoleAuthInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 1),
    _CfprApAaaConsoleAuthInstanceId_Type()
)
cfprApAaaConsoleAuthInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaConsoleAuthDn_Type = CfprApManagedObjectDn
_CfprApAaaConsoleAuthDn_Object = MibTableColumn
cfprApAaaConsoleAuthDn = _CfprApAaaConsoleAuthDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 2),
    _CfprApAaaConsoleAuthDn_Type()
)
cfprApAaaConsoleAuthDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthDn.setDescription("Cisco Firepower aaa:ConsoleAuth:dn managed object property")
_CfprApAaaConsoleAuthRn_Type = SnmpAdminString
_CfprApAaaConsoleAuthRn_Object = MibTableColumn
cfprApAaaConsoleAuthRn = _CfprApAaaConsoleAuthRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 3),
    _CfprApAaaConsoleAuthRn_Type()
)
cfprApAaaConsoleAuthRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthRn.setDescription("Cisco Firepower aaa:ConsoleAuth:rn managed object property")
_CfprApAaaConsoleAuthDescr_Type = SnmpAdminString
_CfprApAaaConsoleAuthDescr_Object = MibTableColumn
cfprApAaaConsoleAuthDescr = _CfprApAaaConsoleAuthDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 4),
    _CfprApAaaConsoleAuthDescr_Type()
)
cfprApAaaConsoleAuthDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthDescr.setDescription("Cisco Firepower aaa:ConsoleAuth:descr managed object property")
_CfprApAaaConsoleAuthName_Type = SnmpAdminString
_CfprApAaaConsoleAuthName_Object = MibTableColumn
cfprApAaaConsoleAuthName = _CfprApAaaConsoleAuthName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 5),
    _CfprApAaaConsoleAuthName_Type()
)
cfprApAaaConsoleAuthName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthName.setDescription("Cisco Firepower aaa:ConsoleAuth:name managed object property")
_CfprApAaaConsoleAuthOperProviderGroup_Type = SnmpAdminString
_CfprApAaaConsoleAuthOperProviderGroup_Object = MibTableColumn
cfprApAaaConsoleAuthOperProviderGroup = _CfprApAaaConsoleAuthOperProviderGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 6),
    _CfprApAaaConsoleAuthOperProviderGroup_Type()
)
cfprApAaaConsoleAuthOperProviderGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthOperProviderGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthOperProviderGroup.setDescription("Cisco Firepower aaa:ConsoleAuth:operProviderGroup managed object property")
_CfprApAaaConsoleAuthOperRealm_Type = CfprApAaaRealm
_CfprApAaaConsoleAuthOperRealm_Object = MibTableColumn
cfprApAaaConsoleAuthOperRealm = _CfprApAaaConsoleAuthOperRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 7),
    _CfprApAaaConsoleAuthOperRealm_Type()
)
cfprApAaaConsoleAuthOperRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthOperRealm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthOperRealm.setDescription("Cisco Firepower aaa:ConsoleAuth:operRealm managed object property")
_CfprApAaaConsoleAuthProviderGroup_Type = SnmpAdminString
_CfprApAaaConsoleAuthProviderGroup_Object = MibTableColumn
cfprApAaaConsoleAuthProviderGroup = _CfprApAaaConsoleAuthProviderGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 8),
    _CfprApAaaConsoleAuthProviderGroup_Type()
)
cfprApAaaConsoleAuthProviderGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthProviderGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthProviderGroup.setDescription("Cisco Firepower aaa:ConsoleAuth:providerGroup managed object property")
_CfprApAaaConsoleAuthRealm_Type = CfprApAaaRealm
_CfprApAaaConsoleAuthRealm_Object = MibTableColumn
cfprApAaaConsoleAuthRealm = _CfprApAaaConsoleAuthRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 9),
    _CfprApAaaConsoleAuthRealm_Type()
)
cfprApAaaConsoleAuthRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthRealm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthRealm.setDescription("Cisco Firepower aaa:ConsoleAuth:realm managed object property")
_CfprApAaaConsoleAuthUse2Factor_Type = TruthValue
_CfprApAaaConsoleAuthUse2Factor_Object = MibTableColumn
cfprApAaaConsoleAuthUse2Factor = _CfprApAaaConsoleAuthUse2Factor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 5, 1, 10),
    _CfprApAaaConsoleAuthUse2Factor_Type()
)
cfprApAaaConsoleAuthUse2Factor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthUse2Factor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaConsoleAuthUse2Factor.setDescription("Cisco Firepower aaa:ConsoleAuth:use2Factor managed object property")
_CfprApAaaDefaultAuthTable_Object = MibTable
cfprApAaaDefaultAuthTable = _CfprApAaaDefaultAuthTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthTable.setDescription("Cisco Firepower aaa:DefaultAuth managed object table")
_CfprApAaaDefaultAuthEntry_Object = MibTableRow
cfprApAaaDefaultAuthEntry = _CfprApAaaDefaultAuthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1)
)
cfprApAaaDefaultAuthEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaDefaultAuthInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthEntry.setDescription("Entry for the cfprApAaaDefaultAuthTable table.")
_CfprApAaaDefaultAuthInstanceId_Type = CfprApManagedObjectId
_CfprApAaaDefaultAuthInstanceId_Object = MibTableColumn
cfprApAaaDefaultAuthInstanceId = _CfprApAaaDefaultAuthInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 1),
    _CfprApAaaDefaultAuthInstanceId_Type()
)
cfprApAaaDefaultAuthInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaDefaultAuthDn_Type = CfprApManagedObjectDn
_CfprApAaaDefaultAuthDn_Object = MibTableColumn
cfprApAaaDefaultAuthDn = _CfprApAaaDefaultAuthDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 2),
    _CfprApAaaDefaultAuthDn_Type()
)
cfprApAaaDefaultAuthDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthDn.setDescription("Cisco Firepower aaa:DefaultAuth:dn managed object property")
_CfprApAaaDefaultAuthRn_Type = SnmpAdminString
_CfprApAaaDefaultAuthRn_Object = MibTableColumn
cfprApAaaDefaultAuthRn = _CfprApAaaDefaultAuthRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 3),
    _CfprApAaaDefaultAuthRn_Type()
)
cfprApAaaDefaultAuthRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthRn.setDescription("Cisco Firepower aaa:DefaultAuth:rn managed object property")
_CfprApAaaDefaultAuthDescr_Type = SnmpAdminString
_CfprApAaaDefaultAuthDescr_Object = MibTableColumn
cfprApAaaDefaultAuthDescr = _CfprApAaaDefaultAuthDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 4),
    _CfprApAaaDefaultAuthDescr_Type()
)
cfprApAaaDefaultAuthDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthDescr.setDescription("Cisco Firepower aaa:DefaultAuth:descr managed object property")
_CfprApAaaDefaultAuthName_Type = SnmpAdminString
_CfprApAaaDefaultAuthName_Object = MibTableColumn
cfprApAaaDefaultAuthName = _CfprApAaaDefaultAuthName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 5),
    _CfprApAaaDefaultAuthName_Type()
)
cfprApAaaDefaultAuthName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthName.setDescription("Cisco Firepower aaa:DefaultAuth:name managed object property")
_CfprApAaaDefaultAuthOperProviderGroup_Type = SnmpAdminString
_CfprApAaaDefaultAuthOperProviderGroup_Object = MibTableColumn
cfprApAaaDefaultAuthOperProviderGroup = _CfprApAaaDefaultAuthOperProviderGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 6),
    _CfprApAaaDefaultAuthOperProviderGroup_Type()
)
cfprApAaaDefaultAuthOperProviderGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthOperProviderGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthOperProviderGroup.setDescription("Cisco Firepower aaa:DefaultAuth:operProviderGroup managed object property")
_CfprApAaaDefaultAuthOperRealm_Type = CfprApAaaRealm
_CfprApAaaDefaultAuthOperRealm_Object = MibTableColumn
cfprApAaaDefaultAuthOperRealm = _CfprApAaaDefaultAuthOperRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 7),
    _CfprApAaaDefaultAuthOperRealm_Type()
)
cfprApAaaDefaultAuthOperRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthOperRealm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthOperRealm.setDescription("Cisco Firepower aaa:DefaultAuth:operRealm managed object property")
_CfprApAaaDefaultAuthProviderGroup_Type = SnmpAdminString
_CfprApAaaDefaultAuthProviderGroup_Object = MibTableColumn
cfprApAaaDefaultAuthProviderGroup = _CfprApAaaDefaultAuthProviderGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 8),
    _CfprApAaaDefaultAuthProviderGroup_Type()
)
cfprApAaaDefaultAuthProviderGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthProviderGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthProviderGroup.setDescription("Cisco Firepower aaa:DefaultAuth:providerGroup managed object property")
_CfprApAaaDefaultAuthRealm_Type = CfprApAaaRealm
_CfprApAaaDefaultAuthRealm_Object = MibTableColumn
cfprApAaaDefaultAuthRealm = _CfprApAaaDefaultAuthRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 9),
    _CfprApAaaDefaultAuthRealm_Type()
)
cfprApAaaDefaultAuthRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthRealm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthRealm.setDescription("Cisco Firepower aaa:DefaultAuth:realm managed object property")
_CfprApAaaDefaultAuthRefreshPeriod_Type = Gauge32
_CfprApAaaDefaultAuthRefreshPeriod_Object = MibTableColumn
cfprApAaaDefaultAuthRefreshPeriod = _CfprApAaaDefaultAuthRefreshPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 10),
    _CfprApAaaDefaultAuthRefreshPeriod_Type()
)
cfprApAaaDefaultAuthRefreshPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthRefreshPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthRefreshPeriod.setDescription("Cisco Firepower aaa:DefaultAuth:refreshPeriod managed object property")
_CfprApAaaDefaultAuthSessionTimeout_Type = Gauge32
_CfprApAaaDefaultAuthSessionTimeout_Object = MibTableColumn
cfprApAaaDefaultAuthSessionTimeout = _CfprApAaaDefaultAuthSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 11),
    _CfprApAaaDefaultAuthSessionTimeout_Type()
)
cfprApAaaDefaultAuthSessionTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthSessionTimeout.setDescription("Cisco Firepower aaa:DefaultAuth:sessionTimeout managed object property")
_CfprApAaaDefaultAuthUse2Factor_Type = TruthValue
_CfprApAaaDefaultAuthUse2Factor_Object = MibTableColumn
cfprApAaaDefaultAuthUse2Factor = _CfprApAaaDefaultAuthUse2Factor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 6, 1, 12),
    _CfprApAaaDefaultAuthUse2Factor_Type()
)
cfprApAaaDefaultAuthUse2Factor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthUse2Factor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDefaultAuthUse2Factor.setDescription("Cisco Firepower aaa:DefaultAuth:use2Factor managed object property")
_CfprApAaaDomainTable_Object = MibTable
cfprApAaaDomainTable = _CfprApAaaDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cfprApAaaDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainTable.setDescription("Cisco Firepower aaa:Domain managed object table")
_CfprApAaaDomainEntry_Object = MibTableRow
cfprApAaaDomainEntry = _CfprApAaaDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1)
)
cfprApAaaDomainEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaDomainInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainEntry.setDescription("Entry for the cfprApAaaDomainTable table.")
_CfprApAaaDomainInstanceId_Type = CfprApManagedObjectId
_CfprApAaaDomainInstanceId_Object = MibTableColumn
cfprApAaaDomainInstanceId = _CfprApAaaDomainInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1, 1),
    _CfprApAaaDomainInstanceId_Type()
)
cfprApAaaDomainInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaDomainInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaDomainDn_Type = CfprApManagedObjectDn
_CfprApAaaDomainDn_Object = MibTableColumn
cfprApAaaDomainDn = _CfprApAaaDomainDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1, 2),
    _CfprApAaaDomainDn_Type()
)
cfprApAaaDomainDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainDn.setDescription("Cisco Firepower aaa:Domain:dn managed object property")
_CfprApAaaDomainRn_Type = SnmpAdminString
_CfprApAaaDomainRn_Object = MibTableColumn
cfprApAaaDomainRn = _CfprApAaaDomainRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1, 3),
    _CfprApAaaDomainRn_Type()
)
cfprApAaaDomainRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainRn.setDescription("Cisco Firepower aaa:Domain:rn managed object property")
_CfprApAaaDomainDescr_Type = SnmpAdminString
_CfprApAaaDomainDescr_Object = MibTableColumn
cfprApAaaDomainDescr = _CfprApAaaDomainDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1, 4),
    _CfprApAaaDomainDescr_Type()
)
cfprApAaaDomainDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainDescr.setDescription("Cisco Firepower aaa:Domain:descr managed object property")
_CfprApAaaDomainName_Type = SnmpAdminString
_CfprApAaaDomainName_Object = MibTableColumn
cfprApAaaDomainName = _CfprApAaaDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1, 5),
    _CfprApAaaDomainName_Type()
)
cfprApAaaDomainName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainName.setDescription("Cisco Firepower aaa:Domain:name managed object property")
_CfprApAaaDomainRefreshPeriod_Type = Gauge32
_CfprApAaaDomainRefreshPeriod_Object = MibTableColumn
cfprApAaaDomainRefreshPeriod = _CfprApAaaDomainRefreshPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1, 6),
    _CfprApAaaDomainRefreshPeriod_Type()
)
cfprApAaaDomainRefreshPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainRefreshPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainRefreshPeriod.setDescription("Cisco Firepower aaa:Domain:refreshPeriod managed object property")
_CfprApAaaDomainSessionTimeout_Type = Gauge32
_CfprApAaaDomainSessionTimeout_Object = MibTableColumn
cfprApAaaDomainSessionTimeout = _CfprApAaaDomainSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 7, 1, 7),
    _CfprApAaaDomainSessionTimeout_Type()
)
cfprApAaaDomainSessionTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainSessionTimeout.setDescription("Cisco Firepower aaa:Domain:sessionTimeout managed object property")
_CfprApAaaDomainAuthTable_Object = MibTable
cfprApAaaDomainAuthTable = _CfprApAaaDomainAuthTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8)
)
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthTable.setDescription("Cisco Firepower aaa:DomainAuth managed object table")
_CfprApAaaDomainAuthEntry_Object = MibTableRow
cfprApAaaDomainAuthEntry = _CfprApAaaDomainAuthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1)
)
cfprApAaaDomainAuthEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaDomainAuthInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthEntry.setDescription("Entry for the cfprApAaaDomainAuthTable table.")
_CfprApAaaDomainAuthInstanceId_Type = CfprApManagedObjectId
_CfprApAaaDomainAuthInstanceId_Object = MibTableColumn
cfprApAaaDomainAuthInstanceId = _CfprApAaaDomainAuthInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 1),
    _CfprApAaaDomainAuthInstanceId_Type()
)
cfprApAaaDomainAuthInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaDomainAuthDn_Type = CfprApManagedObjectDn
_CfprApAaaDomainAuthDn_Object = MibTableColumn
cfprApAaaDomainAuthDn = _CfprApAaaDomainAuthDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 2),
    _CfprApAaaDomainAuthDn_Type()
)
cfprApAaaDomainAuthDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthDn.setDescription("Cisco Firepower aaa:DomainAuth:dn managed object property")
_CfprApAaaDomainAuthRn_Type = SnmpAdminString
_CfprApAaaDomainAuthRn_Object = MibTableColumn
cfprApAaaDomainAuthRn = _CfprApAaaDomainAuthRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 3),
    _CfprApAaaDomainAuthRn_Type()
)
cfprApAaaDomainAuthRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthRn.setDescription("Cisco Firepower aaa:DomainAuth:rn managed object property")
_CfprApAaaDomainAuthDescr_Type = SnmpAdminString
_CfprApAaaDomainAuthDescr_Object = MibTableColumn
cfprApAaaDomainAuthDescr = _CfprApAaaDomainAuthDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 4),
    _CfprApAaaDomainAuthDescr_Type()
)
cfprApAaaDomainAuthDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthDescr.setDescription("Cisco Firepower aaa:DomainAuth:descr managed object property")
_CfprApAaaDomainAuthName_Type = SnmpAdminString
_CfprApAaaDomainAuthName_Object = MibTableColumn
cfprApAaaDomainAuthName = _CfprApAaaDomainAuthName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 5),
    _CfprApAaaDomainAuthName_Type()
)
cfprApAaaDomainAuthName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthName.setDescription("Cisco Firepower aaa:DomainAuth:name managed object property")
_CfprApAaaDomainAuthOperProviderGroup_Type = SnmpAdminString
_CfprApAaaDomainAuthOperProviderGroup_Object = MibTableColumn
cfprApAaaDomainAuthOperProviderGroup = _CfprApAaaDomainAuthOperProviderGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 6),
    _CfprApAaaDomainAuthOperProviderGroup_Type()
)
cfprApAaaDomainAuthOperProviderGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthOperProviderGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthOperProviderGroup.setDescription("Cisco Firepower aaa:DomainAuth:operProviderGroup managed object property")
_CfprApAaaDomainAuthOperRealm_Type = CfprApAaaRealm
_CfprApAaaDomainAuthOperRealm_Object = MibTableColumn
cfprApAaaDomainAuthOperRealm = _CfprApAaaDomainAuthOperRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 7),
    _CfprApAaaDomainAuthOperRealm_Type()
)
cfprApAaaDomainAuthOperRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthOperRealm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthOperRealm.setDescription("Cisco Firepower aaa:DomainAuth:operRealm managed object property")
_CfprApAaaDomainAuthProviderGroup_Type = SnmpAdminString
_CfprApAaaDomainAuthProviderGroup_Object = MibTableColumn
cfprApAaaDomainAuthProviderGroup = _CfprApAaaDomainAuthProviderGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 8),
    _CfprApAaaDomainAuthProviderGroup_Type()
)
cfprApAaaDomainAuthProviderGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthProviderGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthProviderGroup.setDescription("Cisco Firepower aaa:DomainAuth:providerGroup managed object property")
_CfprApAaaDomainAuthRealm_Type = CfprApAaaDomainAuthRealm
_CfprApAaaDomainAuthRealm_Object = MibTableColumn
cfprApAaaDomainAuthRealm = _CfprApAaaDomainAuthRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 9),
    _CfprApAaaDomainAuthRealm_Type()
)
cfprApAaaDomainAuthRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthRealm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthRealm.setDescription("Cisco Firepower aaa:DomainAuth:realm managed object property")
_CfprApAaaDomainAuthUse2Factor_Type = TruthValue
_CfprApAaaDomainAuthUse2Factor_Object = MibTableColumn
cfprApAaaDomainAuthUse2Factor = _CfprApAaaDomainAuthUse2Factor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 8, 1, 10),
    _CfprApAaaDomainAuthUse2Factor_Type()
)
cfprApAaaDomainAuthUse2Factor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthUse2Factor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaDomainAuthUse2Factor.setDescription("Cisco Firepower aaa:DomainAuth:use2Factor managed object property")
_CfprApAaaEpAuthProfileTable_Object = MibTable
cfprApAaaEpAuthProfileTable = _CfprApAaaEpAuthProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9)
)
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileTable.setDescription("Cisco Firepower aaa:EpAuthProfile managed object table")
_CfprApAaaEpAuthProfileEntry_Object = MibTableRow
cfprApAaaEpAuthProfileEntry = _CfprApAaaEpAuthProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1)
)
cfprApAaaEpAuthProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaEpAuthProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileEntry.setDescription("Entry for the cfprApAaaEpAuthProfileTable table.")
_CfprApAaaEpAuthProfileInstanceId_Type = CfprApManagedObjectId
_CfprApAaaEpAuthProfileInstanceId_Object = MibTableColumn
cfprApAaaEpAuthProfileInstanceId = _CfprApAaaEpAuthProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 1),
    _CfprApAaaEpAuthProfileInstanceId_Type()
)
cfprApAaaEpAuthProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaEpAuthProfileDn_Type = CfprApManagedObjectDn
_CfprApAaaEpAuthProfileDn_Object = MibTableColumn
cfprApAaaEpAuthProfileDn = _CfprApAaaEpAuthProfileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 2),
    _CfprApAaaEpAuthProfileDn_Type()
)
cfprApAaaEpAuthProfileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileDn.setDescription("Cisco Firepower aaa:EpAuthProfile:dn managed object property")
_CfprApAaaEpAuthProfileRn_Type = SnmpAdminString
_CfprApAaaEpAuthProfileRn_Object = MibTableColumn
cfprApAaaEpAuthProfileRn = _CfprApAaaEpAuthProfileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 3),
    _CfprApAaaEpAuthProfileRn_Type()
)
cfprApAaaEpAuthProfileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileRn.setDescription("Cisco Firepower aaa:EpAuthProfile:rn managed object property")
_CfprApAaaEpAuthProfileDescr_Type = SnmpAdminString
_CfprApAaaEpAuthProfileDescr_Object = MibTableColumn
cfprApAaaEpAuthProfileDescr = _CfprApAaaEpAuthProfileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 4),
    _CfprApAaaEpAuthProfileDescr_Type()
)
cfprApAaaEpAuthProfileDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileDescr.setDescription("Cisco Firepower aaa:EpAuthProfile:descr managed object property")
_CfprApAaaEpAuthProfileIntId_Type = SnmpAdminString
_CfprApAaaEpAuthProfileIntId_Object = MibTableColumn
cfprApAaaEpAuthProfileIntId = _CfprApAaaEpAuthProfileIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 5),
    _CfprApAaaEpAuthProfileIntId_Type()
)
cfprApAaaEpAuthProfileIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileIntId.setDescription("Cisco Firepower aaa:EpAuthProfile:intId managed object property")
_CfprApAaaEpAuthProfileIpmiOverLan_Type = CfprApAaaIpmiOverLan
_CfprApAaaEpAuthProfileIpmiOverLan_Object = MibTableColumn
cfprApAaaEpAuthProfileIpmiOverLan = _CfprApAaaEpAuthProfileIpmiOverLan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 6),
    _CfprApAaaEpAuthProfileIpmiOverLan_Type()
)
cfprApAaaEpAuthProfileIpmiOverLan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileIpmiOverLan.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileIpmiOverLan.setDescription("Cisco Firepower aaa:EpAuthProfile:ipmiOverLan managed object property")
_CfprApAaaEpAuthProfileName_Type = SnmpAdminString
_CfprApAaaEpAuthProfileName_Object = MibTableColumn
cfprApAaaEpAuthProfileName = _CfprApAaaEpAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 7),
    _CfprApAaaEpAuthProfileName_Type()
)
cfprApAaaEpAuthProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfileName.setDescription("Cisco Firepower aaa:EpAuthProfile:name managed object property")
_CfprApAaaEpAuthProfilePolicyLevel_Type = Gauge32
_CfprApAaaEpAuthProfilePolicyLevel_Object = MibTableColumn
cfprApAaaEpAuthProfilePolicyLevel = _CfprApAaaEpAuthProfilePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 8),
    _CfprApAaaEpAuthProfilePolicyLevel_Type()
)
cfprApAaaEpAuthProfilePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfilePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfilePolicyLevel.setDescription("Cisco Firepower aaa:EpAuthProfile:policyLevel managed object property")
_CfprApAaaEpAuthProfilePolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaEpAuthProfilePolicyOwner_Object = MibTableColumn
cfprApAaaEpAuthProfilePolicyOwner = _CfprApAaaEpAuthProfilePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 9, 1, 9),
    _CfprApAaaEpAuthProfilePolicyOwner_Type()
)
cfprApAaaEpAuthProfilePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfilePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpAuthProfilePolicyOwner.setDescription("Cisco Firepower aaa:EpAuthProfile:policyOwner managed object property")
_CfprApAaaEpFsmTable_Object = MibTable
cfprApAaaEpFsmTable = _CfprApAaaEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10)
)
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTable.setDescription("Cisco Firepower aaa:EpFsm managed object table")
_CfprApAaaEpFsmEntry_Object = MibTableRow
cfprApAaaEpFsmEntry = _CfprApAaaEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1)
)
cfprApAaaEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmEntry.setDescription("Entry for the cfprApAaaEpFsmTable table.")
_CfprApAaaEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaEpFsmInstanceId_Object = MibTableColumn
cfprApAaaEpFsmInstanceId = _CfprApAaaEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 1),
    _CfprApAaaEpFsmInstanceId_Type()
)
cfprApAaaEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaEpFsmDn_Type = CfprApManagedObjectDn
_CfprApAaaEpFsmDn_Object = MibTableColumn
cfprApAaaEpFsmDn = _CfprApAaaEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 2),
    _CfprApAaaEpFsmDn_Type()
)
cfprApAaaEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmDn.setDescription("Cisco Firepower aaa:EpFsm:dn managed object property")
_CfprApAaaEpFsmRn_Type = SnmpAdminString
_CfprApAaaEpFsmRn_Object = MibTableColumn
cfprApAaaEpFsmRn = _CfprApAaaEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 3),
    _CfprApAaaEpFsmRn_Type()
)
cfprApAaaEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRn.setDescription("Cisco Firepower aaa:EpFsm:rn managed object property")
_CfprApAaaEpFsmCompletionTime_Type = DateAndTime
_CfprApAaaEpFsmCompletionTime_Object = MibTableColumn
cfprApAaaEpFsmCompletionTime = _CfprApAaaEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 4),
    _CfprApAaaEpFsmCompletionTime_Type()
)
cfprApAaaEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmCompletionTime.setDescription("Cisco Firepower aaa:EpFsm:completionTime managed object property")
_CfprApAaaEpFsmCurrentFsm_Type = CfprApAaaEpFsmCurrentFsm
_CfprApAaaEpFsmCurrentFsm_Object = MibTableColumn
cfprApAaaEpFsmCurrentFsm = _CfprApAaaEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 5),
    _CfprApAaaEpFsmCurrentFsm_Type()
)
cfprApAaaEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmCurrentFsm.setDescription("Cisco Firepower aaa:EpFsm:currentFsm managed object property")
_CfprApAaaEpFsmDescr_Type = SnmpAdminString
_CfprApAaaEpFsmDescr_Object = MibTableColumn
cfprApAaaEpFsmDescr = _CfprApAaaEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 6),
    _CfprApAaaEpFsmDescr_Type()
)
cfprApAaaEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmDescr.setDescription("Cisco Firepower aaa:EpFsm:descr managed object property")
_CfprApAaaEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaEpFsmFsmStatus_Object = MibTableColumn
cfprApAaaEpFsmFsmStatus = _CfprApAaaEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 7),
    _CfprApAaaEpFsmFsmStatus_Type()
)
cfprApAaaEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmFsmStatus.setDescription("Cisco Firepower aaa:EpFsm:fsmStatus managed object property")
_CfprApAaaEpFsmProgress_Type = Gauge32
_CfprApAaaEpFsmProgress_Object = MibTableColumn
cfprApAaaEpFsmProgress = _CfprApAaaEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 8),
    _CfprApAaaEpFsmProgress_Type()
)
cfprApAaaEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmProgress.setDescription("Cisco Firepower aaa:EpFsm:progress managed object property")
_CfprApAaaEpFsmRmtErrCode_Type = Gauge32
_CfprApAaaEpFsmRmtErrCode_Object = MibTableColumn
cfprApAaaEpFsmRmtErrCode = _CfprApAaaEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 9),
    _CfprApAaaEpFsmRmtErrCode_Type()
)
cfprApAaaEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRmtErrCode.setDescription("Cisco Firepower aaa:EpFsm:rmtErrCode managed object property")
_CfprApAaaEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApAaaEpFsmRmtErrDescr_Object = MibTableColumn
cfprApAaaEpFsmRmtErrDescr = _CfprApAaaEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 10),
    _CfprApAaaEpFsmRmtErrDescr_Type()
)
cfprApAaaEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRmtErrDescr.setDescription("Cisco Firepower aaa:EpFsm:rmtErrDescr managed object property")
_CfprApAaaEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaEpFsmRmtRslt_Object = MibTableColumn
cfprApAaaEpFsmRmtRslt = _CfprApAaaEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 10, 1, 11),
    _CfprApAaaEpFsmRmtRslt_Type()
)
cfprApAaaEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmRmtRslt.setDescription("Cisco Firepower aaa:EpFsm:rmtRslt managed object property")
_CfprApAaaEpFsmStageTable_Object = MibTable
cfprApAaaEpFsmStageTable = _CfprApAaaEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11)
)
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageTable.setDescription("Cisco Firepower aaa:EpFsmStage managed object table")
_CfprApAaaEpFsmStageEntry_Object = MibTableRow
cfprApAaaEpFsmStageEntry = _CfprApAaaEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1)
)
cfprApAaaEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageEntry.setDescription("Entry for the cfprApAaaEpFsmStageTable table.")
_CfprApAaaEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApAaaEpFsmStageInstanceId_Object = MibTableColumn
cfprApAaaEpFsmStageInstanceId = _CfprApAaaEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 1),
    _CfprApAaaEpFsmStageInstanceId_Type()
)
cfprApAaaEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApAaaEpFsmStageDn_Object = MibTableColumn
cfprApAaaEpFsmStageDn = _CfprApAaaEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 2),
    _CfprApAaaEpFsmStageDn_Type()
)
cfprApAaaEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageDn.setDescription("Cisco Firepower aaa:EpFsmStage:dn managed object property")
_CfprApAaaEpFsmStageRn_Type = SnmpAdminString
_CfprApAaaEpFsmStageRn_Object = MibTableColumn
cfprApAaaEpFsmStageRn = _CfprApAaaEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 3),
    _CfprApAaaEpFsmStageRn_Type()
)
cfprApAaaEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageRn.setDescription("Cisco Firepower aaa:EpFsmStage:rn managed object property")
_CfprApAaaEpFsmStageDescr_Type = SnmpAdminString
_CfprApAaaEpFsmStageDescr_Object = MibTableColumn
cfprApAaaEpFsmStageDescr = _CfprApAaaEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 4),
    _CfprApAaaEpFsmStageDescr_Type()
)
cfprApAaaEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageDescr.setDescription("Cisco Firepower aaa:EpFsmStage:descr managed object property")
_CfprApAaaEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApAaaEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApAaaEpFsmStageLastUpdateTime = _CfprApAaaEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 5),
    _CfprApAaaEpFsmStageLastUpdateTime_Type()
)
cfprApAaaEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageLastUpdateTime.setDescription("Cisco Firepower aaa:EpFsmStage:lastUpdateTime managed object property")
_CfprApAaaEpFsmStageName_Type = CfprApAaaEpFsmStageName
_CfprApAaaEpFsmStageName_Object = MibTableColumn
cfprApAaaEpFsmStageName = _CfprApAaaEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 6),
    _CfprApAaaEpFsmStageName_Type()
)
cfprApAaaEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageName.setDescription("Cisco Firepower aaa:EpFsmStage:name managed object property")
_CfprApAaaEpFsmStageOrder_Type = Gauge32
_CfprApAaaEpFsmStageOrder_Object = MibTableColumn
cfprApAaaEpFsmStageOrder = _CfprApAaaEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 7),
    _CfprApAaaEpFsmStageOrder_Type()
)
cfprApAaaEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageOrder.setDescription("Cisco Firepower aaa:EpFsmStage:order managed object property")
_CfprApAaaEpFsmStageRetry_Type = Gauge32
_CfprApAaaEpFsmStageRetry_Object = MibTableColumn
cfprApAaaEpFsmStageRetry = _CfprApAaaEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 8),
    _CfprApAaaEpFsmStageRetry_Type()
)
cfprApAaaEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageRetry.setDescription("Cisco Firepower aaa:EpFsmStage:retry managed object property")
_CfprApAaaEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaEpFsmStageStageStatus_Object = MibTableColumn
cfprApAaaEpFsmStageStageStatus = _CfprApAaaEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 11, 1, 9),
    _CfprApAaaEpFsmStageStageStatus_Type()
)
cfprApAaaEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmStageStageStatus.setDescription("Cisco Firepower aaa:EpFsmStage:stageStatus managed object property")
_CfprApAaaEpFsmTaskTable_Object = MibTable
cfprApAaaEpFsmTaskTable = _CfprApAaaEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12)
)
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskTable.setDescription("Cisco Firepower aaa:EpFsmTask managed object table")
_CfprApAaaEpFsmTaskEntry_Object = MibTableRow
cfprApAaaEpFsmTaskEntry = _CfprApAaaEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1)
)
cfprApAaaEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskEntry.setDescription("Entry for the cfprApAaaEpFsmTaskTable table.")
_CfprApAaaEpFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApAaaEpFsmTaskInstanceId_Object = MibTableColumn
cfprApAaaEpFsmTaskInstanceId = _CfprApAaaEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1, 1),
    _CfprApAaaEpFsmTaskInstanceId_Type()
)
cfprApAaaEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaEpFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApAaaEpFsmTaskDn_Object = MibTableColumn
cfprApAaaEpFsmTaskDn = _CfprApAaaEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1, 2),
    _CfprApAaaEpFsmTaskDn_Type()
)
cfprApAaaEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskDn.setDescription("Cisco Firepower aaa:EpFsmTask:dn managed object property")
_CfprApAaaEpFsmTaskRn_Type = SnmpAdminString
_CfprApAaaEpFsmTaskRn_Object = MibTableColumn
cfprApAaaEpFsmTaskRn = _CfprApAaaEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1, 3),
    _CfprApAaaEpFsmTaskRn_Type()
)
cfprApAaaEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskRn.setDescription("Cisco Firepower aaa:EpFsmTask:rn managed object property")
_CfprApAaaEpFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApAaaEpFsmTaskCompletion_Object = MibTableColumn
cfprApAaaEpFsmTaskCompletion = _CfprApAaaEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1, 4),
    _CfprApAaaEpFsmTaskCompletion_Type()
)
cfprApAaaEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskCompletion.setDescription("Cisco Firepower aaa:EpFsmTask:completion managed object property")
_CfprApAaaEpFsmTaskFlags_Type = CfprApFsmFlags
_CfprApAaaEpFsmTaskFlags_Object = MibTableColumn
cfprApAaaEpFsmTaskFlags = _CfprApAaaEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1, 5),
    _CfprApAaaEpFsmTaskFlags_Type()
)
cfprApAaaEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskFlags.setDescription("Cisco Firepower aaa:EpFsmTask:flags managed object property")
_CfprApAaaEpFsmTaskItem_Type = CfprApAaaEpFsmTaskItem
_CfprApAaaEpFsmTaskItem_Object = MibTableColumn
cfprApAaaEpFsmTaskItem = _CfprApAaaEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1, 6),
    _CfprApAaaEpFsmTaskItem_Type()
)
cfprApAaaEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskItem.setDescription("Cisco Firepower aaa:EpFsmTask:item managed object property")
_CfprApAaaEpFsmTaskSeqId_Type = Gauge32
_CfprApAaaEpFsmTaskSeqId_Object = MibTableColumn
cfprApAaaEpFsmTaskSeqId = _CfprApAaaEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 12, 1, 7),
    _CfprApAaaEpFsmTaskSeqId_Type()
)
cfprApAaaEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpFsmTaskSeqId.setDescription("Cisco Firepower aaa:EpFsmTask:seqId managed object property")
_CfprApAaaEpLoginTable_Object = MibTable
cfprApAaaEpLoginTable = _CfprApAaaEpLoginTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13)
)
if mibBuilder.loadTexts:
    cfprApAaaEpLoginTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginTable.setDescription("Cisco Firepower aaa:EpLogin managed object table")
_CfprApAaaEpLoginEntry_Object = MibTableRow
cfprApAaaEpLoginEntry = _CfprApAaaEpLoginEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1)
)
cfprApAaaEpLoginEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaEpLoginInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaEpLoginEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginEntry.setDescription("Entry for the cfprApAaaEpLoginTable table.")
_CfprApAaaEpLoginInstanceId_Type = CfprApManagedObjectId
_CfprApAaaEpLoginInstanceId_Object = MibTableColumn
cfprApAaaEpLoginInstanceId = _CfprApAaaEpLoginInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 1),
    _CfprApAaaEpLoginInstanceId_Type()
)
cfprApAaaEpLoginInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaEpLoginDn_Type = CfprApManagedObjectDn
_CfprApAaaEpLoginDn_Object = MibTableColumn
cfprApAaaEpLoginDn = _CfprApAaaEpLoginDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 2),
    _CfprApAaaEpLoginDn_Type()
)
cfprApAaaEpLoginDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginDn.setDescription("Cisco Firepower aaa:EpLogin:dn managed object property")
_CfprApAaaEpLoginRn_Type = SnmpAdminString
_CfprApAaaEpLoginRn_Object = MibTableColumn
cfprApAaaEpLoginRn = _CfprApAaaEpLoginRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 3),
    _CfprApAaaEpLoginRn_Type()
)
cfprApAaaEpLoginRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginRn.setDescription("Cisco Firepower aaa:EpLogin:rn managed object property")
_CfprApAaaEpLoginDescr_Type = SnmpAdminString
_CfprApAaaEpLoginDescr_Object = MibTableColumn
cfprApAaaEpLoginDescr = _CfprApAaaEpLoginDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 4),
    _CfprApAaaEpLoginDescr_Type()
)
cfprApAaaEpLoginDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginDescr.setDescription("Cisco Firepower aaa:EpLogin:descr managed object property")
_CfprApAaaEpLoginId_Type = SnmpAdminString
_CfprApAaaEpLoginId_Object = MibTableColumn
cfprApAaaEpLoginId = _CfprApAaaEpLoginId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 5),
    _CfprApAaaEpLoginId_Type()
)
cfprApAaaEpLoginId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginId.setDescription("Cisco Firepower aaa:EpLogin:id managed object property")
_CfprApAaaEpLoginIntId_Type = SnmpAdminString
_CfprApAaaEpLoginIntId_Object = MibTableColumn
cfprApAaaEpLoginIntId = _CfprApAaaEpLoginIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 6),
    _CfprApAaaEpLoginIntId_Type()
)
cfprApAaaEpLoginIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginIntId.setDescription("Cisco Firepower aaa:EpLogin:intId managed object property")
_CfprApAaaEpLoginLocalHost_Type = SnmpAdminString
_CfprApAaaEpLoginLocalHost_Object = MibTableColumn
cfprApAaaEpLoginLocalHost = _CfprApAaaEpLoginLocalHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 7),
    _CfprApAaaEpLoginLocalHost_Type()
)
cfprApAaaEpLoginLocalHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginLocalHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginLocalHost.setDescription("Cisco Firepower aaa:EpLogin:localHost managed object property")
_CfprApAaaEpLoginName_Type = SnmpAdminString
_CfprApAaaEpLoginName_Object = MibTableColumn
cfprApAaaEpLoginName = _CfprApAaaEpLoginName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 8),
    _CfprApAaaEpLoginName_Type()
)
cfprApAaaEpLoginName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginName.setDescription("Cisco Firepower aaa:EpLogin:name managed object property")
_CfprApAaaEpLoginPolicyLevel_Type = Gauge32
_CfprApAaaEpLoginPolicyLevel_Object = MibTableColumn
cfprApAaaEpLoginPolicyLevel = _CfprApAaaEpLoginPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 9),
    _CfprApAaaEpLoginPolicyLevel_Type()
)
cfprApAaaEpLoginPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginPolicyLevel.setDescription("Cisco Firepower aaa:EpLogin:policyLevel managed object property")
_CfprApAaaEpLoginPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaEpLoginPolicyOwner_Object = MibTableColumn
cfprApAaaEpLoginPolicyOwner = _CfprApAaaEpLoginPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 10),
    _CfprApAaaEpLoginPolicyOwner_Type()
)
cfprApAaaEpLoginPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginPolicyOwner.setDescription("Cisco Firepower aaa:EpLogin:policyOwner managed object property")
_CfprApAaaEpLoginRemoteHost_Type = SnmpAdminString
_CfprApAaaEpLoginRemoteHost_Object = MibTableColumn
cfprApAaaEpLoginRemoteHost = _CfprApAaaEpLoginRemoteHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 11),
    _CfprApAaaEpLoginRemoteHost_Type()
)
cfprApAaaEpLoginRemoteHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginRemoteHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginRemoteHost.setDescription("Cisco Firepower aaa:EpLogin:remoteHost managed object property")
_CfprApAaaEpLoginSession_Type = CfprApAaaSession
_CfprApAaaEpLoginSession_Object = MibTableColumn
cfprApAaaEpLoginSession = _CfprApAaaEpLoginSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 12),
    _CfprApAaaEpLoginSession_Type()
)
cfprApAaaEpLoginSession.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginSession.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginSession.setDescription("Cisco Firepower aaa:EpLogin:session managed object property")
_CfprApAaaEpLoginSwitchId_Type = CfprApNetworkSwitchId
_CfprApAaaEpLoginSwitchId_Object = MibTableColumn
cfprApAaaEpLoginSwitchId = _CfprApAaaEpLoginSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 13, 1, 13),
    _CfprApAaaEpLoginSwitchId_Type()
)
cfprApAaaEpLoginSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpLoginSwitchId.setDescription("Cisco Firepower aaa:EpLogin:switchId managed object property")
_CfprApAaaEpUserTable_Object = MibTable
cfprApAaaEpUserTable = _CfprApAaaEpUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14)
)
if mibBuilder.loadTexts:
    cfprApAaaEpUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserTable.setDescription("Cisco Firepower aaa:EpUser managed object table")
_CfprApAaaEpUserEntry_Object = MibTableRow
cfprApAaaEpUserEntry = _CfprApAaaEpUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1)
)
cfprApAaaEpUserEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaEpUserInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaEpUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserEntry.setDescription("Entry for the cfprApAaaEpUserTable table.")
_CfprApAaaEpUserInstanceId_Type = CfprApManagedObjectId
_CfprApAaaEpUserInstanceId_Object = MibTableColumn
cfprApAaaEpUserInstanceId = _CfprApAaaEpUserInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 1),
    _CfprApAaaEpUserInstanceId_Type()
)
cfprApAaaEpUserInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaEpUserInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaEpUserDn_Type = CfprApManagedObjectDn
_CfprApAaaEpUserDn_Object = MibTableColumn
cfprApAaaEpUserDn = _CfprApAaaEpUserDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 2),
    _CfprApAaaEpUserDn_Type()
)
cfprApAaaEpUserDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserDn.setDescription("Cisco Firepower aaa:EpUser:dn managed object property")
_CfprApAaaEpUserRn_Type = SnmpAdminString
_CfprApAaaEpUserRn_Object = MibTableColumn
cfprApAaaEpUserRn = _CfprApAaaEpUserRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 3),
    _CfprApAaaEpUserRn_Type()
)
cfprApAaaEpUserRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserRn.setDescription("Cisco Firepower aaa:EpUser:rn managed object property")
_CfprApAaaEpUserConfigState_Type = CfprApAaaConfigState
_CfprApAaaEpUserConfigState_Object = MibTableColumn
cfprApAaaEpUserConfigState = _CfprApAaaEpUserConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 4),
    _CfprApAaaEpUserConfigState_Type()
)
cfprApAaaEpUserConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserConfigState.setDescription("Cisco Firepower aaa:EpUser:configState managed object property")
_CfprApAaaEpUserConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaEpUserConfigStatusMessage_Object = MibTableColumn
cfprApAaaEpUserConfigStatusMessage = _CfprApAaaEpUserConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 5),
    _CfprApAaaEpUserConfigStatusMessage_Type()
)
cfprApAaaEpUserConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserConfigStatusMessage.setDescription("Cisco Firepower aaa:EpUser:configStatusMessage managed object property")
_CfprApAaaEpUserDescr_Type = SnmpAdminString
_CfprApAaaEpUserDescr_Object = MibTableColumn
cfprApAaaEpUserDescr = _CfprApAaaEpUserDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 6),
    _CfprApAaaEpUserDescr_Type()
)
cfprApAaaEpUserDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserDescr.setDescription("Cisco Firepower aaa:EpUser:descr managed object property")
_CfprApAaaEpUserName_Type = SnmpAdminString
_CfprApAaaEpUserName_Object = MibTableColumn
cfprApAaaEpUserName = _CfprApAaaEpUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 7),
    _CfprApAaaEpUserName_Type()
)
cfprApAaaEpUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserName.setDescription("Cisco Firepower aaa:EpUser:name managed object property")
_CfprApAaaEpUserPriv_Type = CfprApAaaEpAccess
_CfprApAaaEpUserPriv_Object = MibTableColumn
cfprApAaaEpUserPriv = _CfprApAaaEpUserPriv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 8),
    _CfprApAaaEpUserPriv_Type()
)
cfprApAaaEpUserPriv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserPriv.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserPriv.setDescription("Cisco Firepower aaa:EpUser:priv managed object property")
_CfprApAaaEpUserPwd_Type = SnmpAdminString
_CfprApAaaEpUserPwd_Object = MibTableColumn
cfprApAaaEpUserPwd = _CfprApAaaEpUserPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 9),
    _CfprApAaaEpUserPwd_Type()
)
cfprApAaaEpUserPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserPwd.setDescription("Cisco Firepower aaa:EpUser:pwd managed object property")
_CfprApAaaEpUserPwdSet_Type = TruthValue
_CfprApAaaEpUserPwdSet_Object = MibTableColumn
cfprApAaaEpUserPwdSet = _CfprApAaaEpUserPwdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 14, 1, 10),
    _CfprApAaaEpUserPwdSet_Type()
)
cfprApAaaEpUserPwdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaEpUserPwdSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaEpUserPwdSet.setDescription("Cisco Firepower aaa:EpUser:pwdSet managed object property")
_CfprApAaaExtMgmtCutThruTknTable_Object = MibTable
cfprApAaaExtMgmtCutThruTknTable = _CfprApAaaExtMgmtCutThruTknTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15)
)
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknTable.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn managed object table")
_CfprApAaaExtMgmtCutThruTknEntry_Object = MibTableRow
cfprApAaaExtMgmtCutThruTknEntry = _CfprApAaaExtMgmtCutThruTknEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1)
)
cfprApAaaExtMgmtCutThruTknEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaExtMgmtCutThruTknInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknEntry.setDescription("Entry for the cfprApAaaExtMgmtCutThruTknTable table.")
_CfprApAaaExtMgmtCutThruTknInstanceId_Type = CfprApManagedObjectId
_CfprApAaaExtMgmtCutThruTknInstanceId_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknInstanceId = _CfprApAaaExtMgmtCutThruTknInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 1),
    _CfprApAaaExtMgmtCutThruTknInstanceId_Type()
)
cfprApAaaExtMgmtCutThruTknInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaExtMgmtCutThruTknDn_Type = CfprApManagedObjectDn
_CfprApAaaExtMgmtCutThruTknDn_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknDn = _CfprApAaaExtMgmtCutThruTknDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 2),
    _CfprApAaaExtMgmtCutThruTknDn_Type()
)
cfprApAaaExtMgmtCutThruTknDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknDn.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:dn managed object property")
_CfprApAaaExtMgmtCutThruTknRn_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknRn_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknRn = _CfprApAaaExtMgmtCutThruTknRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 3),
    _CfprApAaaExtMgmtCutThruTknRn_Type()
)
cfprApAaaExtMgmtCutThruTknRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknRn.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:rn managed object property")
_CfprApAaaExtMgmtCutThruTknAuthDomain_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknAuthDomain_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknAuthDomain = _CfprApAaaExtMgmtCutThruTknAuthDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 4),
    _CfprApAaaExtMgmtCutThruTknAuthDomain_Type()
)
cfprApAaaExtMgmtCutThruTknAuthDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknAuthDomain.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknAuthDomain.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:authDomain managed object property")
_CfprApAaaExtMgmtCutThruTknAuthUser_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknAuthUser_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknAuthUser = _CfprApAaaExtMgmtCutThruTknAuthUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 5),
    _CfprApAaaExtMgmtCutThruTknAuthUser_Type()
)
cfprApAaaExtMgmtCutThruTknAuthUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknAuthUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknAuthUser.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:authUser managed object property")
_CfprApAaaExtMgmtCutThruTknCreationTime_Type = DateAndTime
_CfprApAaaExtMgmtCutThruTknCreationTime_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknCreationTime = _CfprApAaaExtMgmtCutThruTknCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 6),
    _CfprApAaaExtMgmtCutThruTknCreationTime_Type()
)
cfprApAaaExtMgmtCutThruTknCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknCreationTime.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:creationTime managed object property")
_CfprApAaaExtMgmtCutThruTknDescr_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknDescr_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknDescr = _CfprApAaaExtMgmtCutThruTknDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 7),
    _CfprApAaaExtMgmtCutThruTknDescr_Type()
)
cfprApAaaExtMgmtCutThruTknDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknDescr.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:descr managed object property")
_CfprApAaaExtMgmtCutThruTknIntId_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknIntId_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknIntId = _CfprApAaaExtMgmtCutThruTknIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 8),
    _CfprApAaaExtMgmtCutThruTknIntId_Type()
)
cfprApAaaExtMgmtCutThruTknIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknIntId.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:intId managed object property")
_CfprApAaaExtMgmtCutThruTknLocales_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknLocales_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknLocales = _CfprApAaaExtMgmtCutThruTknLocales_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 9),
    _CfprApAaaExtMgmtCutThruTknLocales_Type()
)
cfprApAaaExtMgmtCutThruTknLocales.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknLocales.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknLocales.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:locales managed object property")
_CfprApAaaExtMgmtCutThruTknName_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknName_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknName = _CfprApAaaExtMgmtCutThruTknName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 10),
    _CfprApAaaExtMgmtCutThruTknName_Type()
)
cfprApAaaExtMgmtCutThruTknName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknName.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:name managed object property")
_CfprApAaaExtMgmtCutThruTknPnDn_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknPnDn_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknPnDn = _CfprApAaaExtMgmtCutThruTknPnDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 11),
    _CfprApAaaExtMgmtCutThruTknPnDn_Type()
)
cfprApAaaExtMgmtCutThruTknPnDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPnDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPnDn.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:pnDn managed object property")
_CfprApAaaExtMgmtCutThruTknPolicyLevel_Type = Gauge32
_CfprApAaaExtMgmtCutThruTknPolicyLevel_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknPolicyLevel = _CfprApAaaExtMgmtCutThruTknPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 12),
    _CfprApAaaExtMgmtCutThruTknPolicyLevel_Type()
)
cfprApAaaExtMgmtCutThruTknPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPolicyLevel.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:policyLevel managed object property")
_CfprApAaaExtMgmtCutThruTknPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaExtMgmtCutThruTknPolicyOwner_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknPolicyOwner = _CfprApAaaExtMgmtCutThruTknPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 13),
    _CfprApAaaExtMgmtCutThruTknPolicyOwner_Type()
)
cfprApAaaExtMgmtCutThruTknPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPolicyOwner.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:policyOwner managed object property")
_CfprApAaaExtMgmtCutThruTknPriv_Type = CfprApAaaAccess
_CfprApAaaExtMgmtCutThruTknPriv_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknPriv = _CfprApAaaExtMgmtCutThruTknPriv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 14),
    _CfprApAaaExtMgmtCutThruTknPriv_Type()
)
cfprApAaaExtMgmtCutThruTknPriv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPriv.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknPriv.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:priv managed object property")
_CfprApAaaExtMgmtCutThruTknRemote_Type = TruthValue
_CfprApAaaExtMgmtCutThruTknRemote_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknRemote = _CfprApAaaExtMgmtCutThruTknRemote_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 15),
    _CfprApAaaExtMgmtCutThruTknRemote_Type()
)
cfprApAaaExtMgmtCutThruTknRemote.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknRemote.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknRemote.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:remote managed object property")
_CfprApAaaExtMgmtCutThruTknToken_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknToken_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknToken = _CfprApAaaExtMgmtCutThruTknToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 16),
    _CfprApAaaExtMgmtCutThruTknToken_Type()
)
cfprApAaaExtMgmtCutThruTknToken.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknToken.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknToken.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:token managed object property")
_CfprApAaaExtMgmtCutThruTknType_Type = CfprApAaaExtMgmtAccess
_CfprApAaaExtMgmtCutThruTknType_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknType = _CfprApAaaExtMgmtCutThruTknType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 17),
    _CfprApAaaExtMgmtCutThruTknType_Type()
)
cfprApAaaExtMgmtCutThruTknType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknType.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:type managed object property")
_CfprApAaaExtMgmtCutThruTknUser_Type = SnmpAdminString
_CfprApAaaExtMgmtCutThruTknUser_Object = MibTableColumn
cfprApAaaExtMgmtCutThruTknUser = _CfprApAaaExtMgmtCutThruTknUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 15, 1, 18),
    _CfprApAaaExtMgmtCutThruTknUser_Type()
)
cfprApAaaExtMgmtCutThruTknUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaExtMgmtCutThruTknUser.setDescription("Cisco Firepower aaa:ExtMgmtCutThruTkn:user managed object property")
_CfprApAaaLdapEpTable_Object = MibTable
cfprApAaaLdapEpTable = _CfprApAaaLdapEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16)
)
if mibBuilder.loadTexts:
    cfprApAaaLdapEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpTable.setDescription("Cisco Firepower aaa:LdapEp managed object table")
_CfprApAaaLdapEpEntry_Object = MibTableRow
cfprApAaaLdapEpEntry = _CfprApAaaLdapEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1)
)
cfprApAaaLdapEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLdapEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLdapEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpEntry.setDescription("Entry for the cfprApAaaLdapEpTable table.")
_CfprApAaaLdapEpInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLdapEpInstanceId_Object = MibTableColumn
cfprApAaaLdapEpInstanceId = _CfprApAaaLdapEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 1),
    _CfprApAaaLdapEpInstanceId_Type()
)
cfprApAaaLdapEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLdapEpDn_Type = CfprApManagedObjectDn
_CfprApAaaLdapEpDn_Object = MibTableColumn
cfprApAaaLdapEpDn = _CfprApAaaLdapEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 2),
    _CfprApAaaLdapEpDn_Type()
)
cfprApAaaLdapEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpDn.setDescription("Cisco Firepower aaa:LdapEp:dn managed object property")
_CfprApAaaLdapEpRn_Type = SnmpAdminString
_CfprApAaaLdapEpRn_Object = MibTableColumn
cfprApAaaLdapEpRn = _CfprApAaaLdapEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 3),
    _CfprApAaaLdapEpRn_Type()
)
cfprApAaaLdapEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpRn.setDescription("Cisco Firepower aaa:LdapEp:rn managed object property")
_CfprApAaaLdapEpAttribute_Type = SnmpAdminString
_CfprApAaaLdapEpAttribute_Object = MibTableColumn
cfprApAaaLdapEpAttribute = _CfprApAaaLdapEpAttribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 4),
    _CfprApAaaLdapEpAttribute_Type()
)
cfprApAaaLdapEpAttribute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpAttribute.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpAttribute.setDescription("Cisco Firepower aaa:LdapEp:attribute managed object property")
_CfprApAaaLdapEpBasedn_Type = SnmpAdminString
_CfprApAaaLdapEpBasedn_Object = MibTableColumn
cfprApAaaLdapEpBasedn = _CfprApAaaLdapEpBasedn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 5),
    _CfprApAaaLdapEpBasedn_Type()
)
cfprApAaaLdapEpBasedn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpBasedn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpBasedn.setDescription("Cisco Firepower aaa:LdapEp:basedn managed object property")
_CfprApAaaLdapEpDescr_Type = SnmpAdminString
_CfprApAaaLdapEpDescr_Object = MibTableColumn
cfprApAaaLdapEpDescr = _CfprApAaaLdapEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 6),
    _CfprApAaaLdapEpDescr_Type()
)
cfprApAaaLdapEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpDescr.setDescription("Cisco Firepower aaa:LdapEp:descr managed object property")
_CfprApAaaLdapEpFilter_Type = SnmpAdminString
_CfprApAaaLdapEpFilter_Object = MibTableColumn
cfprApAaaLdapEpFilter = _CfprApAaaLdapEpFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 7),
    _CfprApAaaLdapEpFilter_Type()
)
cfprApAaaLdapEpFilter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFilter.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFilter.setDescription("Cisco Firepower aaa:LdapEp:filter managed object property")
_CfprApAaaLdapEpFsmDescr_Type = SnmpAdminString
_CfprApAaaLdapEpFsmDescr_Object = MibTableColumn
cfprApAaaLdapEpFsmDescr = _CfprApAaaLdapEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 8),
    _CfprApAaaLdapEpFsmDescr_Type()
)
cfprApAaaLdapEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmDescr.setDescription("Cisco Firepower aaa:LdapEp:fsmDescr managed object property")
_CfprApAaaLdapEpFsmPrev_Type = SnmpAdminString
_CfprApAaaLdapEpFsmPrev_Object = MibTableColumn
cfprApAaaLdapEpFsmPrev = _CfprApAaaLdapEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 9),
    _CfprApAaaLdapEpFsmPrev_Type()
)
cfprApAaaLdapEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmPrev.setDescription("Cisco Firepower aaa:LdapEp:fsmPrev managed object property")
_CfprApAaaLdapEpFsmProgr_Type = Gauge32
_CfprApAaaLdapEpFsmProgr_Object = MibTableColumn
cfprApAaaLdapEpFsmProgr = _CfprApAaaLdapEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 10),
    _CfprApAaaLdapEpFsmProgr_Type()
)
cfprApAaaLdapEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmProgr.setDescription("Cisco Firepower aaa:LdapEp:fsmProgr managed object property")
_CfprApAaaLdapEpFsmRmtInvErrCode_Type = Gauge32
_CfprApAaaLdapEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApAaaLdapEpFsmRmtInvErrCode = _CfprApAaaLdapEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 11),
    _CfprApAaaLdapEpFsmRmtInvErrCode_Type()
)
cfprApAaaLdapEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtInvErrCode.setDescription("Cisco Firepower aaa:LdapEp:fsmRmtInvErrCode managed object property")
_CfprApAaaLdapEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApAaaLdapEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApAaaLdapEpFsmRmtInvErrDescr = _CfprApAaaLdapEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 12),
    _CfprApAaaLdapEpFsmRmtInvErrDescr_Type()
)
cfprApAaaLdapEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtInvErrDescr.setDescription("Cisco Firepower aaa:LdapEp:fsmRmtInvErrDescr managed object property")
_CfprApAaaLdapEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaLdapEpFsmRmtInvRslt_Object = MibTableColumn
cfprApAaaLdapEpFsmRmtInvRslt = _CfprApAaaLdapEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 13),
    _CfprApAaaLdapEpFsmRmtInvRslt_Type()
)
cfprApAaaLdapEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtInvRslt.setDescription("Cisco Firepower aaa:LdapEp:fsmRmtInvRslt managed object property")
_CfprApAaaLdapEpFsmStageDescr_Type = SnmpAdminString
_CfprApAaaLdapEpFsmStageDescr_Object = MibTableColumn
cfprApAaaLdapEpFsmStageDescr = _CfprApAaaLdapEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 14),
    _CfprApAaaLdapEpFsmStageDescr_Type()
)
cfprApAaaLdapEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageDescr.setDescription("Cisco Firepower aaa:LdapEp:fsmStageDescr managed object property")
_CfprApAaaLdapEpFsmStamp_Type = DateAndTime
_CfprApAaaLdapEpFsmStamp_Object = MibTableColumn
cfprApAaaLdapEpFsmStamp = _CfprApAaaLdapEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 15),
    _CfprApAaaLdapEpFsmStamp_Type()
)
cfprApAaaLdapEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStamp.setDescription("Cisco Firepower aaa:LdapEp:fsmStamp managed object property")
_CfprApAaaLdapEpFsmStatus_Type = SnmpAdminString
_CfprApAaaLdapEpFsmStatus_Object = MibTableColumn
cfprApAaaLdapEpFsmStatus = _CfprApAaaLdapEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 16),
    _CfprApAaaLdapEpFsmStatus_Type()
)
cfprApAaaLdapEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStatus.setDescription("Cisco Firepower aaa:LdapEp:fsmStatus managed object property")
_CfprApAaaLdapEpFsmTry_Type = Gauge32
_CfprApAaaLdapEpFsmTry_Object = MibTableColumn
cfprApAaaLdapEpFsmTry = _CfprApAaaLdapEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 17),
    _CfprApAaaLdapEpFsmTry_Type()
)
cfprApAaaLdapEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmTry.setDescription("Cisco Firepower aaa:LdapEp:fsmTry managed object property")
_CfprApAaaLdapEpIntId_Type = SnmpAdminString
_CfprApAaaLdapEpIntId_Object = MibTableColumn
cfprApAaaLdapEpIntId = _CfprApAaaLdapEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 18),
    _CfprApAaaLdapEpIntId_Type()
)
cfprApAaaLdapEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpIntId.setDescription("Cisco Firepower aaa:LdapEp:intId managed object property")
_CfprApAaaLdapEpName_Type = SnmpAdminString
_CfprApAaaLdapEpName_Object = MibTableColumn
cfprApAaaLdapEpName = _CfprApAaaLdapEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 19),
    _CfprApAaaLdapEpName_Type()
)
cfprApAaaLdapEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpName.setDescription("Cisco Firepower aaa:LdapEp:name managed object property")
_CfprApAaaLdapEpPolicyLevel_Type = Gauge32
_CfprApAaaLdapEpPolicyLevel_Object = MibTableColumn
cfprApAaaLdapEpPolicyLevel = _CfprApAaaLdapEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 20),
    _CfprApAaaLdapEpPolicyLevel_Type()
)
cfprApAaaLdapEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpPolicyLevel.setDescription("Cisco Firepower aaa:LdapEp:policyLevel managed object property")
_CfprApAaaLdapEpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaLdapEpPolicyOwner_Object = MibTableColumn
cfprApAaaLdapEpPolicyOwner = _CfprApAaaLdapEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 21),
    _CfprApAaaLdapEpPolicyOwner_Type()
)
cfprApAaaLdapEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpPolicyOwner.setDescription("Cisco Firepower aaa:LdapEp:policyOwner managed object property")
_CfprApAaaLdapEpRetries_Type = Gauge32
_CfprApAaaLdapEpRetries_Object = MibTableColumn
cfprApAaaLdapEpRetries = _CfprApAaaLdapEpRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 22),
    _CfprApAaaLdapEpRetries_Type()
)
cfprApAaaLdapEpRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpRetries.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpRetries.setDescription("Cisco Firepower aaa:LdapEp:retries managed object property")
_CfprApAaaLdapEpTimeout_Type = Gauge32
_CfprApAaaLdapEpTimeout_Object = MibTableColumn
cfprApAaaLdapEpTimeout = _CfprApAaaLdapEpTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 16, 1, 23),
    _CfprApAaaLdapEpTimeout_Type()
)
cfprApAaaLdapEpTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpTimeout.setDescription("Cisco Firepower aaa:LdapEp:timeout managed object property")
_CfprApAaaLdapEpFsmTable_Object = MibTable
cfprApAaaLdapEpFsmTable = _CfprApAaaLdapEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17)
)
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmTable.setDescription("Cisco Firepower aaa:LdapEpFsm managed object table")
_CfprApAaaLdapEpFsmEntry_Object = MibTableRow
cfprApAaaLdapEpFsmEntry = _CfprApAaaLdapEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1)
)
cfprApAaaLdapEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLdapEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmEntry.setDescription("Entry for the cfprApAaaLdapEpFsmTable table.")
_CfprApAaaLdapEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLdapEpFsmInstanceId_Object = MibTableColumn
cfprApAaaLdapEpFsmInstanceId = _CfprApAaaLdapEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 1),
    _CfprApAaaLdapEpFsmInstanceId_Type()
)
cfprApAaaLdapEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLdapEpFsmDn_Type = CfprApManagedObjectDn
_CfprApAaaLdapEpFsmDn_Object = MibTableColumn
cfprApAaaLdapEpFsmDn = _CfprApAaaLdapEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 2),
    _CfprApAaaLdapEpFsmDn_Type()
)
cfprApAaaLdapEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmDn.setDescription("Cisco Firepower aaa:LdapEpFsm:dn managed object property")
_CfprApAaaLdapEpFsmRn_Type = SnmpAdminString
_CfprApAaaLdapEpFsmRn_Object = MibTableColumn
cfprApAaaLdapEpFsmRn = _CfprApAaaLdapEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 3),
    _CfprApAaaLdapEpFsmRn_Type()
)
cfprApAaaLdapEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRn.setDescription("Cisco Firepower aaa:LdapEpFsm:rn managed object property")
_CfprApAaaLdapEpFsmCompletionTime_Type = DateAndTime
_CfprApAaaLdapEpFsmCompletionTime_Object = MibTableColumn
cfprApAaaLdapEpFsmCompletionTime = _CfprApAaaLdapEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 4),
    _CfprApAaaLdapEpFsmCompletionTime_Type()
)
cfprApAaaLdapEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmCompletionTime.setDescription("Cisco Firepower aaa:LdapEpFsm:completionTime managed object property")
_CfprApAaaLdapEpFsmCurrentFsm_Type = CfprApAaaLdapEpFsmCurrentFsm
_CfprApAaaLdapEpFsmCurrentFsm_Object = MibTableColumn
cfprApAaaLdapEpFsmCurrentFsm = _CfprApAaaLdapEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 5),
    _CfprApAaaLdapEpFsmCurrentFsm_Type()
)
cfprApAaaLdapEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmCurrentFsm.setDescription("Cisco Firepower aaa:LdapEpFsm:currentFsm managed object property")
_CfprApAaaLdapEpFsmDescrData_Type = SnmpAdminString
_CfprApAaaLdapEpFsmDescrData_Object = MibTableColumn
cfprApAaaLdapEpFsmDescrData = _CfprApAaaLdapEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 6),
    _CfprApAaaLdapEpFsmDescrData_Type()
)
cfprApAaaLdapEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmDescrData.setDescription("Cisco Firepower aaa:LdapEpFsm:descr managed object property")
_CfprApAaaLdapEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaLdapEpFsmFsmStatus_Object = MibTableColumn
cfprApAaaLdapEpFsmFsmStatus = _CfprApAaaLdapEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 7),
    _CfprApAaaLdapEpFsmFsmStatus_Type()
)
cfprApAaaLdapEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmFsmStatus.setDescription("Cisco Firepower aaa:LdapEpFsm:fsmStatus managed object property")
_CfprApAaaLdapEpFsmProgress_Type = Gauge32
_CfprApAaaLdapEpFsmProgress_Object = MibTableColumn
cfprApAaaLdapEpFsmProgress = _CfprApAaaLdapEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 8),
    _CfprApAaaLdapEpFsmProgress_Type()
)
cfprApAaaLdapEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmProgress.setDescription("Cisco Firepower aaa:LdapEpFsm:progress managed object property")
_CfprApAaaLdapEpFsmRmtErrCode_Type = Gauge32
_CfprApAaaLdapEpFsmRmtErrCode_Object = MibTableColumn
cfprApAaaLdapEpFsmRmtErrCode = _CfprApAaaLdapEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 9),
    _CfprApAaaLdapEpFsmRmtErrCode_Type()
)
cfprApAaaLdapEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtErrCode.setDescription("Cisco Firepower aaa:LdapEpFsm:rmtErrCode managed object property")
_CfprApAaaLdapEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApAaaLdapEpFsmRmtErrDescr_Object = MibTableColumn
cfprApAaaLdapEpFsmRmtErrDescr = _CfprApAaaLdapEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 10),
    _CfprApAaaLdapEpFsmRmtErrDescr_Type()
)
cfprApAaaLdapEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtErrDescr.setDescription("Cisco Firepower aaa:LdapEpFsm:rmtErrDescr managed object property")
_CfprApAaaLdapEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaLdapEpFsmRmtRslt_Object = MibTableColumn
cfprApAaaLdapEpFsmRmtRslt = _CfprApAaaLdapEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 17, 1, 11),
    _CfprApAaaLdapEpFsmRmtRslt_Type()
)
cfprApAaaLdapEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmRmtRslt.setDescription("Cisco Firepower aaa:LdapEpFsm:rmtRslt managed object property")
_CfprApAaaLdapEpFsmStageTable_Object = MibTable
cfprApAaaLdapEpFsmStageTable = _CfprApAaaLdapEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18)
)
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageTable.setDescription("Cisco Firepower aaa:LdapEpFsmStage managed object table")
_CfprApAaaLdapEpFsmStageEntry_Object = MibTableRow
cfprApAaaLdapEpFsmStageEntry = _CfprApAaaLdapEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1)
)
cfprApAaaLdapEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLdapEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageEntry.setDescription("Entry for the cfprApAaaLdapEpFsmStageTable table.")
_CfprApAaaLdapEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLdapEpFsmStageInstanceId_Object = MibTableColumn
cfprApAaaLdapEpFsmStageInstanceId = _CfprApAaaLdapEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 1),
    _CfprApAaaLdapEpFsmStageInstanceId_Type()
)
cfprApAaaLdapEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLdapEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApAaaLdapEpFsmStageDn_Object = MibTableColumn
cfprApAaaLdapEpFsmStageDn = _CfprApAaaLdapEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 2),
    _CfprApAaaLdapEpFsmStageDn_Type()
)
cfprApAaaLdapEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageDn.setDescription("Cisco Firepower aaa:LdapEpFsmStage:dn managed object property")
_CfprApAaaLdapEpFsmStageRn_Type = SnmpAdminString
_CfprApAaaLdapEpFsmStageRn_Object = MibTableColumn
cfprApAaaLdapEpFsmStageRn = _CfprApAaaLdapEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 3),
    _CfprApAaaLdapEpFsmStageRn_Type()
)
cfprApAaaLdapEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageRn.setDescription("Cisco Firepower aaa:LdapEpFsmStage:rn managed object property")
_CfprApAaaLdapEpFsmStageDescrData_Type = SnmpAdminString
_CfprApAaaLdapEpFsmStageDescrData_Object = MibTableColumn
cfprApAaaLdapEpFsmStageDescrData = _CfprApAaaLdapEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 4),
    _CfprApAaaLdapEpFsmStageDescrData_Type()
)
cfprApAaaLdapEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageDescrData.setDescription("Cisco Firepower aaa:LdapEpFsmStage:descr managed object property")
_CfprApAaaLdapEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApAaaLdapEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApAaaLdapEpFsmStageLastUpdateTime = _CfprApAaaLdapEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 5),
    _CfprApAaaLdapEpFsmStageLastUpdateTime_Type()
)
cfprApAaaLdapEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageLastUpdateTime.setDescription("Cisco Firepower aaa:LdapEpFsmStage:lastUpdateTime managed object property")
_CfprApAaaLdapEpFsmStageName_Type = CfprApAaaLdapEpFsmStageName
_CfprApAaaLdapEpFsmStageName_Object = MibTableColumn
cfprApAaaLdapEpFsmStageName = _CfprApAaaLdapEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 6),
    _CfprApAaaLdapEpFsmStageName_Type()
)
cfprApAaaLdapEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageName.setDescription("Cisco Firepower aaa:LdapEpFsmStage:name managed object property")
_CfprApAaaLdapEpFsmStageOrder_Type = Gauge32
_CfprApAaaLdapEpFsmStageOrder_Object = MibTableColumn
cfprApAaaLdapEpFsmStageOrder = _CfprApAaaLdapEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 7),
    _CfprApAaaLdapEpFsmStageOrder_Type()
)
cfprApAaaLdapEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageOrder.setDescription("Cisco Firepower aaa:LdapEpFsmStage:order managed object property")
_CfprApAaaLdapEpFsmStageRetry_Type = Gauge32
_CfprApAaaLdapEpFsmStageRetry_Object = MibTableColumn
cfprApAaaLdapEpFsmStageRetry = _CfprApAaaLdapEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 8),
    _CfprApAaaLdapEpFsmStageRetry_Type()
)
cfprApAaaLdapEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageRetry.setDescription("Cisco Firepower aaa:LdapEpFsmStage:retry managed object property")
_CfprApAaaLdapEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaLdapEpFsmStageStageStatus_Object = MibTableColumn
cfprApAaaLdapEpFsmStageStageStatus = _CfprApAaaLdapEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 18, 1, 9),
    _CfprApAaaLdapEpFsmStageStageStatus_Type()
)
cfprApAaaLdapEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapEpFsmStageStageStatus.setDescription("Cisco Firepower aaa:LdapEpFsmStage:stageStatus managed object property")
_CfprApAaaLdapGroupTable_Object = MibTable
cfprApAaaLdapGroupTable = _CfprApAaaLdapGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 19)
)
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupTable.setDescription("Cisco Firepower aaa:LdapGroup managed object table")
_CfprApAaaLdapGroupEntry_Object = MibTableRow
cfprApAaaLdapGroupEntry = _CfprApAaaLdapGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 19, 1)
)
cfprApAaaLdapGroupEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLdapGroupInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupEntry.setDescription("Entry for the cfprApAaaLdapGroupTable table.")
_CfprApAaaLdapGroupInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLdapGroupInstanceId_Object = MibTableColumn
cfprApAaaLdapGroupInstanceId = _CfprApAaaLdapGroupInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 19, 1, 1),
    _CfprApAaaLdapGroupInstanceId_Type()
)
cfprApAaaLdapGroupInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLdapGroupDn_Type = CfprApManagedObjectDn
_CfprApAaaLdapGroupDn_Object = MibTableColumn
cfprApAaaLdapGroupDn = _CfprApAaaLdapGroupDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 19, 1, 2),
    _CfprApAaaLdapGroupDn_Type()
)
cfprApAaaLdapGroupDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupDn.setDescription("Cisco Firepower aaa:LdapGroup:dn managed object property")
_CfprApAaaLdapGroupRn_Type = SnmpAdminString
_CfprApAaaLdapGroupRn_Object = MibTableColumn
cfprApAaaLdapGroupRn = _CfprApAaaLdapGroupRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 19, 1, 3),
    _CfprApAaaLdapGroupRn_Type()
)
cfprApAaaLdapGroupRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRn.setDescription("Cisco Firepower aaa:LdapGroup:rn managed object property")
_CfprApAaaLdapGroupDescr_Type = SnmpAdminString
_CfprApAaaLdapGroupDescr_Object = MibTableColumn
cfprApAaaLdapGroupDescr = _CfprApAaaLdapGroupDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 19, 1, 4),
    _CfprApAaaLdapGroupDescr_Type()
)
cfprApAaaLdapGroupDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupDescr.setDescription("Cisco Firepower aaa:LdapGroup:descr managed object property")
_CfprApAaaLdapGroupName_Type = SnmpAdminString
_CfprApAaaLdapGroupName_Object = MibTableColumn
cfprApAaaLdapGroupName = _CfprApAaaLdapGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 19, 1, 5),
    _CfprApAaaLdapGroupName_Type()
)
cfprApAaaLdapGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupName.setDescription("Cisco Firepower aaa:LdapGroup:name managed object property")
_CfprApAaaLdapGroupRuleTable_Object = MibTable
cfprApAaaLdapGroupRuleTable = _CfprApAaaLdapGroupRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20)
)
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleTable.setDescription("Cisco Firepower aaa:LdapGroupRule managed object table")
_CfprApAaaLdapGroupRuleEntry_Object = MibTableRow
cfprApAaaLdapGroupRuleEntry = _CfprApAaaLdapGroupRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1)
)
cfprApAaaLdapGroupRuleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLdapGroupRuleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleEntry.setDescription("Entry for the cfprApAaaLdapGroupRuleTable table.")
_CfprApAaaLdapGroupRuleInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLdapGroupRuleInstanceId_Object = MibTableColumn
cfprApAaaLdapGroupRuleInstanceId = _CfprApAaaLdapGroupRuleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 1),
    _CfprApAaaLdapGroupRuleInstanceId_Type()
)
cfprApAaaLdapGroupRuleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLdapGroupRuleDn_Type = CfprApManagedObjectDn
_CfprApAaaLdapGroupRuleDn_Object = MibTableColumn
cfprApAaaLdapGroupRuleDn = _CfprApAaaLdapGroupRuleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 2),
    _CfprApAaaLdapGroupRuleDn_Type()
)
cfprApAaaLdapGroupRuleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleDn.setDescription("Cisco Firepower aaa:LdapGroupRule:dn managed object property")
_CfprApAaaLdapGroupRuleRn_Type = SnmpAdminString
_CfprApAaaLdapGroupRuleRn_Object = MibTableColumn
cfprApAaaLdapGroupRuleRn = _CfprApAaaLdapGroupRuleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 3),
    _CfprApAaaLdapGroupRuleRn_Type()
)
cfprApAaaLdapGroupRuleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleRn.setDescription("Cisco Firepower aaa:LdapGroupRule:rn managed object property")
_CfprApAaaLdapGroupRuleAuthorization_Type = CfprApAaaLdapGroupRuleAuthorization
_CfprApAaaLdapGroupRuleAuthorization_Object = MibTableColumn
cfprApAaaLdapGroupRuleAuthorization = _CfprApAaaLdapGroupRuleAuthorization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 4),
    _CfprApAaaLdapGroupRuleAuthorization_Type()
)
cfprApAaaLdapGroupRuleAuthorization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleAuthorization.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleAuthorization.setDescription("Cisco Firepower aaa:LdapGroupRule:authorization managed object property")
_CfprApAaaLdapGroupRuleDescr_Type = SnmpAdminString
_CfprApAaaLdapGroupRuleDescr_Object = MibTableColumn
cfprApAaaLdapGroupRuleDescr = _CfprApAaaLdapGroupRuleDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 5),
    _CfprApAaaLdapGroupRuleDescr_Type()
)
cfprApAaaLdapGroupRuleDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleDescr.setDescription("Cisco Firepower aaa:LdapGroupRule:descr managed object property")
_CfprApAaaLdapGroupRuleName_Type = SnmpAdminString
_CfprApAaaLdapGroupRuleName_Object = MibTableColumn
cfprApAaaLdapGroupRuleName = _CfprApAaaLdapGroupRuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 6),
    _CfprApAaaLdapGroupRuleName_Type()
)
cfprApAaaLdapGroupRuleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleName.setDescription("Cisco Firepower aaa:LdapGroupRule:name managed object property")
_CfprApAaaLdapGroupRuleTargetAttr_Type = SnmpAdminString
_CfprApAaaLdapGroupRuleTargetAttr_Object = MibTableColumn
cfprApAaaLdapGroupRuleTargetAttr = _CfprApAaaLdapGroupRuleTargetAttr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 7),
    _CfprApAaaLdapGroupRuleTargetAttr_Type()
)
cfprApAaaLdapGroupRuleTargetAttr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleTargetAttr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleTargetAttr.setDescription("Cisco Firepower aaa:LdapGroupRule:targetAttr managed object property")
_CfprApAaaLdapGroupRuleTraversal_Type = CfprApAaaLdapGroupRuleTraversal
_CfprApAaaLdapGroupRuleTraversal_Object = MibTableColumn
cfprApAaaLdapGroupRuleTraversal = _CfprApAaaLdapGroupRuleTraversal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 8),
    _CfprApAaaLdapGroupRuleTraversal_Type()
)
cfprApAaaLdapGroupRuleTraversal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleTraversal.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleTraversal.setDescription("Cisco Firepower aaa:LdapGroupRule:traversal managed object property")
_CfprApAaaLdapGroupRuleUsePrimaryGroup_Type = TruthValue
_CfprApAaaLdapGroupRuleUsePrimaryGroup_Object = MibTableColumn
cfprApAaaLdapGroupRuleUsePrimaryGroup = _CfprApAaaLdapGroupRuleUsePrimaryGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 20, 1, 9),
    _CfprApAaaLdapGroupRuleUsePrimaryGroup_Type()
)
cfprApAaaLdapGroupRuleUsePrimaryGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleUsePrimaryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapGroupRuleUsePrimaryGroup.setDescription("Cisco Firepower aaa:LdapGroupRule:usePrimaryGroup managed object property")
_CfprApAaaLdapProviderTable_Object = MibTable
cfprApAaaLdapProviderTable = _CfprApAaaLdapProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21)
)
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderTable.setDescription("Cisco Firepower aaa:LdapProvider managed object table")
_CfprApAaaLdapProviderEntry_Object = MibTableRow
cfprApAaaLdapProviderEntry = _CfprApAaaLdapProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1)
)
cfprApAaaLdapProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLdapProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderEntry.setDescription("Entry for the cfprApAaaLdapProviderTable table.")
_CfprApAaaLdapProviderInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLdapProviderInstanceId_Object = MibTableColumn
cfprApAaaLdapProviderInstanceId = _CfprApAaaLdapProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 1),
    _CfprApAaaLdapProviderInstanceId_Type()
)
cfprApAaaLdapProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLdapProviderDn_Type = CfprApManagedObjectDn
_CfprApAaaLdapProviderDn_Object = MibTableColumn
cfprApAaaLdapProviderDn = _CfprApAaaLdapProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 2),
    _CfprApAaaLdapProviderDn_Type()
)
cfprApAaaLdapProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderDn.setDescription("Cisco Firepower aaa:LdapProvider:dn managed object property")
_CfprApAaaLdapProviderRn_Type = SnmpAdminString
_CfprApAaaLdapProviderRn_Object = MibTableColumn
cfprApAaaLdapProviderRn = _CfprApAaaLdapProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 3),
    _CfprApAaaLdapProviderRn_Type()
)
cfprApAaaLdapProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderRn.setDescription("Cisco Firepower aaa:LdapProvider:rn managed object property")
_CfprApAaaLdapProviderAttribute_Type = SnmpAdminString
_CfprApAaaLdapProviderAttribute_Object = MibTableColumn
cfprApAaaLdapProviderAttribute = _CfprApAaaLdapProviderAttribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 4),
    _CfprApAaaLdapProviderAttribute_Type()
)
cfprApAaaLdapProviderAttribute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderAttribute.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderAttribute.setDescription("Cisco Firepower aaa:LdapProvider:attribute managed object property")
_CfprApAaaLdapProviderBasedn_Type = SnmpAdminString
_CfprApAaaLdapProviderBasedn_Object = MibTableColumn
cfprApAaaLdapProviderBasedn = _CfprApAaaLdapProviderBasedn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 5),
    _CfprApAaaLdapProviderBasedn_Type()
)
cfprApAaaLdapProviderBasedn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderBasedn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderBasedn.setDescription("Cisco Firepower aaa:LdapProvider:basedn managed object property")
_CfprApAaaLdapProviderDescr_Type = SnmpAdminString
_CfprApAaaLdapProviderDescr_Object = MibTableColumn
cfprApAaaLdapProviderDescr = _CfprApAaaLdapProviderDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 6),
    _CfprApAaaLdapProviderDescr_Type()
)
cfprApAaaLdapProviderDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderDescr.setDescription("Cisco Firepower aaa:LdapProvider:descr managed object property")
_CfprApAaaLdapProviderEnableSSL_Type = TruthValue
_CfprApAaaLdapProviderEnableSSL_Object = MibTableColumn
cfprApAaaLdapProviderEnableSSL = _CfprApAaaLdapProviderEnableSSL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 7),
    _CfprApAaaLdapProviderEnableSSL_Type()
)
cfprApAaaLdapProviderEnableSSL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderEnableSSL.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderEnableSSL.setDescription("Cisco Firepower aaa:LdapProvider:enableSSL managed object property")
_CfprApAaaLdapProviderEncKey_Type = SnmpAdminString
_CfprApAaaLdapProviderEncKey_Object = MibTableColumn
cfprApAaaLdapProviderEncKey = _CfprApAaaLdapProviderEncKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 8),
    _CfprApAaaLdapProviderEncKey_Type()
)
cfprApAaaLdapProviderEncKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderEncKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderEncKey.setDescription("Cisco Firepower aaa:LdapProvider:encKey managed object property")
_CfprApAaaLdapProviderFilter_Type = SnmpAdminString
_CfprApAaaLdapProviderFilter_Object = MibTableColumn
cfprApAaaLdapProviderFilter = _CfprApAaaLdapProviderFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 9),
    _CfprApAaaLdapProviderFilter_Type()
)
cfprApAaaLdapProviderFilter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderFilter.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderFilter.setDescription("Cisco Firepower aaa:LdapProvider:filter managed object property")
_CfprApAaaLdapProviderKey_Type = SnmpAdminString
_CfprApAaaLdapProviderKey_Object = MibTableColumn
cfprApAaaLdapProviderKey = _CfprApAaaLdapProviderKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 10),
    _CfprApAaaLdapProviderKey_Type()
)
cfprApAaaLdapProviderKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderKey.setDescription("Cisco Firepower aaa:LdapProvider:key managed object property")
_CfprApAaaLdapProviderKeySet_Type = TruthValue
_CfprApAaaLdapProviderKeySet_Object = MibTableColumn
cfprApAaaLdapProviderKeySet = _CfprApAaaLdapProviderKeySet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 11),
    _CfprApAaaLdapProviderKeySet_Type()
)
cfprApAaaLdapProviderKeySet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderKeySet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderKeySet.setDescription("Cisco Firepower aaa:LdapProvider:keySet managed object property")
_CfprApAaaLdapProviderName_Type = SnmpAdminString
_CfprApAaaLdapProviderName_Object = MibTableColumn
cfprApAaaLdapProviderName = _CfprApAaaLdapProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 12),
    _CfprApAaaLdapProviderName_Type()
)
cfprApAaaLdapProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderName.setDescription("Cisco Firepower aaa:LdapProvider:name managed object property")
_CfprApAaaLdapProviderOrder_Type = Gauge32
_CfprApAaaLdapProviderOrder_Object = MibTableColumn
cfprApAaaLdapProviderOrder = _CfprApAaaLdapProviderOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 13),
    _CfprApAaaLdapProviderOrder_Type()
)
cfprApAaaLdapProviderOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderOrder.setDescription("Cisco Firepower aaa:LdapProvider:order managed object property")
_CfprApAaaLdapProviderPort_Type = Gauge32
_CfprApAaaLdapProviderPort_Object = MibTableColumn
cfprApAaaLdapProviderPort = _CfprApAaaLdapProviderPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 14),
    _CfprApAaaLdapProviderPort_Type()
)
cfprApAaaLdapProviderPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderPort.setDescription("Cisco Firepower aaa:LdapProvider:port managed object property")
_CfprApAaaLdapProviderRetries_Type = Gauge32
_CfprApAaaLdapProviderRetries_Object = MibTableColumn
cfprApAaaLdapProviderRetries = _CfprApAaaLdapProviderRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 15),
    _CfprApAaaLdapProviderRetries_Type()
)
cfprApAaaLdapProviderRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderRetries.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderRetries.setDescription("Cisco Firepower aaa:LdapProvider:retries managed object property")
_CfprApAaaLdapProviderRootdn_Type = SnmpAdminString
_CfprApAaaLdapProviderRootdn_Object = MibTableColumn
cfprApAaaLdapProviderRootdn = _CfprApAaaLdapProviderRootdn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 16),
    _CfprApAaaLdapProviderRootdn_Type()
)
cfprApAaaLdapProviderRootdn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderRootdn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderRootdn.setDescription("Cisco Firepower aaa:LdapProvider:rootdn managed object property")
_CfprApAaaLdapProviderTimeout_Type = Gauge32
_CfprApAaaLdapProviderTimeout_Object = MibTableColumn
cfprApAaaLdapProviderTimeout = _CfprApAaaLdapProviderTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 17),
    _CfprApAaaLdapProviderTimeout_Type()
)
cfprApAaaLdapProviderTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderTimeout.setDescription("Cisco Firepower aaa:LdapProvider:timeout managed object property")
_CfprApAaaLdapProviderVendor_Type = CfprApAaaLdapVendor
_CfprApAaaLdapProviderVendor_Object = MibTableColumn
cfprApAaaLdapProviderVendor = _CfprApAaaLdapProviderVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 21, 1, 18),
    _CfprApAaaLdapProviderVendor_Type()
)
cfprApAaaLdapProviderVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLdapProviderVendor.setDescription("Cisco Firepower aaa:LdapProvider:vendor managed object property")
_CfprApAaaLocaleTable_Object = MibTable
cfprApAaaLocaleTable = _CfprApAaaLocaleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22)
)
if mibBuilder.loadTexts:
    cfprApAaaLocaleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleTable.setDescription("Cisco Firepower aaa:Locale managed object table")
_CfprApAaaLocaleEntry_Object = MibTableRow
cfprApAaaLocaleEntry = _CfprApAaaLocaleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1)
)
cfprApAaaLocaleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLocaleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLocaleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleEntry.setDescription("Entry for the cfprApAaaLocaleTable table.")
_CfprApAaaLocaleInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLocaleInstanceId_Object = MibTableColumn
cfprApAaaLocaleInstanceId = _CfprApAaaLocaleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 1),
    _CfprApAaaLocaleInstanceId_Type()
)
cfprApAaaLocaleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLocaleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLocaleDn_Type = CfprApManagedObjectDn
_CfprApAaaLocaleDn_Object = MibTableColumn
cfprApAaaLocaleDn = _CfprApAaaLocaleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 2),
    _CfprApAaaLocaleDn_Type()
)
cfprApAaaLocaleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocaleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleDn.setDescription("Cisco Firepower aaa:Locale:dn managed object property")
_CfprApAaaLocaleRn_Type = SnmpAdminString
_CfprApAaaLocaleRn_Object = MibTableColumn
cfprApAaaLocaleRn = _CfprApAaaLocaleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 3),
    _CfprApAaaLocaleRn_Type()
)
cfprApAaaLocaleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocaleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleRn.setDescription("Cisco Firepower aaa:Locale:rn managed object property")
_CfprApAaaLocaleConfigState_Type = CfprApAaaConfigState
_CfprApAaaLocaleConfigState_Object = MibTableColumn
cfprApAaaLocaleConfigState = _CfprApAaaLocaleConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 4),
    _CfprApAaaLocaleConfigState_Type()
)
cfprApAaaLocaleConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocaleConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleConfigState.setDescription("Cisco Firepower aaa:Locale:configState managed object property")
_CfprApAaaLocaleConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaLocaleConfigStatusMessage_Object = MibTableColumn
cfprApAaaLocaleConfigStatusMessage = _CfprApAaaLocaleConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 5),
    _CfprApAaaLocaleConfigStatusMessage_Type()
)
cfprApAaaLocaleConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocaleConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleConfigStatusMessage.setDescription("Cisco Firepower aaa:Locale:configStatusMessage managed object property")
_CfprApAaaLocaleDescr_Type = SnmpAdminString
_CfprApAaaLocaleDescr_Object = MibTableColumn
cfprApAaaLocaleDescr = _CfprApAaaLocaleDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 6),
    _CfprApAaaLocaleDescr_Type()
)
cfprApAaaLocaleDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocaleDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleDescr.setDescription("Cisco Firepower aaa:Locale:descr managed object property")
_CfprApAaaLocaleIntId_Type = SnmpAdminString
_CfprApAaaLocaleIntId_Object = MibTableColumn
cfprApAaaLocaleIntId = _CfprApAaaLocaleIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 7),
    _CfprApAaaLocaleIntId_Type()
)
cfprApAaaLocaleIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocaleIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleIntId.setDescription("Cisco Firepower aaa:Locale:intId managed object property")
_CfprApAaaLocaleName_Type = SnmpAdminString
_CfprApAaaLocaleName_Object = MibTableColumn
cfprApAaaLocaleName = _CfprApAaaLocaleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 8),
    _CfprApAaaLocaleName_Type()
)
cfprApAaaLocaleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocaleName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocaleName.setDescription("Cisco Firepower aaa:Locale:name managed object property")
_CfprApAaaLocalePolicyLevel_Type = Gauge32
_CfprApAaaLocalePolicyLevel_Object = MibTableColumn
cfprApAaaLocalePolicyLevel = _CfprApAaaLocalePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 9),
    _CfprApAaaLocalePolicyLevel_Type()
)
cfprApAaaLocalePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocalePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocalePolicyLevel.setDescription("Cisco Firepower aaa:Locale:policyLevel managed object property")
_CfprApAaaLocalePolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaLocalePolicyOwner_Object = MibTableColumn
cfprApAaaLocalePolicyOwner = _CfprApAaaLocalePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 22, 1, 10),
    _CfprApAaaLocalePolicyOwner_Type()
)
cfprApAaaLocalePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLocalePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLocalePolicyOwner.setDescription("Cisco Firepower aaa:Locale:policyOwner managed object property")
_CfprApAaaLogTable_Object = MibTable
cfprApAaaLogTable = _CfprApAaaLogTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23)
)
if mibBuilder.loadTexts:
    cfprApAaaLogTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogTable.setDescription("Cisco Firepower aaa:Log managed object table")
_CfprApAaaLogEntry_Object = MibTableRow
cfprApAaaLogEntry = _CfprApAaaLogEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23, 1)
)
cfprApAaaLogEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaLogInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogEntry.setDescription("Entry for the cfprApAaaLogTable table.")
_CfprApAaaLogInstanceId_Type = CfprApManagedObjectId
_CfprApAaaLogInstanceId_Object = MibTableColumn
cfprApAaaLogInstanceId = _CfprApAaaLogInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23, 1, 1),
    _CfprApAaaLogInstanceId_Type()
)
cfprApAaaLogInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaLogInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaLogDn_Type = CfprApManagedObjectDn
_CfprApAaaLogDn_Object = MibTableColumn
cfprApAaaLogDn = _CfprApAaaLogDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23, 1, 2),
    _CfprApAaaLogDn_Type()
)
cfprApAaaLogDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLogDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogDn.setDescription("Cisco Firepower aaa:Log:dn managed object property")
_CfprApAaaLogRn_Type = SnmpAdminString
_CfprApAaaLogRn_Object = MibTableColumn
cfprApAaaLogRn = _CfprApAaaLogRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23, 1, 3),
    _CfprApAaaLogRn_Type()
)
cfprApAaaLogRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLogRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogRn.setDescription("Cisco Firepower aaa:Log:rn managed object property")
_CfprApAaaLogMaxSize_Type = Gauge32
_CfprApAaaLogMaxSize_Object = MibTableColumn
cfprApAaaLogMaxSize = _CfprApAaaLogMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23, 1, 4),
    _CfprApAaaLogMaxSize_Type()
)
cfprApAaaLogMaxSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLogMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogMaxSize.setDescription("Cisco Firepower aaa:Log:maxSize managed object property")
_CfprApAaaLogPurgeWindow_Type = Gauge32
_CfprApAaaLogPurgeWindow_Object = MibTableColumn
cfprApAaaLogPurgeWindow = _CfprApAaaLogPurgeWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23, 1, 5),
    _CfprApAaaLogPurgeWindow_Type()
)
cfprApAaaLogPurgeWindow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLogPurgeWindow.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogPurgeWindow.setDescription("Cisco Firepower aaa:Log:purgeWindow managed object property")
_CfprApAaaLogSize_Type = Gauge32
_CfprApAaaLogSize_Object = MibTableColumn
cfprApAaaLogSize = _CfprApAaaLogSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 23, 1, 6),
    _CfprApAaaLogSize_Type()
)
cfprApAaaLogSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaLogSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaLogSize.setDescription("Cisco Firepower aaa:Log:size managed object property")
_CfprApAaaModLRTable_Object = MibTable
cfprApAaaModLRTable = _CfprApAaaModLRTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24)
)
if mibBuilder.loadTexts:
    cfprApAaaModLRTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRTable.setDescription("Cisco Firepower aaa:ModLR managed object table")
_CfprApAaaModLREntry_Object = MibTableRow
cfprApAaaModLREntry = _CfprApAaaModLREntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1)
)
cfprApAaaModLREntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaModLRInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaModLREntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLREntry.setDescription("Entry for the cfprApAaaModLRTable table.")
_CfprApAaaModLRInstanceId_Type = CfprApManagedObjectId
_CfprApAaaModLRInstanceId_Object = MibTableColumn
cfprApAaaModLRInstanceId = _CfprApAaaModLRInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 1),
    _CfprApAaaModLRInstanceId_Type()
)
cfprApAaaModLRInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaModLRInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaModLRDn_Type = CfprApManagedObjectDn
_CfprApAaaModLRDn_Object = MibTableColumn
cfprApAaaModLRDn = _CfprApAaaModLRDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 2),
    _CfprApAaaModLRDn_Type()
)
cfprApAaaModLRDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRDn.setDescription("Cisco Firepower aaa:ModLR:dn managed object property")
_CfprApAaaModLRRn_Type = SnmpAdminString
_CfprApAaaModLRRn_Object = MibTableColumn
cfprApAaaModLRRn = _CfprApAaaModLRRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 3),
    _CfprApAaaModLRRn_Type()
)
cfprApAaaModLRRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRRn.setDescription("Cisco Firepower aaa:ModLR:rn managed object property")
_CfprApAaaModLRAffected_Type = SnmpAdminString
_CfprApAaaModLRAffected_Object = MibTableColumn
cfprApAaaModLRAffected = _CfprApAaaModLRAffected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 4),
    _CfprApAaaModLRAffected_Type()
)
cfprApAaaModLRAffected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRAffected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRAffected.setDescription("Cisco Firepower aaa:ModLR:affected managed object property")
_CfprApAaaModLRCause_Type = CfprApConditionCause
_CfprApAaaModLRCause_Object = MibTableColumn
cfprApAaaModLRCause = _CfprApAaaModLRCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 5),
    _CfprApAaaModLRCause_Type()
)
cfprApAaaModLRCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRCause.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRCause.setDescription("Cisco Firepower aaa:ModLR:cause managed object property")
_CfprApAaaModLRChangeSet_Type = SnmpAdminString
_CfprApAaaModLRChangeSet_Object = MibTableColumn
cfprApAaaModLRChangeSet = _CfprApAaaModLRChangeSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 6),
    _CfprApAaaModLRChangeSet_Type()
)
cfprApAaaModLRChangeSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRChangeSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRChangeSet.setDescription("Cisco Firepower aaa:ModLR:changeSet managed object property")
_CfprApAaaModLRCode_Type = CfprApConditionCode
_CfprApAaaModLRCode_Object = MibTableColumn
cfprApAaaModLRCode = _CfprApAaaModLRCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 7),
    _CfprApAaaModLRCode_Type()
)
cfprApAaaModLRCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRCode.setDescription("Cisco Firepower aaa:ModLR:code managed object property")
_CfprApAaaModLRCreated_Type = DateAndTime
_CfprApAaaModLRCreated_Object = MibTableColumn
cfprApAaaModLRCreated = _CfprApAaaModLRCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 8),
    _CfprApAaaModLRCreated_Type()
)
cfprApAaaModLRCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRCreated.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRCreated.setDescription("Cisco Firepower aaa:ModLR:created managed object property")
_CfprApAaaModLRDescr_Type = SnmpAdminString
_CfprApAaaModLRDescr_Object = MibTableColumn
cfprApAaaModLRDescr = _CfprApAaaModLRDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 9),
    _CfprApAaaModLRDescr_Type()
)
cfprApAaaModLRDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRDescr.setDescription("Cisco Firepower aaa:ModLR:descr managed object property")
_CfprApAaaModLRId_Type = Gauge32
_CfprApAaaModLRId_Object = MibTableColumn
cfprApAaaModLRId = _CfprApAaaModLRId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 10),
    _CfprApAaaModLRId_Type()
)
cfprApAaaModLRId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRId.setDescription("Cisco Firepower aaa:ModLR:id managed object property")
_CfprApAaaModLRInd_Type = CfprApConditionActionIndicator
_CfprApAaaModLRInd_Object = MibTableColumn
cfprApAaaModLRInd = _CfprApAaaModLRInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 11),
    _CfprApAaaModLRInd_Type()
)
cfprApAaaModLRInd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRInd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRInd.setDescription("Cisco Firepower aaa:ModLR:ind managed object property")
_CfprApAaaModLRSessionId_Type = SnmpAdminString
_CfprApAaaModLRSessionId_Object = MibTableColumn
cfprApAaaModLRSessionId = _CfprApAaaModLRSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 12),
    _CfprApAaaModLRSessionId_Type()
)
cfprApAaaModLRSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRSessionId.setDescription("Cisco Firepower aaa:ModLR:sessionId managed object property")
_CfprApAaaModLRSeverity_Type = CfprApConditionSeverity
_CfprApAaaModLRSeverity_Object = MibTableColumn
cfprApAaaModLRSeverity = _CfprApAaaModLRSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 13),
    _CfprApAaaModLRSeverity_Type()
)
cfprApAaaModLRSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRSeverity.setDescription("Cisco Firepower aaa:ModLR:severity managed object property")
_CfprApAaaModLRTrig_Type = Gauge32
_CfprApAaaModLRTrig_Object = MibTableColumn
cfprApAaaModLRTrig = _CfprApAaaModLRTrig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 14),
    _CfprApAaaModLRTrig_Type()
)
cfprApAaaModLRTrig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRTrig.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRTrig.setDescription("Cisco Firepower aaa:ModLR:trig managed object property")
_CfprApAaaModLRTxId_Type = Unsigned64
_CfprApAaaModLRTxId_Object = MibTableColumn
cfprApAaaModLRTxId = _CfprApAaaModLRTxId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 15),
    _CfprApAaaModLRTxId_Type()
)
cfprApAaaModLRTxId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRTxId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRTxId.setDescription("Cisco Firepower aaa:ModLR:txId managed object property")
_CfprApAaaModLRUser_Type = SnmpAdminString
_CfprApAaaModLRUser_Object = MibTableColumn
cfprApAaaModLRUser = _CfprApAaaModLRUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 24, 1, 16),
    _CfprApAaaModLRUser_Type()
)
cfprApAaaModLRUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaModLRUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaModLRUser.setDescription("Cisco Firepower aaa:ModLR:user managed object property")
_CfprApAaaOrgTable_Object = MibTable
cfprApAaaOrgTable = _CfprApAaaOrgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25)
)
if mibBuilder.loadTexts:
    cfprApAaaOrgTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgTable.setDescription("Cisco Firepower aaa:Org managed object table")
_CfprApAaaOrgEntry_Object = MibTableRow
cfprApAaaOrgEntry = _CfprApAaaOrgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1)
)
cfprApAaaOrgEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaOrgInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaOrgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgEntry.setDescription("Entry for the cfprApAaaOrgTable table.")
_CfprApAaaOrgInstanceId_Type = CfprApManagedObjectId
_CfprApAaaOrgInstanceId_Object = MibTableColumn
cfprApAaaOrgInstanceId = _CfprApAaaOrgInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 1),
    _CfprApAaaOrgInstanceId_Type()
)
cfprApAaaOrgInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaOrgInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaOrgDn_Type = CfprApManagedObjectDn
_CfprApAaaOrgDn_Object = MibTableColumn
cfprApAaaOrgDn = _CfprApAaaOrgDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 2),
    _CfprApAaaOrgDn_Type()
)
cfprApAaaOrgDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaOrgDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgDn.setDescription("Cisco Firepower aaa:Org:dn managed object property")
_CfprApAaaOrgRn_Type = SnmpAdminString
_CfprApAaaOrgRn_Object = MibTableColumn
cfprApAaaOrgRn = _CfprApAaaOrgRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 3),
    _CfprApAaaOrgRn_Type()
)
cfprApAaaOrgRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaOrgRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgRn.setDescription("Cisco Firepower aaa:Org:rn managed object property")
_CfprApAaaOrgConfigState_Type = CfprApAaaConfigState
_CfprApAaaOrgConfigState_Object = MibTableColumn
cfprApAaaOrgConfigState = _CfprApAaaOrgConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 4),
    _CfprApAaaOrgConfigState_Type()
)
cfprApAaaOrgConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaOrgConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgConfigState.setDescription("Cisco Firepower aaa:Org:configState managed object property")
_CfprApAaaOrgConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaOrgConfigStatusMessage_Object = MibTableColumn
cfprApAaaOrgConfigStatusMessage = _CfprApAaaOrgConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 5),
    _CfprApAaaOrgConfigStatusMessage_Type()
)
cfprApAaaOrgConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaOrgConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgConfigStatusMessage.setDescription("Cisco Firepower aaa:Org:configStatusMessage managed object property")
_CfprApAaaOrgDescr_Type = SnmpAdminString
_CfprApAaaOrgDescr_Object = MibTableColumn
cfprApAaaOrgDescr = _CfprApAaaOrgDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 6),
    _CfprApAaaOrgDescr_Type()
)
cfprApAaaOrgDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaOrgDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgDescr.setDescription("Cisco Firepower aaa:Org:descr managed object property")
_CfprApAaaOrgName_Type = SnmpAdminString
_CfprApAaaOrgName_Object = MibTableColumn
cfprApAaaOrgName = _CfprApAaaOrgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 7),
    _CfprApAaaOrgName_Type()
)
cfprApAaaOrgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaOrgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgName.setDescription("Cisco Firepower aaa:Org:name managed object property")
_CfprApAaaOrgOrgDn_Type = SnmpAdminString
_CfprApAaaOrgOrgDn_Object = MibTableColumn
cfprApAaaOrgOrgDn = _CfprApAaaOrgOrgDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 25, 1, 8),
    _CfprApAaaOrgOrgDn_Type()
)
cfprApAaaOrgOrgDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaOrgOrgDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaOrgOrgDn.setDescription("Cisco Firepower aaa:Org:orgDn managed object property")
_CfprApAaaPreLoginBannerTable_Object = MibTable
cfprApAaaPreLoginBannerTable = _CfprApAaaPreLoginBannerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26)
)
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerTable.setDescription("Cisco Firepower aaa:PreLoginBanner managed object table")
_CfprApAaaPreLoginBannerEntry_Object = MibTableRow
cfprApAaaPreLoginBannerEntry = _CfprApAaaPreLoginBannerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1)
)
cfprApAaaPreLoginBannerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaPreLoginBannerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerEntry.setDescription("Entry for the cfprApAaaPreLoginBannerTable table.")
_CfprApAaaPreLoginBannerInstanceId_Type = CfprApManagedObjectId
_CfprApAaaPreLoginBannerInstanceId_Object = MibTableColumn
cfprApAaaPreLoginBannerInstanceId = _CfprApAaaPreLoginBannerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 1),
    _CfprApAaaPreLoginBannerInstanceId_Type()
)
cfprApAaaPreLoginBannerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaPreLoginBannerDn_Type = CfprApManagedObjectDn
_CfprApAaaPreLoginBannerDn_Object = MibTableColumn
cfprApAaaPreLoginBannerDn = _CfprApAaaPreLoginBannerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 2),
    _CfprApAaaPreLoginBannerDn_Type()
)
cfprApAaaPreLoginBannerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerDn.setDescription("Cisco Firepower aaa:PreLoginBanner:dn managed object property")
_CfprApAaaPreLoginBannerRn_Type = SnmpAdminString
_CfprApAaaPreLoginBannerRn_Object = MibTableColumn
cfprApAaaPreLoginBannerRn = _CfprApAaaPreLoginBannerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 3),
    _CfprApAaaPreLoginBannerRn_Type()
)
cfprApAaaPreLoginBannerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerRn.setDescription("Cisco Firepower aaa:PreLoginBanner:rn managed object property")
_CfprApAaaPreLoginBannerDescr_Type = SnmpAdminString
_CfprApAaaPreLoginBannerDescr_Object = MibTableColumn
cfprApAaaPreLoginBannerDescr = _CfprApAaaPreLoginBannerDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 4),
    _CfprApAaaPreLoginBannerDescr_Type()
)
cfprApAaaPreLoginBannerDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerDescr.setDescription("Cisco Firepower aaa:PreLoginBanner:descr managed object property")
_CfprApAaaPreLoginBannerIntId_Type = SnmpAdminString
_CfprApAaaPreLoginBannerIntId_Object = MibTableColumn
cfprApAaaPreLoginBannerIntId = _CfprApAaaPreLoginBannerIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 5),
    _CfprApAaaPreLoginBannerIntId_Type()
)
cfprApAaaPreLoginBannerIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerIntId.setDescription("Cisco Firepower aaa:PreLoginBanner:intId managed object property")
_CfprApAaaPreLoginBannerMessage_Type = SnmpAdminString
_CfprApAaaPreLoginBannerMessage_Object = MibTableColumn
cfprApAaaPreLoginBannerMessage = _CfprApAaaPreLoginBannerMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 6),
    _CfprApAaaPreLoginBannerMessage_Type()
)
cfprApAaaPreLoginBannerMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerMessage.setDescription("Cisco Firepower aaa:PreLoginBanner:message managed object property")
_CfprApAaaPreLoginBannerName_Type = SnmpAdminString
_CfprApAaaPreLoginBannerName_Object = MibTableColumn
cfprApAaaPreLoginBannerName = _CfprApAaaPreLoginBannerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 7),
    _CfprApAaaPreLoginBannerName_Type()
)
cfprApAaaPreLoginBannerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerName.setDescription("Cisco Firepower aaa:PreLoginBanner:name managed object property")
_CfprApAaaPreLoginBannerPolicyLevel_Type = Gauge32
_CfprApAaaPreLoginBannerPolicyLevel_Object = MibTableColumn
cfprApAaaPreLoginBannerPolicyLevel = _CfprApAaaPreLoginBannerPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 8),
    _CfprApAaaPreLoginBannerPolicyLevel_Type()
)
cfprApAaaPreLoginBannerPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerPolicyLevel.setDescription("Cisco Firepower aaa:PreLoginBanner:policyLevel managed object property")
_CfprApAaaPreLoginBannerPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaPreLoginBannerPolicyOwner_Object = MibTableColumn
cfprApAaaPreLoginBannerPolicyOwner = _CfprApAaaPreLoginBannerPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 26, 1, 9),
    _CfprApAaaPreLoginBannerPolicyOwner_Type()
)
cfprApAaaPreLoginBannerPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPreLoginBannerPolicyOwner.setDescription("Cisco Firepower aaa:PreLoginBanner:policyOwner managed object property")
_CfprApAaaProviderGroupTable_Object = MibTable
cfprApAaaProviderGroupTable = _CfprApAaaProviderGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27)
)
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupTable.setDescription("Cisco Firepower aaa:ProviderGroup managed object table")
_CfprApAaaProviderGroupEntry_Object = MibTableRow
cfprApAaaProviderGroupEntry = _CfprApAaaProviderGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1)
)
cfprApAaaProviderGroupEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaProviderGroupInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupEntry.setDescription("Entry for the cfprApAaaProviderGroupTable table.")
_CfprApAaaProviderGroupInstanceId_Type = CfprApManagedObjectId
_CfprApAaaProviderGroupInstanceId_Object = MibTableColumn
cfprApAaaProviderGroupInstanceId = _CfprApAaaProviderGroupInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1, 1),
    _CfprApAaaProviderGroupInstanceId_Type()
)
cfprApAaaProviderGroupInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaProviderGroupDn_Type = CfprApManagedObjectDn
_CfprApAaaProviderGroupDn_Object = MibTableColumn
cfprApAaaProviderGroupDn = _CfprApAaaProviderGroupDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1, 2),
    _CfprApAaaProviderGroupDn_Type()
)
cfprApAaaProviderGroupDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupDn.setDescription("Cisco Firepower aaa:ProviderGroup:dn managed object property")
_CfprApAaaProviderGroupRn_Type = SnmpAdminString
_CfprApAaaProviderGroupRn_Object = MibTableColumn
cfprApAaaProviderGroupRn = _CfprApAaaProviderGroupRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1, 3),
    _CfprApAaaProviderGroupRn_Type()
)
cfprApAaaProviderGroupRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupRn.setDescription("Cisco Firepower aaa:ProviderGroup:rn managed object property")
_CfprApAaaProviderGroupConfigState_Type = CfprApAaaConfigState
_CfprApAaaProviderGroupConfigState_Object = MibTableColumn
cfprApAaaProviderGroupConfigState = _CfprApAaaProviderGroupConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1, 4),
    _CfprApAaaProviderGroupConfigState_Type()
)
cfprApAaaProviderGroupConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupConfigState.setDescription("Cisco Firepower aaa:ProviderGroup:configState managed object property")
_CfprApAaaProviderGroupDescr_Type = SnmpAdminString
_CfprApAaaProviderGroupDescr_Object = MibTableColumn
cfprApAaaProviderGroupDescr = _CfprApAaaProviderGroupDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1, 5),
    _CfprApAaaProviderGroupDescr_Type()
)
cfprApAaaProviderGroupDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupDescr.setDescription("Cisco Firepower aaa:ProviderGroup:descr managed object property")
_CfprApAaaProviderGroupName_Type = SnmpAdminString
_CfprApAaaProviderGroupName_Object = MibTableColumn
cfprApAaaProviderGroupName = _CfprApAaaProviderGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1, 6),
    _CfprApAaaProviderGroupName_Type()
)
cfprApAaaProviderGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupName.setDescription("Cisco Firepower aaa:ProviderGroup:name managed object property")
_CfprApAaaProviderGroupSize_Type = Gauge32
_CfprApAaaProviderGroupSize_Object = MibTableColumn
cfprApAaaProviderGroupSize = _CfprApAaaProviderGroupSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 27, 1, 7),
    _CfprApAaaProviderGroupSize_Type()
)
cfprApAaaProviderGroupSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderGroupSize.setDescription("Cisco Firepower aaa:ProviderGroup:size managed object property")
_CfprApAaaProviderRefTable_Object = MibTable
cfprApAaaProviderRefTable = _CfprApAaaProviderRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28)
)
if mibBuilder.loadTexts:
    cfprApAaaProviderRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefTable.setDescription("Cisco Firepower aaa:ProviderRef managed object table")
_CfprApAaaProviderRefEntry_Object = MibTableRow
cfprApAaaProviderRefEntry = _CfprApAaaProviderRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28, 1)
)
cfprApAaaProviderRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaProviderRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaProviderRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefEntry.setDescription("Entry for the cfprApAaaProviderRefTable table.")
_CfprApAaaProviderRefInstanceId_Type = CfprApManagedObjectId
_CfprApAaaProviderRefInstanceId_Object = MibTableColumn
cfprApAaaProviderRefInstanceId = _CfprApAaaProviderRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28, 1, 1),
    _CfprApAaaProviderRefInstanceId_Type()
)
cfprApAaaProviderRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaProviderRefDn_Type = CfprApManagedObjectDn
_CfprApAaaProviderRefDn_Object = MibTableColumn
cfprApAaaProviderRefDn = _CfprApAaaProviderRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28, 1, 2),
    _CfprApAaaProviderRefDn_Type()
)
cfprApAaaProviderRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefDn.setDescription("Cisco Firepower aaa:ProviderRef:dn managed object property")
_CfprApAaaProviderRefRn_Type = SnmpAdminString
_CfprApAaaProviderRefRn_Object = MibTableColumn
cfprApAaaProviderRefRn = _CfprApAaaProviderRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28, 1, 3),
    _CfprApAaaProviderRefRn_Type()
)
cfprApAaaProviderRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefRn.setDescription("Cisco Firepower aaa:ProviderRef:rn managed object property")
_CfprApAaaProviderRefDescr_Type = SnmpAdminString
_CfprApAaaProviderRefDescr_Object = MibTableColumn
cfprApAaaProviderRefDescr = _CfprApAaaProviderRefDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28, 1, 4),
    _CfprApAaaProviderRefDescr_Type()
)
cfprApAaaProviderRefDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefDescr.setDescription("Cisco Firepower aaa:ProviderRef:descr managed object property")
_CfprApAaaProviderRefName_Type = SnmpAdminString
_CfprApAaaProviderRefName_Object = MibTableColumn
cfprApAaaProviderRefName = _CfprApAaaProviderRefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28, 1, 5),
    _CfprApAaaProviderRefName_Type()
)
cfprApAaaProviderRefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefName.setDescription("Cisco Firepower aaa:ProviderRef:name managed object property")
_CfprApAaaProviderRefOrder_Type = Gauge32
_CfprApAaaProviderRefOrder_Object = MibTableColumn
cfprApAaaProviderRefOrder = _CfprApAaaProviderRefOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 28, 1, 6),
    _CfprApAaaProviderRefOrder_Type()
)
cfprApAaaProviderRefOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaProviderRefOrder.setDescription("Cisco Firepower aaa:ProviderRef:order managed object property")
_CfprApAaaPwdProfileTable_Object = MibTable
cfprApAaaPwdProfileTable = _CfprApAaaPwdProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29)
)
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileTable.setDescription("Cisco Firepower aaa:PwdProfile managed object table")
_CfprApAaaPwdProfileEntry_Object = MibTableRow
cfprApAaaPwdProfileEntry = _CfprApAaaPwdProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1)
)
cfprApAaaPwdProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaPwdProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileEntry.setDescription("Entry for the cfprApAaaPwdProfileTable table.")
_CfprApAaaPwdProfileInstanceId_Type = CfprApManagedObjectId
_CfprApAaaPwdProfileInstanceId_Object = MibTableColumn
cfprApAaaPwdProfileInstanceId = _CfprApAaaPwdProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 1),
    _CfprApAaaPwdProfileInstanceId_Type()
)
cfprApAaaPwdProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaPwdProfileDn_Type = CfprApManagedObjectDn
_CfprApAaaPwdProfileDn_Object = MibTableColumn
cfprApAaaPwdProfileDn = _CfprApAaaPwdProfileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 2),
    _CfprApAaaPwdProfileDn_Type()
)
cfprApAaaPwdProfileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileDn.setDescription("Cisco Firepower aaa:PwdProfile:dn managed object property")
_CfprApAaaPwdProfileRn_Type = SnmpAdminString
_CfprApAaaPwdProfileRn_Object = MibTableColumn
cfprApAaaPwdProfileRn = _CfprApAaaPwdProfileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 3),
    _CfprApAaaPwdProfileRn_Type()
)
cfprApAaaPwdProfileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileRn.setDescription("Cisco Firepower aaa:PwdProfile:rn managed object property")
_CfprApAaaPwdProfileChangeCount_Type = Gauge32
_CfprApAaaPwdProfileChangeCount_Object = MibTableColumn
cfprApAaaPwdProfileChangeCount = _CfprApAaaPwdProfileChangeCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 4),
    _CfprApAaaPwdProfileChangeCount_Type()
)
cfprApAaaPwdProfileChangeCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileChangeCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileChangeCount.setDescription("Cisco Firepower aaa:PwdProfile:changeCount managed object property")
_CfprApAaaPwdProfileChangeDuringInterval_Type = CfprApAaaPwdPolicy
_CfprApAaaPwdProfileChangeDuringInterval_Object = MibTableColumn
cfprApAaaPwdProfileChangeDuringInterval = _CfprApAaaPwdProfileChangeDuringInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 5),
    _CfprApAaaPwdProfileChangeDuringInterval_Type()
)
cfprApAaaPwdProfileChangeDuringInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileChangeDuringInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileChangeDuringInterval.setDescription("Cisco Firepower aaa:PwdProfile:changeDuringInterval managed object property")
_CfprApAaaPwdProfileChangeInterval_Type = Gauge32
_CfprApAaaPwdProfileChangeInterval_Object = MibTableColumn
cfprApAaaPwdProfileChangeInterval = _CfprApAaaPwdProfileChangeInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 6),
    _CfprApAaaPwdProfileChangeInterval_Type()
)
cfprApAaaPwdProfileChangeInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileChangeInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileChangeInterval.setDescription("Cisco Firepower aaa:PwdProfile:changeInterval managed object property")
_CfprApAaaPwdProfileExpirationWarnTime_Type = Gauge32
_CfprApAaaPwdProfileExpirationWarnTime_Object = MibTableColumn
cfprApAaaPwdProfileExpirationWarnTime = _CfprApAaaPwdProfileExpirationWarnTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 8),
    _CfprApAaaPwdProfileExpirationWarnTime_Type()
)
cfprApAaaPwdProfileExpirationWarnTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileExpirationWarnTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileExpirationWarnTime.setDescription("Cisco Firepower aaa:PwdProfile:expirationWarnTime managed object property")
_CfprApAaaPwdProfileHistoryCount_Type = Gauge32
_CfprApAaaPwdProfileHistoryCount_Object = MibTableColumn
cfprApAaaPwdProfileHistoryCount = _CfprApAaaPwdProfileHistoryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 9),
    _CfprApAaaPwdProfileHistoryCount_Type()
)
cfprApAaaPwdProfileHistoryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileHistoryCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileHistoryCount.setDescription("Cisco Firepower aaa:PwdProfile:historyCount managed object property")
_CfprApAaaPwdProfileNoChangeInterval_Type = Gauge32
_CfprApAaaPwdProfileNoChangeInterval_Object = MibTableColumn
cfprApAaaPwdProfileNoChangeInterval = _CfprApAaaPwdProfileNoChangeInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 29, 1, 12),
    _CfprApAaaPwdProfileNoChangeInterval_Type()
)
cfprApAaaPwdProfileNoChangeInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileNoChangeInterval.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaPwdProfileNoChangeInterval.setDescription("Cisco Firepower aaa:PwdProfile:noChangeInterval managed object property")
_CfprApAaaRadiusEpTable_Object = MibTable
cfprApAaaRadiusEpTable = _CfprApAaaRadiusEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30)
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpTable.setDescription("Cisco Firepower aaa:RadiusEp managed object table")
_CfprApAaaRadiusEpEntry_Object = MibTableRow
cfprApAaaRadiusEpEntry = _CfprApAaaRadiusEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1)
)
cfprApAaaRadiusEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRadiusEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpEntry.setDescription("Entry for the cfprApAaaRadiusEpTable table.")
_CfprApAaaRadiusEpInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRadiusEpInstanceId_Object = MibTableColumn
cfprApAaaRadiusEpInstanceId = _CfprApAaaRadiusEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 1),
    _CfprApAaaRadiusEpInstanceId_Type()
)
cfprApAaaRadiusEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRadiusEpDn_Type = CfprApManagedObjectDn
_CfprApAaaRadiusEpDn_Object = MibTableColumn
cfprApAaaRadiusEpDn = _CfprApAaaRadiusEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 2),
    _CfprApAaaRadiusEpDn_Type()
)
cfprApAaaRadiusEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpDn.setDescription("Cisco Firepower aaa:RadiusEp:dn managed object property")
_CfprApAaaRadiusEpRn_Type = SnmpAdminString
_CfprApAaaRadiusEpRn_Object = MibTableColumn
cfprApAaaRadiusEpRn = _CfprApAaaRadiusEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 3),
    _CfprApAaaRadiusEpRn_Type()
)
cfprApAaaRadiusEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpRn.setDescription("Cisco Firepower aaa:RadiusEp:rn managed object property")
_CfprApAaaRadiusEpDescr_Type = SnmpAdminString
_CfprApAaaRadiusEpDescr_Object = MibTableColumn
cfprApAaaRadiusEpDescr = _CfprApAaaRadiusEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 4),
    _CfprApAaaRadiusEpDescr_Type()
)
cfprApAaaRadiusEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpDescr.setDescription("Cisco Firepower aaa:RadiusEp:descr managed object property")
_CfprApAaaRadiusEpFsmDescr_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmDescr_Object = MibTableColumn
cfprApAaaRadiusEpFsmDescr = _CfprApAaaRadiusEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 5),
    _CfprApAaaRadiusEpFsmDescr_Type()
)
cfprApAaaRadiusEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmDescr.setDescription("Cisco Firepower aaa:RadiusEp:fsmDescr managed object property")
_CfprApAaaRadiusEpFsmPrev_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmPrev_Object = MibTableColumn
cfprApAaaRadiusEpFsmPrev = _CfprApAaaRadiusEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 6),
    _CfprApAaaRadiusEpFsmPrev_Type()
)
cfprApAaaRadiusEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmPrev.setDescription("Cisco Firepower aaa:RadiusEp:fsmPrev managed object property")
_CfprApAaaRadiusEpFsmProgr_Type = Gauge32
_CfprApAaaRadiusEpFsmProgr_Object = MibTableColumn
cfprApAaaRadiusEpFsmProgr = _CfprApAaaRadiusEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 7),
    _CfprApAaaRadiusEpFsmProgr_Type()
)
cfprApAaaRadiusEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmProgr.setDescription("Cisco Firepower aaa:RadiusEp:fsmProgr managed object property")
_CfprApAaaRadiusEpFsmRmtInvErrCode_Type = Gauge32
_CfprApAaaRadiusEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApAaaRadiusEpFsmRmtInvErrCode = _CfprApAaaRadiusEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 8),
    _CfprApAaaRadiusEpFsmRmtInvErrCode_Type()
)
cfprApAaaRadiusEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtInvErrCode.setDescription("Cisco Firepower aaa:RadiusEp:fsmRmtInvErrCode managed object property")
_CfprApAaaRadiusEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApAaaRadiusEpFsmRmtInvErrDescr = _CfprApAaaRadiusEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 9),
    _CfprApAaaRadiusEpFsmRmtInvErrDescr_Type()
)
cfprApAaaRadiusEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtInvErrDescr.setDescription("Cisco Firepower aaa:RadiusEp:fsmRmtInvErrDescr managed object property")
_CfprApAaaRadiusEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaRadiusEpFsmRmtInvRslt_Object = MibTableColumn
cfprApAaaRadiusEpFsmRmtInvRslt = _CfprApAaaRadiusEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 10),
    _CfprApAaaRadiusEpFsmRmtInvRslt_Type()
)
cfprApAaaRadiusEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtInvRslt.setDescription("Cisco Firepower aaa:RadiusEp:fsmRmtInvRslt managed object property")
_CfprApAaaRadiusEpFsmStageDescr_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmStageDescr_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageDescr = _CfprApAaaRadiusEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 11),
    _CfprApAaaRadiusEpFsmStageDescr_Type()
)
cfprApAaaRadiusEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageDescr.setDescription("Cisco Firepower aaa:RadiusEp:fsmStageDescr managed object property")
_CfprApAaaRadiusEpFsmStamp_Type = DateAndTime
_CfprApAaaRadiusEpFsmStamp_Object = MibTableColumn
cfprApAaaRadiusEpFsmStamp = _CfprApAaaRadiusEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 12),
    _CfprApAaaRadiusEpFsmStamp_Type()
)
cfprApAaaRadiusEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStamp.setDescription("Cisco Firepower aaa:RadiusEp:fsmStamp managed object property")
_CfprApAaaRadiusEpFsmStatus_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmStatus_Object = MibTableColumn
cfprApAaaRadiusEpFsmStatus = _CfprApAaaRadiusEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 13),
    _CfprApAaaRadiusEpFsmStatus_Type()
)
cfprApAaaRadiusEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStatus.setDescription("Cisco Firepower aaa:RadiusEp:fsmStatus managed object property")
_CfprApAaaRadiusEpFsmTry_Type = Gauge32
_CfprApAaaRadiusEpFsmTry_Object = MibTableColumn
cfprApAaaRadiusEpFsmTry = _CfprApAaaRadiusEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 14),
    _CfprApAaaRadiusEpFsmTry_Type()
)
cfprApAaaRadiusEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmTry.setDescription("Cisco Firepower aaa:RadiusEp:fsmTry managed object property")
_CfprApAaaRadiusEpIntId_Type = SnmpAdminString
_CfprApAaaRadiusEpIntId_Object = MibTableColumn
cfprApAaaRadiusEpIntId = _CfprApAaaRadiusEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 15),
    _CfprApAaaRadiusEpIntId_Type()
)
cfprApAaaRadiusEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpIntId.setDescription("Cisco Firepower aaa:RadiusEp:intId managed object property")
_CfprApAaaRadiusEpName_Type = SnmpAdminString
_CfprApAaaRadiusEpName_Object = MibTableColumn
cfprApAaaRadiusEpName = _CfprApAaaRadiusEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 16),
    _CfprApAaaRadiusEpName_Type()
)
cfprApAaaRadiusEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpName.setDescription("Cisco Firepower aaa:RadiusEp:name managed object property")
_CfprApAaaRadiusEpPolicyLevel_Type = Gauge32
_CfprApAaaRadiusEpPolicyLevel_Object = MibTableColumn
cfprApAaaRadiusEpPolicyLevel = _CfprApAaaRadiusEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 17),
    _CfprApAaaRadiusEpPolicyLevel_Type()
)
cfprApAaaRadiusEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpPolicyLevel.setDescription("Cisco Firepower aaa:RadiusEp:policyLevel managed object property")
_CfprApAaaRadiusEpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaRadiusEpPolicyOwner_Object = MibTableColumn
cfprApAaaRadiusEpPolicyOwner = _CfprApAaaRadiusEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 18),
    _CfprApAaaRadiusEpPolicyOwner_Type()
)
cfprApAaaRadiusEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpPolicyOwner.setDescription("Cisco Firepower aaa:RadiusEp:policyOwner managed object property")
_CfprApAaaRadiusEpRetries_Type = Gauge32
_CfprApAaaRadiusEpRetries_Object = MibTableColumn
cfprApAaaRadiusEpRetries = _CfprApAaaRadiusEpRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 19),
    _CfprApAaaRadiusEpRetries_Type()
)
cfprApAaaRadiusEpRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpRetries.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpRetries.setDescription("Cisco Firepower aaa:RadiusEp:retries managed object property")
_CfprApAaaRadiusEpTimeout_Type = Gauge32
_CfprApAaaRadiusEpTimeout_Object = MibTableColumn
cfprApAaaRadiusEpTimeout = _CfprApAaaRadiusEpTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 30, 1, 20),
    _CfprApAaaRadiusEpTimeout_Type()
)
cfprApAaaRadiusEpTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpTimeout.setDescription("Cisco Firepower aaa:RadiusEp:timeout managed object property")
_CfprApAaaRadiusEpFsmTable_Object = MibTable
cfprApAaaRadiusEpFsmTable = _CfprApAaaRadiusEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31)
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmTable.setDescription("Cisco Firepower aaa:RadiusEpFsm managed object table")
_CfprApAaaRadiusEpFsmEntry_Object = MibTableRow
cfprApAaaRadiusEpFsmEntry = _CfprApAaaRadiusEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1)
)
cfprApAaaRadiusEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRadiusEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmEntry.setDescription("Entry for the cfprApAaaRadiusEpFsmTable table.")
_CfprApAaaRadiusEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRadiusEpFsmInstanceId_Object = MibTableColumn
cfprApAaaRadiusEpFsmInstanceId = _CfprApAaaRadiusEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 1),
    _CfprApAaaRadiusEpFsmInstanceId_Type()
)
cfprApAaaRadiusEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRadiusEpFsmDn_Type = CfprApManagedObjectDn
_CfprApAaaRadiusEpFsmDn_Object = MibTableColumn
cfprApAaaRadiusEpFsmDn = _CfprApAaaRadiusEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 2),
    _CfprApAaaRadiusEpFsmDn_Type()
)
cfprApAaaRadiusEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmDn.setDescription("Cisco Firepower aaa:RadiusEpFsm:dn managed object property")
_CfprApAaaRadiusEpFsmRn_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmRn_Object = MibTableColumn
cfprApAaaRadiusEpFsmRn = _CfprApAaaRadiusEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 3),
    _CfprApAaaRadiusEpFsmRn_Type()
)
cfprApAaaRadiusEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRn.setDescription("Cisco Firepower aaa:RadiusEpFsm:rn managed object property")
_CfprApAaaRadiusEpFsmCompletionTime_Type = DateAndTime
_CfprApAaaRadiusEpFsmCompletionTime_Object = MibTableColumn
cfprApAaaRadiusEpFsmCompletionTime = _CfprApAaaRadiusEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 4),
    _CfprApAaaRadiusEpFsmCompletionTime_Type()
)
cfprApAaaRadiusEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmCompletionTime.setDescription("Cisco Firepower aaa:RadiusEpFsm:completionTime managed object property")
_CfprApAaaRadiusEpFsmCurrentFsm_Type = CfprApAaaRadiusEpFsmCurrentFsm
_CfprApAaaRadiusEpFsmCurrentFsm_Object = MibTableColumn
cfprApAaaRadiusEpFsmCurrentFsm = _CfprApAaaRadiusEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 5),
    _CfprApAaaRadiusEpFsmCurrentFsm_Type()
)
cfprApAaaRadiusEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmCurrentFsm.setDescription("Cisco Firepower aaa:RadiusEpFsm:currentFsm managed object property")
_CfprApAaaRadiusEpFsmDescrData_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmDescrData_Object = MibTableColumn
cfprApAaaRadiusEpFsmDescrData = _CfprApAaaRadiusEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 6),
    _CfprApAaaRadiusEpFsmDescrData_Type()
)
cfprApAaaRadiusEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmDescrData.setDescription("Cisco Firepower aaa:RadiusEpFsm:descr managed object property")
_CfprApAaaRadiusEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaRadiusEpFsmFsmStatus_Object = MibTableColumn
cfprApAaaRadiusEpFsmFsmStatus = _CfprApAaaRadiusEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 7),
    _CfprApAaaRadiusEpFsmFsmStatus_Type()
)
cfprApAaaRadiusEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmFsmStatus.setDescription("Cisco Firepower aaa:RadiusEpFsm:fsmStatus managed object property")
_CfprApAaaRadiusEpFsmProgress_Type = Gauge32
_CfprApAaaRadiusEpFsmProgress_Object = MibTableColumn
cfprApAaaRadiusEpFsmProgress = _CfprApAaaRadiusEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 8),
    _CfprApAaaRadiusEpFsmProgress_Type()
)
cfprApAaaRadiusEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmProgress.setDescription("Cisco Firepower aaa:RadiusEpFsm:progress managed object property")
_CfprApAaaRadiusEpFsmRmtErrCode_Type = Gauge32
_CfprApAaaRadiusEpFsmRmtErrCode_Object = MibTableColumn
cfprApAaaRadiusEpFsmRmtErrCode = _CfprApAaaRadiusEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 9),
    _CfprApAaaRadiusEpFsmRmtErrCode_Type()
)
cfprApAaaRadiusEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtErrCode.setDescription("Cisco Firepower aaa:RadiusEpFsm:rmtErrCode managed object property")
_CfprApAaaRadiusEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmRmtErrDescr_Object = MibTableColumn
cfprApAaaRadiusEpFsmRmtErrDescr = _CfprApAaaRadiusEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 10),
    _CfprApAaaRadiusEpFsmRmtErrDescr_Type()
)
cfprApAaaRadiusEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtErrDescr.setDescription("Cisco Firepower aaa:RadiusEpFsm:rmtErrDescr managed object property")
_CfprApAaaRadiusEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaRadiusEpFsmRmtRslt_Object = MibTableColumn
cfprApAaaRadiusEpFsmRmtRslt = _CfprApAaaRadiusEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 31, 1, 11),
    _CfprApAaaRadiusEpFsmRmtRslt_Type()
)
cfprApAaaRadiusEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmRmtRslt.setDescription("Cisco Firepower aaa:RadiusEpFsm:rmtRslt managed object property")
_CfprApAaaRadiusEpFsmStageTable_Object = MibTable
cfprApAaaRadiusEpFsmStageTable = _CfprApAaaRadiusEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32)
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageTable.setDescription("Cisco Firepower aaa:RadiusEpFsmStage managed object table")
_CfprApAaaRadiusEpFsmStageEntry_Object = MibTableRow
cfprApAaaRadiusEpFsmStageEntry = _CfprApAaaRadiusEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1)
)
cfprApAaaRadiusEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRadiusEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageEntry.setDescription("Entry for the cfprApAaaRadiusEpFsmStageTable table.")
_CfprApAaaRadiusEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRadiusEpFsmStageInstanceId_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageInstanceId = _CfprApAaaRadiusEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 1),
    _CfprApAaaRadiusEpFsmStageInstanceId_Type()
)
cfprApAaaRadiusEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRadiusEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApAaaRadiusEpFsmStageDn_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageDn = _CfprApAaaRadiusEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 2),
    _CfprApAaaRadiusEpFsmStageDn_Type()
)
cfprApAaaRadiusEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageDn.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:dn managed object property")
_CfprApAaaRadiusEpFsmStageRn_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmStageRn_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageRn = _CfprApAaaRadiusEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 3),
    _CfprApAaaRadiusEpFsmStageRn_Type()
)
cfprApAaaRadiusEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageRn.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:rn managed object property")
_CfprApAaaRadiusEpFsmStageDescrData_Type = SnmpAdminString
_CfprApAaaRadiusEpFsmStageDescrData_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageDescrData = _CfprApAaaRadiusEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 4),
    _CfprApAaaRadiusEpFsmStageDescrData_Type()
)
cfprApAaaRadiusEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageDescrData.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:descr managed object property")
_CfprApAaaRadiusEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApAaaRadiusEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageLastUpdateTime = _CfprApAaaRadiusEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 5),
    _CfprApAaaRadiusEpFsmStageLastUpdateTime_Type()
)
cfprApAaaRadiusEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageLastUpdateTime.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:lastUpdateTime managed object property")
_CfprApAaaRadiusEpFsmStageName_Type = CfprApAaaRadiusEpFsmStageName
_CfprApAaaRadiusEpFsmStageName_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageName = _CfprApAaaRadiusEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 6),
    _CfprApAaaRadiusEpFsmStageName_Type()
)
cfprApAaaRadiusEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageName.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:name managed object property")
_CfprApAaaRadiusEpFsmStageOrder_Type = Gauge32
_CfprApAaaRadiusEpFsmStageOrder_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageOrder = _CfprApAaaRadiusEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 7),
    _CfprApAaaRadiusEpFsmStageOrder_Type()
)
cfprApAaaRadiusEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageOrder.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:order managed object property")
_CfprApAaaRadiusEpFsmStageRetry_Type = Gauge32
_CfprApAaaRadiusEpFsmStageRetry_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageRetry = _CfprApAaaRadiusEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 8),
    _CfprApAaaRadiusEpFsmStageRetry_Type()
)
cfprApAaaRadiusEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageRetry.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:retry managed object property")
_CfprApAaaRadiusEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaRadiusEpFsmStageStageStatus_Object = MibTableColumn
cfprApAaaRadiusEpFsmStageStageStatus = _CfprApAaaRadiusEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 32, 1, 9),
    _CfprApAaaRadiusEpFsmStageStageStatus_Type()
)
cfprApAaaRadiusEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusEpFsmStageStageStatus.setDescription("Cisco Firepower aaa:RadiusEpFsmStage:stageStatus managed object property")
_CfprApAaaRadiusProviderTable_Object = MibTable
cfprApAaaRadiusProviderTable = _CfprApAaaRadiusProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33)
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderTable.setDescription("Cisco Firepower aaa:RadiusProvider managed object table")
_CfprApAaaRadiusProviderEntry_Object = MibTableRow
cfprApAaaRadiusProviderEntry = _CfprApAaaRadiusProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1)
)
cfprApAaaRadiusProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRadiusProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderEntry.setDescription("Entry for the cfprApAaaRadiusProviderTable table.")
_CfprApAaaRadiusProviderInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRadiusProviderInstanceId_Object = MibTableColumn
cfprApAaaRadiusProviderInstanceId = _CfprApAaaRadiusProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 1),
    _CfprApAaaRadiusProviderInstanceId_Type()
)
cfprApAaaRadiusProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRadiusProviderDn_Type = CfprApManagedObjectDn
_CfprApAaaRadiusProviderDn_Object = MibTableColumn
cfprApAaaRadiusProviderDn = _CfprApAaaRadiusProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 2),
    _CfprApAaaRadiusProviderDn_Type()
)
cfprApAaaRadiusProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderDn.setDescription("Cisco Firepower aaa:RadiusProvider:dn managed object property")
_CfprApAaaRadiusProviderRn_Type = SnmpAdminString
_CfprApAaaRadiusProviderRn_Object = MibTableColumn
cfprApAaaRadiusProviderRn = _CfprApAaaRadiusProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 3),
    _CfprApAaaRadiusProviderRn_Type()
)
cfprApAaaRadiusProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderRn.setDescription("Cisco Firepower aaa:RadiusProvider:rn managed object property")
_CfprApAaaRadiusProviderAuthPort_Type = Gauge32
_CfprApAaaRadiusProviderAuthPort_Object = MibTableColumn
cfprApAaaRadiusProviderAuthPort = _CfprApAaaRadiusProviderAuthPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 4),
    _CfprApAaaRadiusProviderAuthPort_Type()
)
cfprApAaaRadiusProviderAuthPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderAuthPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderAuthPort.setDescription("Cisco Firepower aaa:RadiusProvider:authPort managed object property")
_CfprApAaaRadiusProviderDescr_Type = SnmpAdminString
_CfprApAaaRadiusProviderDescr_Object = MibTableColumn
cfprApAaaRadiusProviderDescr = _CfprApAaaRadiusProviderDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 5),
    _CfprApAaaRadiusProviderDescr_Type()
)
cfprApAaaRadiusProviderDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderDescr.setDescription("Cisco Firepower aaa:RadiusProvider:descr managed object property")
_CfprApAaaRadiusProviderEncKey_Type = SnmpAdminString
_CfprApAaaRadiusProviderEncKey_Object = MibTableColumn
cfprApAaaRadiusProviderEncKey = _CfprApAaaRadiusProviderEncKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 6),
    _CfprApAaaRadiusProviderEncKey_Type()
)
cfprApAaaRadiusProviderEncKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderEncKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderEncKey.setDescription("Cisco Firepower aaa:RadiusProvider:encKey managed object property")
_CfprApAaaRadiusProviderKey_Type = SnmpAdminString
_CfprApAaaRadiusProviderKey_Object = MibTableColumn
cfprApAaaRadiusProviderKey = _CfprApAaaRadiusProviderKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 7),
    _CfprApAaaRadiusProviderKey_Type()
)
cfprApAaaRadiusProviderKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderKey.setDescription("Cisco Firepower aaa:RadiusProvider:key managed object property")
_CfprApAaaRadiusProviderKeySet_Type = TruthValue
_CfprApAaaRadiusProviderKeySet_Object = MibTableColumn
cfprApAaaRadiusProviderKeySet = _CfprApAaaRadiusProviderKeySet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 8),
    _CfprApAaaRadiusProviderKeySet_Type()
)
cfprApAaaRadiusProviderKeySet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderKeySet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderKeySet.setDescription("Cisco Firepower aaa:RadiusProvider:keySet managed object property")
_CfprApAaaRadiusProviderName_Type = SnmpAdminString
_CfprApAaaRadiusProviderName_Object = MibTableColumn
cfprApAaaRadiusProviderName = _CfprApAaaRadiusProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 9),
    _CfprApAaaRadiusProviderName_Type()
)
cfprApAaaRadiusProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderName.setDescription("Cisco Firepower aaa:RadiusProvider:name managed object property")
_CfprApAaaRadiusProviderOrder_Type = Gauge32
_CfprApAaaRadiusProviderOrder_Object = MibTableColumn
cfprApAaaRadiusProviderOrder = _CfprApAaaRadiusProviderOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 10),
    _CfprApAaaRadiusProviderOrder_Type()
)
cfprApAaaRadiusProviderOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderOrder.setDescription("Cisco Firepower aaa:RadiusProvider:order managed object property")
_CfprApAaaRadiusProviderRetries_Type = Gauge32
_CfprApAaaRadiusProviderRetries_Object = MibTableColumn
cfprApAaaRadiusProviderRetries = _CfprApAaaRadiusProviderRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 11),
    _CfprApAaaRadiusProviderRetries_Type()
)
cfprApAaaRadiusProviderRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderRetries.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderRetries.setDescription("Cisco Firepower aaa:RadiusProvider:retries managed object property")
_CfprApAaaRadiusProviderService_Type = CfprApAaaRadiusService
_CfprApAaaRadiusProviderService_Object = MibTableColumn
cfprApAaaRadiusProviderService = _CfprApAaaRadiusProviderService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 12),
    _CfprApAaaRadiusProviderService_Type()
)
cfprApAaaRadiusProviderService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderService.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderService.setDescription("Cisco Firepower aaa:RadiusProvider:service managed object property")
_CfprApAaaRadiusProviderTimeout_Type = Gauge32
_CfprApAaaRadiusProviderTimeout_Object = MibTableColumn
cfprApAaaRadiusProviderTimeout = _CfprApAaaRadiusProviderTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 33, 1, 13),
    _CfprApAaaRadiusProviderTimeout_Type()
)
cfprApAaaRadiusProviderTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRadiusProviderTimeout.setDescription("Cisco Firepower aaa:RadiusProvider:timeout managed object property")
_CfprApAaaRealmFsmTable_Object = MibTable
cfprApAaaRealmFsmTable = _CfprApAaaRealmFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34)
)
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTable.setDescription("Cisco Firepower aaa:RealmFsm managed object table")
_CfprApAaaRealmFsmEntry_Object = MibTableRow
cfprApAaaRealmFsmEntry = _CfprApAaaRealmFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1)
)
cfprApAaaRealmFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRealmFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmEntry.setDescription("Entry for the cfprApAaaRealmFsmTable table.")
_CfprApAaaRealmFsmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRealmFsmInstanceId_Object = MibTableColumn
cfprApAaaRealmFsmInstanceId = _CfprApAaaRealmFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 1),
    _CfprApAaaRealmFsmInstanceId_Type()
)
cfprApAaaRealmFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRealmFsmDn_Type = CfprApManagedObjectDn
_CfprApAaaRealmFsmDn_Object = MibTableColumn
cfprApAaaRealmFsmDn = _CfprApAaaRealmFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 2),
    _CfprApAaaRealmFsmDn_Type()
)
cfprApAaaRealmFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmDn.setDescription("Cisco Firepower aaa:RealmFsm:dn managed object property")
_CfprApAaaRealmFsmRn_Type = SnmpAdminString
_CfprApAaaRealmFsmRn_Object = MibTableColumn
cfprApAaaRealmFsmRn = _CfprApAaaRealmFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 3),
    _CfprApAaaRealmFsmRn_Type()
)
cfprApAaaRealmFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRn.setDescription("Cisco Firepower aaa:RealmFsm:rn managed object property")
_CfprApAaaRealmFsmCompletionTime_Type = DateAndTime
_CfprApAaaRealmFsmCompletionTime_Object = MibTableColumn
cfprApAaaRealmFsmCompletionTime = _CfprApAaaRealmFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 4),
    _CfprApAaaRealmFsmCompletionTime_Type()
)
cfprApAaaRealmFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmCompletionTime.setDescription("Cisco Firepower aaa:RealmFsm:completionTime managed object property")
_CfprApAaaRealmFsmCurrentFsm_Type = CfprApAaaRealmFsmCurrentFsm
_CfprApAaaRealmFsmCurrentFsm_Object = MibTableColumn
cfprApAaaRealmFsmCurrentFsm = _CfprApAaaRealmFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 5),
    _CfprApAaaRealmFsmCurrentFsm_Type()
)
cfprApAaaRealmFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmCurrentFsm.setDescription("Cisco Firepower aaa:RealmFsm:currentFsm managed object property")
_CfprApAaaRealmFsmDescr_Type = SnmpAdminString
_CfprApAaaRealmFsmDescr_Object = MibTableColumn
cfprApAaaRealmFsmDescr = _CfprApAaaRealmFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 6),
    _CfprApAaaRealmFsmDescr_Type()
)
cfprApAaaRealmFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmDescr.setDescription("Cisco Firepower aaa:RealmFsm:descr managed object property")
_CfprApAaaRealmFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaRealmFsmFsmStatus_Object = MibTableColumn
cfprApAaaRealmFsmFsmStatus = _CfprApAaaRealmFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 7),
    _CfprApAaaRealmFsmFsmStatus_Type()
)
cfprApAaaRealmFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmFsmStatus.setDescription("Cisco Firepower aaa:RealmFsm:fsmStatus managed object property")
_CfprApAaaRealmFsmProgress_Type = Gauge32
_CfprApAaaRealmFsmProgress_Object = MibTableColumn
cfprApAaaRealmFsmProgress = _CfprApAaaRealmFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 8),
    _CfprApAaaRealmFsmProgress_Type()
)
cfprApAaaRealmFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmProgress.setDescription("Cisco Firepower aaa:RealmFsm:progress managed object property")
_CfprApAaaRealmFsmRmtErrCode_Type = Gauge32
_CfprApAaaRealmFsmRmtErrCode_Object = MibTableColumn
cfprApAaaRealmFsmRmtErrCode = _CfprApAaaRealmFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 9),
    _CfprApAaaRealmFsmRmtErrCode_Type()
)
cfprApAaaRealmFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRmtErrCode.setDescription("Cisco Firepower aaa:RealmFsm:rmtErrCode managed object property")
_CfprApAaaRealmFsmRmtErrDescr_Type = SnmpAdminString
_CfprApAaaRealmFsmRmtErrDescr_Object = MibTableColumn
cfprApAaaRealmFsmRmtErrDescr = _CfprApAaaRealmFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 10),
    _CfprApAaaRealmFsmRmtErrDescr_Type()
)
cfprApAaaRealmFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRmtErrDescr.setDescription("Cisco Firepower aaa:RealmFsm:rmtErrDescr managed object property")
_CfprApAaaRealmFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaRealmFsmRmtRslt_Object = MibTableColumn
cfprApAaaRealmFsmRmtRslt = _CfprApAaaRealmFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 34, 1, 11),
    _CfprApAaaRealmFsmRmtRslt_Type()
)
cfprApAaaRealmFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmRmtRslt.setDescription("Cisco Firepower aaa:RealmFsm:rmtRslt managed object property")
_CfprApAaaRealmFsmStageTable_Object = MibTable
cfprApAaaRealmFsmStageTable = _CfprApAaaRealmFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35)
)
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageTable.setDescription("Cisco Firepower aaa:RealmFsmStage managed object table")
_CfprApAaaRealmFsmStageEntry_Object = MibTableRow
cfprApAaaRealmFsmStageEntry = _CfprApAaaRealmFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1)
)
cfprApAaaRealmFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRealmFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageEntry.setDescription("Entry for the cfprApAaaRealmFsmStageTable table.")
_CfprApAaaRealmFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRealmFsmStageInstanceId_Object = MibTableColumn
cfprApAaaRealmFsmStageInstanceId = _CfprApAaaRealmFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 1),
    _CfprApAaaRealmFsmStageInstanceId_Type()
)
cfprApAaaRealmFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRealmFsmStageDn_Type = CfprApManagedObjectDn
_CfprApAaaRealmFsmStageDn_Object = MibTableColumn
cfprApAaaRealmFsmStageDn = _CfprApAaaRealmFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 2),
    _CfprApAaaRealmFsmStageDn_Type()
)
cfprApAaaRealmFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageDn.setDescription("Cisco Firepower aaa:RealmFsmStage:dn managed object property")
_CfprApAaaRealmFsmStageRn_Type = SnmpAdminString
_CfprApAaaRealmFsmStageRn_Object = MibTableColumn
cfprApAaaRealmFsmStageRn = _CfprApAaaRealmFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 3),
    _CfprApAaaRealmFsmStageRn_Type()
)
cfprApAaaRealmFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageRn.setDescription("Cisco Firepower aaa:RealmFsmStage:rn managed object property")
_CfprApAaaRealmFsmStageDescr_Type = SnmpAdminString
_CfprApAaaRealmFsmStageDescr_Object = MibTableColumn
cfprApAaaRealmFsmStageDescr = _CfprApAaaRealmFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 4),
    _CfprApAaaRealmFsmStageDescr_Type()
)
cfprApAaaRealmFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageDescr.setDescription("Cisco Firepower aaa:RealmFsmStage:descr managed object property")
_CfprApAaaRealmFsmStageLastUpdateTime_Type = DateAndTime
_CfprApAaaRealmFsmStageLastUpdateTime_Object = MibTableColumn
cfprApAaaRealmFsmStageLastUpdateTime = _CfprApAaaRealmFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 5),
    _CfprApAaaRealmFsmStageLastUpdateTime_Type()
)
cfprApAaaRealmFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageLastUpdateTime.setDescription("Cisco Firepower aaa:RealmFsmStage:lastUpdateTime managed object property")
_CfprApAaaRealmFsmStageName_Type = CfprApAaaRealmFsmStageName
_CfprApAaaRealmFsmStageName_Object = MibTableColumn
cfprApAaaRealmFsmStageName = _CfprApAaaRealmFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 6),
    _CfprApAaaRealmFsmStageName_Type()
)
cfprApAaaRealmFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageName.setDescription("Cisco Firepower aaa:RealmFsmStage:name managed object property")
_CfprApAaaRealmFsmStageOrder_Type = Gauge32
_CfprApAaaRealmFsmStageOrder_Object = MibTableColumn
cfprApAaaRealmFsmStageOrder = _CfprApAaaRealmFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 7),
    _CfprApAaaRealmFsmStageOrder_Type()
)
cfprApAaaRealmFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageOrder.setDescription("Cisco Firepower aaa:RealmFsmStage:order managed object property")
_CfprApAaaRealmFsmStageRetry_Type = Gauge32
_CfprApAaaRealmFsmStageRetry_Object = MibTableColumn
cfprApAaaRealmFsmStageRetry = _CfprApAaaRealmFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 8),
    _CfprApAaaRealmFsmStageRetry_Type()
)
cfprApAaaRealmFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageRetry.setDescription("Cisco Firepower aaa:RealmFsmStage:retry managed object property")
_CfprApAaaRealmFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaRealmFsmStageStageStatus_Object = MibTableColumn
cfprApAaaRealmFsmStageStageStatus = _CfprApAaaRealmFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 35, 1, 9),
    _CfprApAaaRealmFsmStageStageStatus_Type()
)
cfprApAaaRealmFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmStageStageStatus.setDescription("Cisco Firepower aaa:RealmFsmStage:stageStatus managed object property")
_CfprApAaaRealmFsmTaskTable_Object = MibTable
cfprApAaaRealmFsmTaskTable = _CfprApAaaRealmFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36)
)
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskTable.setDescription("Cisco Firepower aaa:RealmFsmTask managed object table")
_CfprApAaaRealmFsmTaskEntry_Object = MibTableRow
cfprApAaaRealmFsmTaskEntry = _CfprApAaaRealmFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1)
)
cfprApAaaRealmFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRealmFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskEntry.setDescription("Entry for the cfprApAaaRealmFsmTaskTable table.")
_CfprApAaaRealmFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRealmFsmTaskInstanceId_Object = MibTableColumn
cfprApAaaRealmFsmTaskInstanceId = _CfprApAaaRealmFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1, 1),
    _CfprApAaaRealmFsmTaskInstanceId_Type()
)
cfprApAaaRealmFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRealmFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApAaaRealmFsmTaskDn_Object = MibTableColumn
cfprApAaaRealmFsmTaskDn = _CfprApAaaRealmFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1, 2),
    _CfprApAaaRealmFsmTaskDn_Type()
)
cfprApAaaRealmFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskDn.setDescription("Cisco Firepower aaa:RealmFsmTask:dn managed object property")
_CfprApAaaRealmFsmTaskRn_Type = SnmpAdminString
_CfprApAaaRealmFsmTaskRn_Object = MibTableColumn
cfprApAaaRealmFsmTaskRn = _CfprApAaaRealmFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1, 3),
    _CfprApAaaRealmFsmTaskRn_Type()
)
cfprApAaaRealmFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskRn.setDescription("Cisco Firepower aaa:RealmFsmTask:rn managed object property")
_CfprApAaaRealmFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApAaaRealmFsmTaskCompletion_Object = MibTableColumn
cfprApAaaRealmFsmTaskCompletion = _CfprApAaaRealmFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1, 4),
    _CfprApAaaRealmFsmTaskCompletion_Type()
)
cfprApAaaRealmFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskCompletion.setDescription("Cisco Firepower aaa:RealmFsmTask:completion managed object property")
_CfprApAaaRealmFsmTaskFlags_Type = CfprApFsmFlags
_CfprApAaaRealmFsmTaskFlags_Object = MibTableColumn
cfprApAaaRealmFsmTaskFlags = _CfprApAaaRealmFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1, 5),
    _CfprApAaaRealmFsmTaskFlags_Type()
)
cfprApAaaRealmFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskFlags.setDescription("Cisco Firepower aaa:RealmFsmTask:flags managed object property")
_CfprApAaaRealmFsmTaskItem_Type = CfprApAaaRealmFsmTaskItem
_CfprApAaaRealmFsmTaskItem_Object = MibTableColumn
cfprApAaaRealmFsmTaskItem = _CfprApAaaRealmFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1, 6),
    _CfprApAaaRealmFsmTaskItem_Type()
)
cfprApAaaRealmFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskItem.setDescription("Cisco Firepower aaa:RealmFsmTask:item managed object property")
_CfprApAaaRealmFsmTaskSeqId_Type = Gauge32
_CfprApAaaRealmFsmTaskSeqId_Object = MibTableColumn
cfprApAaaRealmFsmTaskSeqId = _CfprApAaaRealmFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 36, 1, 7),
    _CfprApAaaRealmFsmTaskSeqId_Type()
)
cfprApAaaRealmFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRealmFsmTaskSeqId.setDescription("Cisco Firepower aaa:RealmFsmTask:seqId managed object property")
_CfprApAaaRemoteUserTable_Object = MibTable
cfprApAaaRemoteUserTable = _CfprApAaaRemoteUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37)
)
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserTable.setDescription("Cisco Firepower aaa:RemoteUser managed object table")
_CfprApAaaRemoteUserEntry_Object = MibTableRow
cfprApAaaRemoteUserEntry = _CfprApAaaRemoteUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1)
)
cfprApAaaRemoteUserEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRemoteUserInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserEntry.setDescription("Entry for the cfprApAaaRemoteUserTable table.")
_CfprApAaaRemoteUserInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRemoteUserInstanceId_Object = MibTableColumn
cfprApAaaRemoteUserInstanceId = _CfprApAaaRemoteUserInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 1),
    _CfprApAaaRemoteUserInstanceId_Type()
)
cfprApAaaRemoteUserInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRemoteUserDn_Type = CfprApManagedObjectDn
_CfprApAaaRemoteUserDn_Object = MibTableColumn
cfprApAaaRemoteUserDn = _CfprApAaaRemoteUserDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 2),
    _CfprApAaaRemoteUserDn_Type()
)
cfprApAaaRemoteUserDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserDn.setDescription("Cisco Firepower aaa:RemoteUser:dn managed object property")
_CfprApAaaRemoteUserRn_Type = SnmpAdminString
_CfprApAaaRemoteUserRn_Object = MibTableColumn
cfprApAaaRemoteUserRn = _CfprApAaaRemoteUserRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 3),
    _CfprApAaaRemoteUserRn_Type()
)
cfprApAaaRemoteUserRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserRn.setDescription("Cisco Firepower aaa:RemoteUser:rn managed object property")
_CfprApAaaRemoteUserConfigState_Type = CfprApAaaConfigState
_CfprApAaaRemoteUserConfigState_Object = MibTableColumn
cfprApAaaRemoteUserConfigState = _CfprApAaaRemoteUserConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 4),
    _CfprApAaaRemoteUserConfigState_Type()
)
cfprApAaaRemoteUserConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserConfigState.setDescription("Cisco Firepower aaa:RemoteUser:configState managed object property")
_CfprApAaaRemoteUserConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaRemoteUserConfigStatusMessage_Object = MibTableColumn
cfprApAaaRemoteUserConfigStatusMessage = _CfprApAaaRemoteUserConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 5),
    _CfprApAaaRemoteUserConfigStatusMessage_Type()
)
cfprApAaaRemoteUserConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserConfigStatusMessage.setDescription("Cisco Firepower aaa:RemoteUser:configStatusMessage managed object property")
_CfprApAaaRemoteUserDescr_Type = SnmpAdminString
_CfprApAaaRemoteUserDescr_Object = MibTableColumn
cfprApAaaRemoteUserDescr = _CfprApAaaRemoteUserDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 6),
    _CfprApAaaRemoteUserDescr_Type()
)
cfprApAaaRemoteUserDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserDescr.setDescription("Cisco Firepower aaa:RemoteUser:descr managed object property")
_CfprApAaaRemoteUserName_Type = SnmpAdminString
_CfprApAaaRemoteUserName_Object = MibTableColumn
cfprApAaaRemoteUserName = _CfprApAaaRemoteUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 7),
    _CfprApAaaRemoteUserName_Type()
)
cfprApAaaRemoteUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserName.setDescription("Cisco Firepower aaa:RemoteUser:name managed object property")
_CfprApAaaRemoteUserPwd_Type = SnmpAdminString
_CfprApAaaRemoteUserPwd_Object = MibTableColumn
cfprApAaaRemoteUserPwd = _CfprApAaaRemoteUserPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 8),
    _CfprApAaaRemoteUserPwd_Type()
)
cfprApAaaRemoteUserPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserPwd.setDescription("Cisco Firepower aaa:RemoteUser:pwd managed object property")
_CfprApAaaRemoteUserPwdSet_Type = TruthValue
_CfprApAaaRemoteUserPwdSet_Object = MibTableColumn
cfprApAaaRemoteUserPwdSet = _CfprApAaaRemoteUserPwdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 37, 1, 9),
    _CfprApAaaRemoteUserPwdSet_Type()
)
cfprApAaaRemoteUserPwdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserPwdSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRemoteUserPwdSet.setDescription("Cisco Firepower aaa:RemoteUser:pwdSet managed object property")
_CfprApAaaRoleTable_Object = MibTable
cfprApAaaRoleTable = _CfprApAaaRoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38)
)
if mibBuilder.loadTexts:
    cfprApAaaRoleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleTable.setDescription("Cisco Firepower aaa:Role managed object table")
_CfprApAaaRoleEntry_Object = MibTableRow
cfprApAaaRoleEntry = _CfprApAaaRoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1)
)
cfprApAaaRoleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaRoleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaRoleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleEntry.setDescription("Entry for the cfprApAaaRoleTable table.")
_CfprApAaaRoleInstanceId_Type = CfprApManagedObjectId
_CfprApAaaRoleInstanceId_Object = MibTableColumn
cfprApAaaRoleInstanceId = _CfprApAaaRoleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 1),
    _CfprApAaaRoleInstanceId_Type()
)
cfprApAaaRoleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaRoleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaRoleDn_Type = CfprApManagedObjectDn
_CfprApAaaRoleDn_Object = MibTableColumn
cfprApAaaRoleDn = _CfprApAaaRoleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 2),
    _CfprApAaaRoleDn_Type()
)
cfprApAaaRoleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRoleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleDn.setDescription("Cisco Firepower aaa:Role:dn managed object property")
_CfprApAaaRoleRn_Type = SnmpAdminString
_CfprApAaaRoleRn_Object = MibTableColumn
cfprApAaaRoleRn = _CfprApAaaRoleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 3),
    _CfprApAaaRoleRn_Type()
)
cfprApAaaRoleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRoleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleRn.setDescription("Cisco Firepower aaa:Role:rn managed object property")
_CfprApAaaRoleConfigState_Type = CfprApAaaConfigState
_CfprApAaaRoleConfigState_Object = MibTableColumn
cfprApAaaRoleConfigState = _CfprApAaaRoleConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 4),
    _CfprApAaaRoleConfigState_Type()
)
cfprApAaaRoleConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRoleConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleConfigState.setDescription("Cisco Firepower aaa:Role:configState managed object property")
_CfprApAaaRoleConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaRoleConfigStatusMessage_Object = MibTableColumn
cfprApAaaRoleConfigStatusMessage = _CfprApAaaRoleConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 5),
    _CfprApAaaRoleConfigStatusMessage_Type()
)
cfprApAaaRoleConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRoleConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleConfigStatusMessage.setDescription("Cisco Firepower aaa:Role:configStatusMessage managed object property")
_CfprApAaaRoleDescr_Type = SnmpAdminString
_CfprApAaaRoleDescr_Object = MibTableColumn
cfprApAaaRoleDescr = _CfprApAaaRoleDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 6),
    _CfprApAaaRoleDescr_Type()
)
cfprApAaaRoleDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRoleDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleDescr.setDescription("Cisco Firepower aaa:Role:descr managed object property")
_CfprApAaaRoleIntId_Type = SnmpAdminString
_CfprApAaaRoleIntId_Object = MibTableColumn
cfprApAaaRoleIntId = _CfprApAaaRoleIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 7),
    _CfprApAaaRoleIntId_Type()
)
cfprApAaaRoleIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRoleIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleIntId.setDescription("Cisco Firepower aaa:Role:intId managed object property")
_CfprApAaaRoleName_Type = SnmpAdminString
_CfprApAaaRoleName_Object = MibTableColumn
cfprApAaaRoleName = _CfprApAaaRoleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 8),
    _CfprApAaaRoleName_Type()
)
cfprApAaaRoleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRoleName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRoleName.setDescription("Cisco Firepower aaa:Role:name managed object property")
_CfprApAaaRolePolicyLevel_Type = Gauge32
_CfprApAaaRolePolicyLevel_Object = MibTableColumn
cfprApAaaRolePolicyLevel = _CfprApAaaRolePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 9),
    _CfprApAaaRolePolicyLevel_Type()
)
cfprApAaaRolePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRolePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRolePolicyLevel.setDescription("Cisco Firepower aaa:Role:policyLevel managed object property")
_CfprApAaaRolePolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaRolePolicyOwner_Object = MibTableColumn
cfprApAaaRolePolicyOwner = _CfprApAaaRolePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 10),
    _CfprApAaaRolePolicyOwner_Type()
)
cfprApAaaRolePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRolePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRolePolicyOwner.setDescription("Cisco Firepower aaa:Role:policyOwner managed object property")
_CfprApAaaRolePriv_Type = CfprApAaaAccess
_CfprApAaaRolePriv_Object = MibTableColumn
cfprApAaaRolePriv = _CfprApAaaRolePriv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 38, 1, 11),
    _CfprApAaaRolePriv_Type()
)
cfprApAaaRolePriv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaRolePriv.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaRolePriv.setDescription("Cisco Firepower aaa:Role:priv managed object property")
_CfprApAaaSessionTable_Object = MibTable
cfprApAaaSessionTable = _CfprApAaaSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39)
)
if mibBuilder.loadTexts:
    cfprApAaaSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionTable.setDescription("Cisco Firepower aaa:Session managed object table")
_CfprApAaaSessionEntry_Object = MibTableRow
cfprApAaaSessionEntry = _CfprApAaaSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1)
)
cfprApAaaSessionEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaSessionInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionEntry.setDescription("Entry for the cfprApAaaSessionTable table.")
_CfprApAaaSessionInstanceId_Type = CfprApManagedObjectId
_CfprApAaaSessionInstanceId_Object = MibTableColumn
cfprApAaaSessionInstanceId = _CfprApAaaSessionInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 1),
    _CfprApAaaSessionInstanceId_Type()
)
cfprApAaaSessionInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaSessionInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaSessionDn_Type = CfprApManagedObjectDn
_CfprApAaaSessionDn_Object = MibTableColumn
cfprApAaaSessionDn = _CfprApAaaSessionDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 2),
    _CfprApAaaSessionDn_Type()
)
cfprApAaaSessionDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionDn.setDescription("Cisco Firepower aaa:Session:dn managed object property")
_CfprApAaaSessionRn_Type = SnmpAdminString
_CfprApAaaSessionRn_Object = MibTableColumn
cfprApAaaSessionRn = _CfprApAaaSessionRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 3),
    _CfprApAaaSessionRn_Type()
)
cfprApAaaSessionRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionRn.setDescription("Cisco Firepower aaa:Session:rn managed object property")
_CfprApAaaSessionHost_Type = SnmpAdminString
_CfprApAaaSessionHost_Object = MibTableColumn
cfprApAaaSessionHost = _CfprApAaaSessionHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 4),
    _CfprApAaaSessionHost_Type()
)
cfprApAaaSessionHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionHost.setDescription("Cisco Firepower aaa:Session:host managed object property")
_CfprApAaaSessionId_Type = SnmpAdminString
_CfprApAaaSessionId_Object = MibTableColumn
cfprApAaaSessionId = _CfprApAaaSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 5),
    _CfprApAaaSessionId_Type()
)
cfprApAaaSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionId.setDescription("Cisco Firepower aaa:Session:id managed object property")
_CfprApAaaSessionIntDel_Type = TruthValue
_CfprApAaaSessionIntDel_Object = MibTableColumn
cfprApAaaSessionIntDel = _CfprApAaaSessionIntDel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 6),
    _CfprApAaaSessionIntDel_Type()
)
cfprApAaaSessionIntDel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionIntDel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionIntDel.setDescription("Cisco Firepower aaa:Session:intDel managed object property")
_CfprApAaaSessionLoginTime_Type = DateAndTime
_CfprApAaaSessionLoginTime_Object = MibTableColumn
cfprApAaaSessionLoginTime = _CfprApAaaSessionLoginTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 7),
    _CfprApAaaSessionLoginTime_Type()
)
cfprApAaaSessionLoginTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLoginTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLoginTime.setDescription("Cisco Firepower aaa:Session:loginTime managed object property")
_CfprApAaaSessionPid_Type = Gauge32
_CfprApAaaSessionPid_Object = MibTableColumn
cfprApAaaSessionPid = _CfprApAaaSessionPid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 8),
    _CfprApAaaSessionPid_Type()
)
cfprApAaaSessionPid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionPid.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionPid.setDescription("Cisco Firepower aaa:Session:pid managed object property")
_CfprApAaaSessionRefreshPeriod_Type = Gauge32
_CfprApAaaSessionRefreshPeriod_Object = MibTableColumn
cfprApAaaSessionRefreshPeriod = _CfprApAaaSessionRefreshPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 9),
    _CfprApAaaSessionRefreshPeriod_Type()
)
cfprApAaaSessionRefreshPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionRefreshPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionRefreshPeriod.setDescription("Cisco Firepower aaa:Session:refreshPeriod managed object property")
_CfprApAaaSessionSessionTimeout_Type = Gauge32
_CfprApAaaSessionSessionTimeout_Object = MibTableColumn
cfprApAaaSessionSessionTimeout = _CfprApAaaSessionSessionTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 10),
    _CfprApAaaSessionSessionTimeout_Type()
)
cfprApAaaSessionSessionTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionSessionTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionSessionTimeout.setDescription("Cisco Firepower aaa:Session:sessionTimeout managed object property")
_CfprApAaaSessionSwitchId_Type = CfprApNetworkSwitchId
_CfprApAaaSessionSwitchId_Object = MibTableColumn
cfprApAaaSessionSwitchId = _CfprApAaaSessionSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 11),
    _CfprApAaaSessionSwitchId_Type()
)
cfprApAaaSessionSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionSwitchId.setDescription("Cisco Firepower aaa:Session:switchId managed object property")
_CfprApAaaSessionTerm_Type = SnmpAdminString
_CfprApAaaSessionTerm_Object = MibTableColumn
cfprApAaaSessionTerm = _CfprApAaaSessionTerm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 12),
    _CfprApAaaSessionTerm_Type()
)
cfprApAaaSessionTerm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionTerm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionTerm.setDescription("Cisco Firepower aaa:Session:term managed object property")
_CfprApAaaSessionUi_Type = CfprApAaaUserInterface
_CfprApAaaSessionUi_Object = MibTableColumn
cfprApAaaSessionUi = _CfprApAaaSessionUi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 13),
    _CfprApAaaSessionUi_Type()
)
cfprApAaaSessionUi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionUi.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionUi.setDescription("Cisco Firepower aaa:Session:ui managed object property")
_CfprApAaaSessionUser_Type = SnmpAdminString
_CfprApAaaSessionUser_Object = MibTableColumn
cfprApAaaSessionUser = _CfprApAaaSessionUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 39, 1, 14),
    _CfprApAaaSessionUser_Type()
)
cfprApAaaSessionUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionUser.setDescription("Cisco Firepower aaa:Session:user managed object property")
_CfprApAaaSessionInfoTable_Object = MibTable
cfprApAaaSessionInfoTable = _CfprApAaaSessionInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40)
)
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTable.setDescription("Cisco Firepower aaa:SessionInfo managed object table")
_CfprApAaaSessionInfoEntry_Object = MibTableRow
cfprApAaaSessionInfoEntry = _CfprApAaaSessionInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1)
)
cfprApAaaSessionInfoEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaSessionInfoInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoEntry.setDescription("Entry for the cfprApAaaSessionInfoTable table.")
_CfprApAaaSessionInfoInstanceId_Type = CfprApManagedObjectId
_CfprApAaaSessionInfoInstanceId_Object = MibTableColumn
cfprApAaaSessionInfoInstanceId = _CfprApAaaSessionInfoInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 1),
    _CfprApAaaSessionInfoInstanceId_Type()
)
cfprApAaaSessionInfoInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaSessionInfoDn_Type = CfprApManagedObjectDn
_CfprApAaaSessionInfoDn_Object = MibTableColumn
cfprApAaaSessionInfoDn = _CfprApAaaSessionInfoDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 2),
    _CfprApAaaSessionInfoDn_Type()
)
cfprApAaaSessionInfoDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoDn.setDescription("Cisco Firepower aaa:SessionInfo:dn managed object property")
_CfprApAaaSessionInfoRn_Type = SnmpAdminString
_CfprApAaaSessionInfoRn_Object = MibTableColumn
cfprApAaaSessionInfoRn = _CfprApAaaSessionInfoRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 3),
    _CfprApAaaSessionInfoRn_Type()
)
cfprApAaaSessionInfoRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoRn.setDescription("Cisco Firepower aaa:SessionInfo:rn managed object property")
_CfprApAaaSessionInfoAddress_Type = SnmpAdminString
_CfprApAaaSessionInfoAddress_Object = MibTableColumn
cfprApAaaSessionInfoAddress = _CfprApAaaSessionInfoAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 4),
    _CfprApAaaSessionInfoAddress_Type()
)
cfprApAaaSessionInfoAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoAddress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoAddress.setDescription("Cisco Firepower aaa:SessionInfo:address managed object property")
_CfprApAaaSessionInfoDestIp_Type = SnmpAdminString
_CfprApAaaSessionInfoDestIp_Object = MibTableColumn
cfprApAaaSessionInfoDestIp = _CfprApAaaSessionInfoDestIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 5),
    _CfprApAaaSessionInfoDestIp_Type()
)
cfprApAaaSessionInfoDestIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoDestIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoDestIp.setDescription("Cisco Firepower aaa:SessionInfo:destIp managed object property")
_CfprApAaaSessionInfoEtime_Type = DateAndTime
_CfprApAaaSessionInfoEtime_Object = MibTableColumn
cfprApAaaSessionInfoEtime = _CfprApAaaSessionInfoEtime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 6),
    _CfprApAaaSessionInfoEtime_Type()
)
cfprApAaaSessionInfoEtime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoEtime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoEtime.setDescription("Cisco Firepower aaa:SessionInfo:etime managed object property")
_CfprApAaaSessionInfoId_Type = SnmpAdminString
_CfprApAaaSessionInfoId_Object = MibTableColumn
cfprApAaaSessionInfoId = _CfprApAaaSessionInfoId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 7),
    _CfprApAaaSessionInfoId_Type()
)
cfprApAaaSessionInfoId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoId.setDescription("Cisco Firepower aaa:SessionInfo:id managed object property")
_CfprApAaaSessionInfoPriv_Type = SnmpAdminString
_CfprApAaaSessionInfoPriv_Object = MibTableColumn
cfprApAaaSessionInfoPriv = _CfprApAaaSessionInfoPriv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 8),
    _CfprApAaaSessionInfoPriv_Type()
)
cfprApAaaSessionInfoPriv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoPriv.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoPriv.setDescription("Cisco Firepower aaa:SessionInfo:priv managed object property")
_CfprApAaaSessionInfoType_Type = CfprApAaaCimcSessionType
_CfprApAaaSessionInfoType_Object = MibTableColumn
cfprApAaaSessionInfoType = _CfprApAaaSessionInfoType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 9),
    _CfprApAaaSessionInfoType_Type()
)
cfprApAaaSessionInfoType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoType.setDescription("Cisco Firepower aaa:SessionInfo:type managed object property")
_CfprApAaaSessionInfoUser_Type = SnmpAdminString
_CfprApAaaSessionInfoUser_Object = MibTableColumn
cfprApAaaSessionInfoUser = _CfprApAaaSessionInfoUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 10),
    _CfprApAaaSessionInfoUser_Type()
)
cfprApAaaSessionInfoUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoUser.setDescription("Cisco Firepower aaa:SessionInfo:user managed object property")
_CfprApAaaSessionInfoUserType_Type = CfprApAaaSession
_CfprApAaaSessionInfoUserType_Object = MibTableColumn
cfprApAaaSessionInfoUserType = _CfprApAaaSessionInfoUserType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 40, 1, 11),
    _CfprApAaaSessionInfoUserType_Type()
)
cfprApAaaSessionInfoUserType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoUserType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoUserType.setDescription("Cisco Firepower aaa:SessionInfo:userType managed object property")
_CfprApAaaSessionInfoTableTable_Object = MibTable
cfprApAaaSessionInfoTableTable = _CfprApAaaSessionInfoTableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 41)
)
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableTable.setDescription("Cisco Firepower aaa:SessionInfoTable managed object table")
_CfprApAaaSessionInfoTableEntry_Object = MibTableRow
cfprApAaaSessionInfoTableEntry = _CfprApAaaSessionInfoTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 41, 1)
)
cfprApAaaSessionInfoTableEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaSessionInfoTableInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableEntry.setDescription("Entry for the cfprApAaaSessionInfoTableTable table.")
_CfprApAaaSessionInfoTableInstanceId_Type = CfprApManagedObjectId
_CfprApAaaSessionInfoTableInstanceId_Object = MibTableColumn
cfprApAaaSessionInfoTableInstanceId = _CfprApAaaSessionInfoTableInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 41, 1, 1),
    _CfprApAaaSessionInfoTableInstanceId_Type()
)
cfprApAaaSessionInfoTableInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaSessionInfoTableDn_Type = CfprApManagedObjectDn
_CfprApAaaSessionInfoTableDn_Object = MibTableColumn
cfprApAaaSessionInfoTableDn = _CfprApAaaSessionInfoTableDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 41, 1, 2),
    _CfprApAaaSessionInfoTableDn_Type()
)
cfprApAaaSessionInfoTableDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableDn.setDescription("Cisco Firepower aaa:SessionInfoTable:dn managed object property")
_CfprApAaaSessionInfoTableRn_Type = SnmpAdminString
_CfprApAaaSessionInfoTableRn_Object = MibTableColumn
cfprApAaaSessionInfoTableRn = _CfprApAaaSessionInfoTableRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 41, 1, 3),
    _CfprApAaaSessionInfoTableRn_Type()
)
cfprApAaaSessionInfoTableRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionInfoTableRn.setDescription("Cisco Firepower aaa:SessionInfoTable:rn managed object property")
_CfprApAaaSessionLRTable_Object = MibTable
cfprApAaaSessionLRTable = _CfprApAaaSessionLRTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42)
)
if mibBuilder.loadTexts:
    cfprApAaaSessionLRTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRTable.setDescription("Cisco Firepower aaa:SessionLR managed object table")
_CfprApAaaSessionLREntry_Object = MibTableRow
cfprApAaaSessionLREntry = _CfprApAaaSessionLREntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1)
)
cfprApAaaSessionLREntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaSessionLRInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaSessionLREntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLREntry.setDescription("Entry for the cfprApAaaSessionLRTable table.")
_CfprApAaaSessionLRInstanceId_Type = CfprApManagedObjectId
_CfprApAaaSessionLRInstanceId_Object = MibTableColumn
cfprApAaaSessionLRInstanceId = _CfprApAaaSessionLRInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 1),
    _CfprApAaaSessionLRInstanceId_Type()
)
cfprApAaaSessionLRInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaSessionLRDn_Type = CfprApManagedObjectDn
_CfprApAaaSessionLRDn_Object = MibTableColumn
cfprApAaaSessionLRDn = _CfprApAaaSessionLRDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 2),
    _CfprApAaaSessionLRDn_Type()
)
cfprApAaaSessionLRDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRDn.setDescription("Cisco Firepower aaa:SessionLR:dn managed object property")
_CfprApAaaSessionLRRn_Type = SnmpAdminString
_CfprApAaaSessionLRRn_Object = MibTableColumn
cfprApAaaSessionLRRn = _CfprApAaaSessionLRRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 3),
    _CfprApAaaSessionLRRn_Type()
)
cfprApAaaSessionLRRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRRn.setDescription("Cisco Firepower aaa:SessionLR:rn managed object property")
_CfprApAaaSessionLRAffected_Type = SnmpAdminString
_CfprApAaaSessionLRAffected_Object = MibTableColumn
cfprApAaaSessionLRAffected = _CfprApAaaSessionLRAffected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 4),
    _CfprApAaaSessionLRAffected_Type()
)
cfprApAaaSessionLRAffected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRAffected.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRAffected.setDescription("Cisco Firepower aaa:SessionLR:affected managed object property")
_CfprApAaaSessionLRCause_Type = CfprApConditionCause
_CfprApAaaSessionLRCause_Object = MibTableColumn
cfprApAaaSessionLRCause = _CfprApAaaSessionLRCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 5),
    _CfprApAaaSessionLRCause_Type()
)
cfprApAaaSessionLRCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRCause.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRCause.setDescription("Cisco Firepower aaa:SessionLR:cause managed object property")
_CfprApAaaSessionLRChangeSet_Type = SnmpAdminString
_CfprApAaaSessionLRChangeSet_Object = MibTableColumn
cfprApAaaSessionLRChangeSet = _CfprApAaaSessionLRChangeSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 6),
    _CfprApAaaSessionLRChangeSet_Type()
)
cfprApAaaSessionLRChangeSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRChangeSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRChangeSet.setDescription("Cisco Firepower aaa:SessionLR:changeSet managed object property")
_CfprApAaaSessionLRCode_Type = CfprApConditionCode
_CfprApAaaSessionLRCode_Object = MibTableColumn
cfprApAaaSessionLRCode = _CfprApAaaSessionLRCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 7),
    _CfprApAaaSessionLRCode_Type()
)
cfprApAaaSessionLRCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRCode.setDescription("Cisco Firepower aaa:SessionLR:code managed object property")
_CfprApAaaSessionLRCreated_Type = DateAndTime
_CfprApAaaSessionLRCreated_Object = MibTableColumn
cfprApAaaSessionLRCreated = _CfprApAaaSessionLRCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 8),
    _CfprApAaaSessionLRCreated_Type()
)
cfprApAaaSessionLRCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRCreated.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRCreated.setDescription("Cisco Firepower aaa:SessionLR:created managed object property")
_CfprApAaaSessionLRDescr_Type = SnmpAdminString
_CfprApAaaSessionLRDescr_Object = MibTableColumn
cfprApAaaSessionLRDescr = _CfprApAaaSessionLRDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 9),
    _CfprApAaaSessionLRDescr_Type()
)
cfprApAaaSessionLRDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRDescr.setDescription("Cisco Firepower aaa:SessionLR:descr managed object property")
_CfprApAaaSessionLRId_Type = Gauge32
_CfprApAaaSessionLRId_Object = MibTableColumn
cfprApAaaSessionLRId = _CfprApAaaSessionLRId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 10),
    _CfprApAaaSessionLRId_Type()
)
cfprApAaaSessionLRId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRId.setDescription("Cisco Firepower aaa:SessionLR:id managed object property")
_CfprApAaaSessionLRInd_Type = CfprApConditionActionIndicator
_CfprApAaaSessionLRInd_Object = MibTableColumn
cfprApAaaSessionLRInd = _CfprApAaaSessionLRInd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 11),
    _CfprApAaaSessionLRInd_Type()
)
cfprApAaaSessionLRInd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRInd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRInd.setDescription("Cisco Firepower aaa:SessionLR:ind managed object property")
_CfprApAaaSessionLRSessionId_Type = SnmpAdminString
_CfprApAaaSessionLRSessionId_Object = MibTableColumn
cfprApAaaSessionLRSessionId = _CfprApAaaSessionLRSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 12),
    _CfprApAaaSessionLRSessionId_Type()
)
cfprApAaaSessionLRSessionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRSessionId.setDescription("Cisco Firepower aaa:SessionLR:sessionId managed object property")
_CfprApAaaSessionLRSeverity_Type = CfprApConditionSeverity
_CfprApAaaSessionLRSeverity_Object = MibTableColumn
cfprApAaaSessionLRSeverity = _CfprApAaaSessionLRSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 13),
    _CfprApAaaSessionLRSeverity_Type()
)
cfprApAaaSessionLRSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRSeverity.setDescription("Cisco Firepower aaa:SessionLR:severity managed object property")
_CfprApAaaSessionLRTrig_Type = Gauge32
_CfprApAaaSessionLRTrig_Object = MibTableColumn
cfprApAaaSessionLRTrig = _CfprApAaaSessionLRTrig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 14),
    _CfprApAaaSessionLRTrig_Type()
)
cfprApAaaSessionLRTrig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRTrig.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRTrig.setDescription("Cisco Firepower aaa:SessionLR:trig managed object property")
_CfprApAaaSessionLRTxId_Type = Unsigned64
_CfprApAaaSessionLRTxId_Object = MibTableColumn
cfprApAaaSessionLRTxId = _CfprApAaaSessionLRTxId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 15),
    _CfprApAaaSessionLRTxId_Type()
)
cfprApAaaSessionLRTxId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRTxId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRTxId.setDescription("Cisco Firepower aaa:SessionLR:txId managed object property")
_CfprApAaaSessionLRUser_Type = SnmpAdminString
_CfprApAaaSessionLRUser_Object = MibTableColumn
cfprApAaaSessionLRUser = _CfprApAaaSessionLRUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 42, 1, 16),
    _CfprApAaaSessionLRUser_Type()
)
cfprApAaaSessionLRUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSessionLRUser.setDescription("Cisco Firepower aaa:SessionLR:user managed object property")
_CfprApAaaShellLoginTable_Object = MibTable
cfprApAaaShellLoginTable = _CfprApAaaShellLoginTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43)
)
if mibBuilder.loadTexts:
    cfprApAaaShellLoginTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginTable.setDescription("Cisco Firepower aaa:ShellLogin managed object table")
_CfprApAaaShellLoginEntry_Object = MibTableRow
cfprApAaaShellLoginEntry = _CfprApAaaShellLoginEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1)
)
cfprApAaaShellLoginEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaShellLoginInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaShellLoginEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginEntry.setDescription("Entry for the cfprApAaaShellLoginTable table.")
_CfprApAaaShellLoginInstanceId_Type = CfprApManagedObjectId
_CfprApAaaShellLoginInstanceId_Object = MibTableColumn
cfprApAaaShellLoginInstanceId = _CfprApAaaShellLoginInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 1),
    _CfprApAaaShellLoginInstanceId_Type()
)
cfprApAaaShellLoginInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaShellLoginDn_Type = CfprApManagedObjectDn
_CfprApAaaShellLoginDn_Object = MibTableColumn
cfprApAaaShellLoginDn = _CfprApAaaShellLoginDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 2),
    _CfprApAaaShellLoginDn_Type()
)
cfprApAaaShellLoginDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginDn.setDescription("Cisco Firepower aaa:ShellLogin:dn managed object property")
_CfprApAaaShellLoginRn_Type = SnmpAdminString
_CfprApAaaShellLoginRn_Object = MibTableColumn
cfprApAaaShellLoginRn = _CfprApAaaShellLoginRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 3),
    _CfprApAaaShellLoginRn_Type()
)
cfprApAaaShellLoginRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginRn.setDescription("Cisco Firepower aaa:ShellLogin:rn managed object property")
_CfprApAaaShellLoginDescr_Type = SnmpAdminString
_CfprApAaaShellLoginDescr_Object = MibTableColumn
cfprApAaaShellLoginDescr = _CfprApAaaShellLoginDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 4),
    _CfprApAaaShellLoginDescr_Type()
)
cfprApAaaShellLoginDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginDescr.setDescription("Cisco Firepower aaa:ShellLogin:descr managed object property")
_CfprApAaaShellLoginId_Type = SnmpAdminString
_CfprApAaaShellLoginId_Object = MibTableColumn
cfprApAaaShellLoginId = _CfprApAaaShellLoginId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 5),
    _CfprApAaaShellLoginId_Type()
)
cfprApAaaShellLoginId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginId.setDescription("Cisco Firepower aaa:ShellLogin:id managed object property")
_CfprApAaaShellLoginIntId_Type = SnmpAdminString
_CfprApAaaShellLoginIntId_Object = MibTableColumn
cfprApAaaShellLoginIntId = _CfprApAaaShellLoginIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 6),
    _CfprApAaaShellLoginIntId_Type()
)
cfprApAaaShellLoginIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginIntId.setDescription("Cisco Firepower aaa:ShellLogin:intId managed object property")
_CfprApAaaShellLoginLocalHost_Type = SnmpAdminString
_CfprApAaaShellLoginLocalHost_Object = MibTableColumn
cfprApAaaShellLoginLocalHost = _CfprApAaaShellLoginLocalHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 7),
    _CfprApAaaShellLoginLocalHost_Type()
)
cfprApAaaShellLoginLocalHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginLocalHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginLocalHost.setDescription("Cisco Firepower aaa:ShellLogin:localHost managed object property")
_CfprApAaaShellLoginName_Type = SnmpAdminString
_CfprApAaaShellLoginName_Object = MibTableColumn
cfprApAaaShellLoginName = _CfprApAaaShellLoginName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 8),
    _CfprApAaaShellLoginName_Type()
)
cfprApAaaShellLoginName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginName.setDescription("Cisco Firepower aaa:ShellLogin:name managed object property")
_CfprApAaaShellLoginPolicyLevel_Type = Gauge32
_CfprApAaaShellLoginPolicyLevel_Object = MibTableColumn
cfprApAaaShellLoginPolicyLevel = _CfprApAaaShellLoginPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 9),
    _CfprApAaaShellLoginPolicyLevel_Type()
)
cfprApAaaShellLoginPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginPolicyLevel.setDescription("Cisco Firepower aaa:ShellLogin:policyLevel managed object property")
_CfprApAaaShellLoginPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaShellLoginPolicyOwner_Object = MibTableColumn
cfprApAaaShellLoginPolicyOwner = _CfprApAaaShellLoginPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 10),
    _CfprApAaaShellLoginPolicyOwner_Type()
)
cfprApAaaShellLoginPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginPolicyOwner.setDescription("Cisco Firepower aaa:ShellLogin:policyOwner managed object property")
_CfprApAaaShellLoginRemoteHost_Type = SnmpAdminString
_CfprApAaaShellLoginRemoteHost_Object = MibTableColumn
cfprApAaaShellLoginRemoteHost = _CfprApAaaShellLoginRemoteHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 11),
    _CfprApAaaShellLoginRemoteHost_Type()
)
cfprApAaaShellLoginRemoteHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginRemoteHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginRemoteHost.setDescription("Cisco Firepower aaa:ShellLogin:remoteHost managed object property")
_CfprApAaaShellLoginSession_Type = CfprApAaaSession
_CfprApAaaShellLoginSession_Object = MibTableColumn
cfprApAaaShellLoginSession = _CfprApAaaShellLoginSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 12),
    _CfprApAaaShellLoginSession_Type()
)
cfprApAaaShellLoginSession.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginSession.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginSession.setDescription("Cisco Firepower aaa:ShellLogin:session managed object property")
_CfprApAaaShellLoginSwitchId_Type = CfprApNetworkSwitchId
_CfprApAaaShellLoginSwitchId_Object = MibTableColumn
cfprApAaaShellLoginSwitchId = _CfprApAaaShellLoginSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 43, 1, 13),
    _CfprApAaaShellLoginSwitchId_Type()
)
cfprApAaaShellLoginSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaShellLoginSwitchId.setDescription("Cisco Firepower aaa:ShellLogin:switchId managed object property")
_CfprApAaaSshAuthTable_Object = MibTable
cfprApAaaSshAuthTable = _CfprApAaaSshAuthTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44)
)
if mibBuilder.loadTexts:
    cfprApAaaSshAuthTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthTable.setDescription("Cisco Firepower aaa:SshAuth managed object table")
_CfprApAaaSshAuthEntry_Object = MibTableRow
cfprApAaaSshAuthEntry = _CfprApAaaSshAuthEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44, 1)
)
cfprApAaaSshAuthEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaSshAuthInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaSshAuthEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthEntry.setDescription("Entry for the cfprApAaaSshAuthTable table.")
_CfprApAaaSshAuthInstanceId_Type = CfprApManagedObjectId
_CfprApAaaSshAuthInstanceId_Object = MibTableColumn
cfprApAaaSshAuthInstanceId = _CfprApAaaSshAuthInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44, 1, 1),
    _CfprApAaaSshAuthInstanceId_Type()
)
cfprApAaaSshAuthInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaSshAuthDn_Type = CfprApManagedObjectDn
_CfprApAaaSshAuthDn_Object = MibTableColumn
cfprApAaaSshAuthDn = _CfprApAaaSshAuthDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44, 1, 2),
    _CfprApAaaSshAuthDn_Type()
)
cfprApAaaSshAuthDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthDn.setDescription("Cisco Firepower aaa:SshAuth:dn managed object property")
_CfprApAaaSshAuthRn_Type = SnmpAdminString
_CfprApAaaSshAuthRn_Object = MibTableColumn
cfprApAaaSshAuthRn = _CfprApAaaSshAuthRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44, 1, 3),
    _CfprApAaaSshAuthRn_Type()
)
cfprApAaaSshAuthRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthRn.setDescription("Cisco Firepower aaa:SshAuth:rn managed object property")
_CfprApAaaSshAuthData_Type = SnmpAdminString
_CfprApAaaSshAuthData_Object = MibTableColumn
cfprApAaaSshAuthData = _CfprApAaaSshAuthData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44, 1, 4),
    _CfprApAaaSshAuthData_Type()
)
cfprApAaaSshAuthData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthData.setDescription("Cisco Firepower aaa:SshAuth:data managed object property")
_CfprApAaaSshAuthOldStrType_Type = CfprApAaaSshStr
_CfprApAaaSshAuthOldStrType_Object = MibTableColumn
cfprApAaaSshAuthOldStrType = _CfprApAaaSshAuthOldStrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44, 1, 5),
    _CfprApAaaSshAuthOldStrType_Type()
)
cfprApAaaSshAuthOldStrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthOldStrType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthOldStrType.setDescription("Cisco Firepower aaa:SshAuth:oldStrType managed object property")
_CfprApAaaSshAuthStrType_Type = CfprApAaaSshStr
_CfprApAaaSshAuthStrType_Object = MibTableColumn
cfprApAaaSshAuthStrType = _CfprApAaaSshAuthStrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 44, 1, 6),
    _CfprApAaaSshAuthStrType_Type()
)
cfprApAaaSshAuthStrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthStrType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaSshAuthStrType.setDescription("Cisco Firepower aaa:SshAuth:strType managed object property")
_CfprApAaaTacacsPlusEpTable_Object = MibTable
cfprApAaaTacacsPlusEpTable = _CfprApAaaTacacsPlusEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45)
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpTable.setDescription("Cisco Firepower aaa:TacacsPlusEp managed object table")
_CfprApAaaTacacsPlusEpEntry_Object = MibTableRow
cfprApAaaTacacsPlusEpEntry = _CfprApAaaTacacsPlusEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1)
)
cfprApAaaTacacsPlusEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaTacacsPlusEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpEntry.setDescription("Entry for the cfprApAaaTacacsPlusEpTable table.")
_CfprApAaaTacacsPlusEpInstanceId_Type = CfprApManagedObjectId
_CfprApAaaTacacsPlusEpInstanceId_Object = MibTableColumn
cfprApAaaTacacsPlusEpInstanceId = _CfprApAaaTacacsPlusEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 1),
    _CfprApAaaTacacsPlusEpInstanceId_Type()
)
cfprApAaaTacacsPlusEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaTacacsPlusEpDn_Type = CfprApManagedObjectDn
_CfprApAaaTacacsPlusEpDn_Object = MibTableColumn
cfprApAaaTacacsPlusEpDn = _CfprApAaaTacacsPlusEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 2),
    _CfprApAaaTacacsPlusEpDn_Type()
)
cfprApAaaTacacsPlusEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpDn.setDescription("Cisco Firepower aaa:TacacsPlusEp:dn managed object property")
_CfprApAaaTacacsPlusEpRn_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpRn_Object = MibTableColumn
cfprApAaaTacacsPlusEpRn = _CfprApAaaTacacsPlusEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 3),
    _CfprApAaaTacacsPlusEpRn_Type()
)
cfprApAaaTacacsPlusEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpRn.setDescription("Cisco Firepower aaa:TacacsPlusEp:rn managed object property")
_CfprApAaaTacacsPlusEpDescr_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpDescr_Object = MibTableColumn
cfprApAaaTacacsPlusEpDescr = _CfprApAaaTacacsPlusEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 4),
    _CfprApAaaTacacsPlusEpDescr_Type()
)
cfprApAaaTacacsPlusEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpDescr.setDescription("Cisco Firepower aaa:TacacsPlusEp:descr managed object property")
_CfprApAaaTacacsPlusEpFsmDescr_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmDescr_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmDescr = _CfprApAaaTacacsPlusEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 5),
    _CfprApAaaTacacsPlusEpFsmDescr_Type()
)
cfprApAaaTacacsPlusEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmDescr.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmDescr managed object property")
_CfprApAaaTacacsPlusEpFsmPrev_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmPrev_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmPrev = _CfprApAaaTacacsPlusEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 6),
    _CfprApAaaTacacsPlusEpFsmPrev_Type()
)
cfprApAaaTacacsPlusEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmPrev.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmPrev managed object property")
_CfprApAaaTacacsPlusEpFsmProgr_Type = Gauge32
_CfprApAaaTacacsPlusEpFsmProgr_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmProgr = _CfprApAaaTacacsPlusEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 7),
    _CfprApAaaTacacsPlusEpFsmProgr_Type()
)
cfprApAaaTacacsPlusEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmProgr.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmProgr managed object property")
_CfprApAaaTacacsPlusEpFsmRmtInvErrCode_Type = Gauge32
_CfprApAaaTacacsPlusEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmRmtInvErrCode = _CfprApAaaTacacsPlusEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 8),
    _CfprApAaaTacacsPlusEpFsmRmtInvErrCode_Type()
)
cfprApAaaTacacsPlusEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtInvErrCode.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmRmtInvErrCode managed object property")
_CfprApAaaTacacsPlusEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmRmtInvErrDescr = _CfprApAaaTacacsPlusEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 9),
    _CfprApAaaTacacsPlusEpFsmRmtInvErrDescr_Type()
)
cfprApAaaTacacsPlusEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtInvErrDescr.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmRmtInvErrDescr managed object property")
_CfprApAaaTacacsPlusEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaTacacsPlusEpFsmRmtInvRslt_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmRmtInvRslt = _CfprApAaaTacacsPlusEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 10),
    _CfprApAaaTacacsPlusEpFsmRmtInvRslt_Type()
)
cfprApAaaTacacsPlusEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtInvRslt.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmRmtInvRslt managed object property")
_CfprApAaaTacacsPlusEpFsmStageDescr_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmStageDescr_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageDescr = _CfprApAaaTacacsPlusEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 11),
    _CfprApAaaTacacsPlusEpFsmStageDescr_Type()
)
cfprApAaaTacacsPlusEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageDescr.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmStageDescr managed object property")
_CfprApAaaTacacsPlusEpFsmStamp_Type = DateAndTime
_CfprApAaaTacacsPlusEpFsmStamp_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStamp = _CfprApAaaTacacsPlusEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 12),
    _CfprApAaaTacacsPlusEpFsmStamp_Type()
)
cfprApAaaTacacsPlusEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStamp.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmStamp managed object property")
_CfprApAaaTacacsPlusEpFsmStatus_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmStatus_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStatus = _CfprApAaaTacacsPlusEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 13),
    _CfprApAaaTacacsPlusEpFsmStatus_Type()
)
cfprApAaaTacacsPlusEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStatus.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmStatus managed object property")
_CfprApAaaTacacsPlusEpFsmTry_Type = Gauge32
_CfprApAaaTacacsPlusEpFsmTry_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmTry = _CfprApAaaTacacsPlusEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 14),
    _CfprApAaaTacacsPlusEpFsmTry_Type()
)
cfprApAaaTacacsPlusEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmTry.setDescription("Cisco Firepower aaa:TacacsPlusEp:fsmTry managed object property")
_CfprApAaaTacacsPlusEpIntId_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpIntId_Object = MibTableColumn
cfprApAaaTacacsPlusEpIntId = _CfprApAaaTacacsPlusEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 15),
    _CfprApAaaTacacsPlusEpIntId_Type()
)
cfprApAaaTacacsPlusEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpIntId.setDescription("Cisco Firepower aaa:TacacsPlusEp:intId managed object property")
_CfprApAaaTacacsPlusEpName_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpName_Object = MibTableColumn
cfprApAaaTacacsPlusEpName = _CfprApAaaTacacsPlusEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 16),
    _CfprApAaaTacacsPlusEpName_Type()
)
cfprApAaaTacacsPlusEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpName.setDescription("Cisco Firepower aaa:TacacsPlusEp:name managed object property")
_CfprApAaaTacacsPlusEpPolicyLevel_Type = Gauge32
_CfprApAaaTacacsPlusEpPolicyLevel_Object = MibTableColumn
cfprApAaaTacacsPlusEpPolicyLevel = _CfprApAaaTacacsPlusEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 17),
    _CfprApAaaTacacsPlusEpPolicyLevel_Type()
)
cfprApAaaTacacsPlusEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpPolicyLevel.setDescription("Cisco Firepower aaa:TacacsPlusEp:policyLevel managed object property")
_CfprApAaaTacacsPlusEpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaTacacsPlusEpPolicyOwner_Object = MibTableColumn
cfprApAaaTacacsPlusEpPolicyOwner = _CfprApAaaTacacsPlusEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 18),
    _CfprApAaaTacacsPlusEpPolicyOwner_Type()
)
cfprApAaaTacacsPlusEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpPolicyOwner.setDescription("Cisco Firepower aaa:TacacsPlusEp:policyOwner managed object property")
_CfprApAaaTacacsPlusEpRetries_Type = Gauge32
_CfprApAaaTacacsPlusEpRetries_Object = MibTableColumn
cfprApAaaTacacsPlusEpRetries = _CfprApAaaTacacsPlusEpRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 19),
    _CfprApAaaTacacsPlusEpRetries_Type()
)
cfprApAaaTacacsPlusEpRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpRetries.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpRetries.setDescription("Cisco Firepower aaa:TacacsPlusEp:retries managed object property")
_CfprApAaaTacacsPlusEpTimeout_Type = Gauge32
_CfprApAaaTacacsPlusEpTimeout_Object = MibTableColumn
cfprApAaaTacacsPlusEpTimeout = _CfprApAaaTacacsPlusEpTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 45, 1, 20),
    _CfprApAaaTacacsPlusEpTimeout_Type()
)
cfprApAaaTacacsPlusEpTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpTimeout.setDescription("Cisco Firepower aaa:TacacsPlusEp:timeout managed object property")
_CfprApAaaTacacsPlusEpFsmTable_Object = MibTable
cfprApAaaTacacsPlusEpFsmTable = _CfprApAaaTacacsPlusEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46)
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmTable.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm managed object table")
_CfprApAaaTacacsPlusEpFsmEntry_Object = MibTableRow
cfprApAaaTacacsPlusEpFsmEntry = _CfprApAaaTacacsPlusEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1)
)
cfprApAaaTacacsPlusEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaTacacsPlusEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmEntry.setDescription("Entry for the cfprApAaaTacacsPlusEpFsmTable table.")
_CfprApAaaTacacsPlusEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaTacacsPlusEpFsmInstanceId_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmInstanceId = _CfprApAaaTacacsPlusEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 1),
    _CfprApAaaTacacsPlusEpFsmInstanceId_Type()
)
cfprApAaaTacacsPlusEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaTacacsPlusEpFsmDn_Type = CfprApManagedObjectDn
_CfprApAaaTacacsPlusEpFsmDn_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmDn = _CfprApAaaTacacsPlusEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 2),
    _CfprApAaaTacacsPlusEpFsmDn_Type()
)
cfprApAaaTacacsPlusEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmDn.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:dn managed object property")
_CfprApAaaTacacsPlusEpFsmRn_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmRn_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmRn = _CfprApAaaTacacsPlusEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 3),
    _CfprApAaaTacacsPlusEpFsmRn_Type()
)
cfprApAaaTacacsPlusEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRn.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:rn managed object property")
_CfprApAaaTacacsPlusEpFsmCompletionTime_Type = DateAndTime
_CfprApAaaTacacsPlusEpFsmCompletionTime_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmCompletionTime = _CfprApAaaTacacsPlusEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 4),
    _CfprApAaaTacacsPlusEpFsmCompletionTime_Type()
)
cfprApAaaTacacsPlusEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmCompletionTime.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:completionTime managed object property")
_CfprApAaaTacacsPlusEpFsmCurrentFsm_Type = CfprApAaaTacacsPlusEpFsmCurrentFsm
_CfprApAaaTacacsPlusEpFsmCurrentFsm_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmCurrentFsm = _CfprApAaaTacacsPlusEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 5),
    _CfprApAaaTacacsPlusEpFsmCurrentFsm_Type()
)
cfprApAaaTacacsPlusEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmCurrentFsm.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:currentFsm managed object property")
_CfprApAaaTacacsPlusEpFsmDescrData_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmDescrData_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmDescrData = _CfprApAaaTacacsPlusEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 6),
    _CfprApAaaTacacsPlusEpFsmDescrData_Type()
)
cfprApAaaTacacsPlusEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmDescrData.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:descr managed object property")
_CfprApAaaTacacsPlusEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaTacacsPlusEpFsmFsmStatus_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmFsmStatus = _CfprApAaaTacacsPlusEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 7),
    _CfprApAaaTacacsPlusEpFsmFsmStatus_Type()
)
cfprApAaaTacacsPlusEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmFsmStatus.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:fsmStatus managed object property")
_CfprApAaaTacacsPlusEpFsmProgress_Type = Gauge32
_CfprApAaaTacacsPlusEpFsmProgress_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmProgress = _CfprApAaaTacacsPlusEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 8),
    _CfprApAaaTacacsPlusEpFsmProgress_Type()
)
cfprApAaaTacacsPlusEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmProgress.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:progress managed object property")
_CfprApAaaTacacsPlusEpFsmRmtErrCode_Type = Gauge32
_CfprApAaaTacacsPlusEpFsmRmtErrCode_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmRmtErrCode = _CfprApAaaTacacsPlusEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 9),
    _CfprApAaaTacacsPlusEpFsmRmtErrCode_Type()
)
cfprApAaaTacacsPlusEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtErrCode.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:rmtErrCode managed object property")
_CfprApAaaTacacsPlusEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmRmtErrDescr_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmRmtErrDescr = _CfprApAaaTacacsPlusEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 10),
    _CfprApAaaTacacsPlusEpFsmRmtErrDescr_Type()
)
cfprApAaaTacacsPlusEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtErrDescr.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:rmtErrDescr managed object property")
_CfprApAaaTacacsPlusEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaTacacsPlusEpFsmRmtRslt_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmRmtRslt = _CfprApAaaTacacsPlusEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 46, 1, 11),
    _CfprApAaaTacacsPlusEpFsmRmtRslt_Type()
)
cfprApAaaTacacsPlusEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmRmtRslt.setDescription("Cisco Firepower aaa:TacacsPlusEpFsm:rmtRslt managed object property")
_CfprApAaaTacacsPlusEpFsmStageTable_Object = MibTable
cfprApAaaTacacsPlusEpFsmStageTable = _CfprApAaaTacacsPlusEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47)
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageTable.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage managed object table")
_CfprApAaaTacacsPlusEpFsmStageEntry_Object = MibTableRow
cfprApAaaTacacsPlusEpFsmStageEntry = _CfprApAaaTacacsPlusEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1)
)
cfprApAaaTacacsPlusEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaTacacsPlusEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageEntry.setDescription("Entry for the cfprApAaaTacacsPlusEpFsmStageTable table.")
_CfprApAaaTacacsPlusEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApAaaTacacsPlusEpFsmStageInstanceId_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageInstanceId = _CfprApAaaTacacsPlusEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 1),
    _CfprApAaaTacacsPlusEpFsmStageInstanceId_Type()
)
cfprApAaaTacacsPlusEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaTacacsPlusEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApAaaTacacsPlusEpFsmStageDn_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageDn = _CfprApAaaTacacsPlusEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 2),
    _CfprApAaaTacacsPlusEpFsmStageDn_Type()
)
cfprApAaaTacacsPlusEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageDn.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:dn managed object property")
_CfprApAaaTacacsPlusEpFsmStageRn_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmStageRn_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageRn = _CfprApAaaTacacsPlusEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 3),
    _CfprApAaaTacacsPlusEpFsmStageRn_Type()
)
cfprApAaaTacacsPlusEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageRn.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:rn managed object property")
_CfprApAaaTacacsPlusEpFsmStageDescrData_Type = SnmpAdminString
_CfprApAaaTacacsPlusEpFsmStageDescrData_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageDescrData = _CfprApAaaTacacsPlusEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 4),
    _CfprApAaaTacacsPlusEpFsmStageDescrData_Type()
)
cfprApAaaTacacsPlusEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageDescrData.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:descr managed object property")
_CfprApAaaTacacsPlusEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApAaaTacacsPlusEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageLastUpdateTime = _CfprApAaaTacacsPlusEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 5),
    _CfprApAaaTacacsPlusEpFsmStageLastUpdateTime_Type()
)
cfprApAaaTacacsPlusEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageLastUpdateTime.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:lastUpdateTime managed object property")
_CfprApAaaTacacsPlusEpFsmStageName_Type = CfprApAaaTacacsPlusEpFsmStageName
_CfprApAaaTacacsPlusEpFsmStageName_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageName = _CfprApAaaTacacsPlusEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 6),
    _CfprApAaaTacacsPlusEpFsmStageName_Type()
)
cfprApAaaTacacsPlusEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageName.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:name managed object property")
_CfprApAaaTacacsPlusEpFsmStageOrder_Type = Gauge32
_CfprApAaaTacacsPlusEpFsmStageOrder_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageOrder = _CfprApAaaTacacsPlusEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 7),
    _CfprApAaaTacacsPlusEpFsmStageOrder_Type()
)
cfprApAaaTacacsPlusEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageOrder.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:order managed object property")
_CfprApAaaTacacsPlusEpFsmStageRetry_Type = Gauge32
_CfprApAaaTacacsPlusEpFsmStageRetry_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageRetry = _CfprApAaaTacacsPlusEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 8),
    _CfprApAaaTacacsPlusEpFsmStageRetry_Type()
)
cfprApAaaTacacsPlusEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageRetry.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:retry managed object property")
_CfprApAaaTacacsPlusEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaTacacsPlusEpFsmStageStageStatus_Object = MibTableColumn
cfprApAaaTacacsPlusEpFsmStageStageStatus = _CfprApAaaTacacsPlusEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 47, 1, 9),
    _CfprApAaaTacacsPlusEpFsmStageStageStatus_Type()
)
cfprApAaaTacacsPlusEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusEpFsmStageStageStatus.setDescription("Cisco Firepower aaa:TacacsPlusEpFsmStage:stageStatus managed object property")
_CfprApAaaTacacsPlusProviderTable_Object = MibTable
cfprApAaaTacacsPlusProviderTable = _CfprApAaaTacacsPlusProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48)
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderTable.setDescription("Cisco Firepower aaa:TacacsPlusProvider managed object table")
_CfprApAaaTacacsPlusProviderEntry_Object = MibTableRow
cfprApAaaTacacsPlusProviderEntry = _CfprApAaaTacacsPlusProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1)
)
cfprApAaaTacacsPlusProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaTacacsPlusProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderEntry.setDescription("Entry for the cfprApAaaTacacsPlusProviderTable table.")
_CfprApAaaTacacsPlusProviderInstanceId_Type = CfprApManagedObjectId
_CfprApAaaTacacsPlusProviderInstanceId_Object = MibTableColumn
cfprApAaaTacacsPlusProviderInstanceId = _CfprApAaaTacacsPlusProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 1),
    _CfprApAaaTacacsPlusProviderInstanceId_Type()
)
cfprApAaaTacacsPlusProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaTacacsPlusProviderDn_Type = CfprApManagedObjectDn
_CfprApAaaTacacsPlusProviderDn_Object = MibTableColumn
cfprApAaaTacacsPlusProviderDn = _CfprApAaaTacacsPlusProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 2),
    _CfprApAaaTacacsPlusProviderDn_Type()
)
cfprApAaaTacacsPlusProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderDn.setDescription("Cisco Firepower aaa:TacacsPlusProvider:dn managed object property")
_CfprApAaaTacacsPlusProviderRn_Type = SnmpAdminString
_CfprApAaaTacacsPlusProviderRn_Object = MibTableColumn
cfprApAaaTacacsPlusProviderRn = _CfprApAaaTacacsPlusProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 3),
    _CfprApAaaTacacsPlusProviderRn_Type()
)
cfprApAaaTacacsPlusProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderRn.setDescription("Cisco Firepower aaa:TacacsPlusProvider:rn managed object property")
_CfprApAaaTacacsPlusProviderDescr_Type = SnmpAdminString
_CfprApAaaTacacsPlusProviderDescr_Object = MibTableColumn
cfprApAaaTacacsPlusProviderDescr = _CfprApAaaTacacsPlusProviderDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 4),
    _CfprApAaaTacacsPlusProviderDescr_Type()
)
cfprApAaaTacacsPlusProviderDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderDescr.setDescription("Cisco Firepower aaa:TacacsPlusProvider:descr managed object property")
_CfprApAaaTacacsPlusProviderEncKey_Type = SnmpAdminString
_CfprApAaaTacacsPlusProviderEncKey_Object = MibTableColumn
cfprApAaaTacacsPlusProviderEncKey = _CfprApAaaTacacsPlusProviderEncKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 5),
    _CfprApAaaTacacsPlusProviderEncKey_Type()
)
cfprApAaaTacacsPlusProviderEncKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderEncKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderEncKey.setDescription("Cisco Firepower aaa:TacacsPlusProvider:encKey managed object property")
_CfprApAaaTacacsPlusProviderKey_Type = SnmpAdminString
_CfprApAaaTacacsPlusProviderKey_Object = MibTableColumn
cfprApAaaTacacsPlusProviderKey = _CfprApAaaTacacsPlusProviderKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 6),
    _CfprApAaaTacacsPlusProviderKey_Type()
)
cfprApAaaTacacsPlusProviderKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderKey.setDescription("Cisco Firepower aaa:TacacsPlusProvider:key managed object property")
_CfprApAaaTacacsPlusProviderKeySet_Type = TruthValue
_CfprApAaaTacacsPlusProviderKeySet_Object = MibTableColumn
cfprApAaaTacacsPlusProviderKeySet = _CfprApAaaTacacsPlusProviderKeySet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 7),
    _CfprApAaaTacacsPlusProviderKeySet_Type()
)
cfprApAaaTacacsPlusProviderKeySet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderKeySet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderKeySet.setDescription("Cisco Firepower aaa:TacacsPlusProvider:keySet managed object property")
_CfprApAaaTacacsPlusProviderName_Type = SnmpAdminString
_CfprApAaaTacacsPlusProviderName_Object = MibTableColumn
cfprApAaaTacacsPlusProviderName = _CfprApAaaTacacsPlusProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 8),
    _CfprApAaaTacacsPlusProviderName_Type()
)
cfprApAaaTacacsPlusProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderName.setDescription("Cisco Firepower aaa:TacacsPlusProvider:name managed object property")
_CfprApAaaTacacsPlusProviderOrder_Type = Gauge32
_CfprApAaaTacacsPlusProviderOrder_Object = MibTableColumn
cfprApAaaTacacsPlusProviderOrder = _CfprApAaaTacacsPlusProviderOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 9),
    _CfprApAaaTacacsPlusProviderOrder_Type()
)
cfprApAaaTacacsPlusProviderOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderOrder.setDescription("Cisco Firepower aaa:TacacsPlusProvider:order managed object property")
_CfprApAaaTacacsPlusProviderPort_Type = Gauge32
_CfprApAaaTacacsPlusProviderPort_Object = MibTableColumn
cfprApAaaTacacsPlusProviderPort = _CfprApAaaTacacsPlusProviderPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 10),
    _CfprApAaaTacacsPlusProviderPort_Type()
)
cfprApAaaTacacsPlusProviderPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderPort.setDescription("Cisco Firepower aaa:TacacsPlusProvider:port managed object property")
_CfprApAaaTacacsPlusProviderRetries_Type = Gauge32
_CfprApAaaTacacsPlusProviderRetries_Object = MibTableColumn
cfprApAaaTacacsPlusProviderRetries = _CfprApAaaTacacsPlusProviderRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 11),
    _CfprApAaaTacacsPlusProviderRetries_Type()
)
cfprApAaaTacacsPlusProviderRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderRetries.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderRetries.setDescription("Cisco Firepower aaa:TacacsPlusProvider:retries managed object property")
_CfprApAaaTacacsPlusProviderTimeout_Type = Gauge32
_CfprApAaaTacacsPlusProviderTimeout_Object = MibTableColumn
cfprApAaaTacacsPlusProviderTimeout = _CfprApAaaTacacsPlusProviderTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 48, 1, 12),
    _CfprApAaaTacacsPlusProviderTimeout_Type()
)
cfprApAaaTacacsPlusProviderTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaTacacsPlusProviderTimeout.setDescription("Cisco Firepower aaa:TacacsPlusProvider:timeout managed object property")
_CfprApAaaUserTable_Object = MibTable
cfprApAaaUserTable = _CfprApAaaUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49)
)
if mibBuilder.loadTexts:
    cfprApAaaUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserTable.setDescription("Cisco Firepower aaa:User managed object table")
_CfprApAaaUserEntry_Object = MibTableRow
cfprApAaaUserEntry = _CfprApAaaUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1)
)
cfprApAaaUserEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEntry.setDescription("Entry for the cfprApAaaUserTable table.")
_CfprApAaaUserInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserInstanceId_Object = MibTableColumn
cfprApAaaUserInstanceId = _CfprApAaaUserInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 1),
    _CfprApAaaUserInstanceId_Type()
)
cfprApAaaUserInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserDn_Type = CfprApManagedObjectDn
_CfprApAaaUserDn_Object = MibTableColumn
cfprApAaaUserDn = _CfprApAaaUserDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 2),
    _CfprApAaaUserDn_Type()
)
cfprApAaaUserDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDn.setDescription("Cisco Firepower aaa:User:dn managed object property")
_CfprApAaaUserRn_Type = SnmpAdminString
_CfprApAaaUserRn_Object = MibTableColumn
cfprApAaaUserRn = _CfprApAaaUserRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 3),
    _CfprApAaaUserRn_Type()
)
cfprApAaaUserRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRn.setDescription("Cisco Firepower aaa:User:rn managed object property")
_CfprApAaaUserAccountStatus_Type = CfprApAaaAccountStatus
_CfprApAaaUserAccountStatus_Object = MibTableColumn
cfprApAaaUserAccountStatus = _CfprApAaaUserAccountStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 4),
    _CfprApAaaUserAccountStatus_Type()
)
cfprApAaaUserAccountStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserAccountStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserAccountStatus.setDescription("Cisco Firepower aaa:User:accountStatus managed object property")
_CfprApAaaUserClearPwdHistory_Type = CfprApAaaClear
_CfprApAaaUserClearPwdHistory_Object = MibTableColumn
cfprApAaaUserClearPwdHistory = _CfprApAaaUserClearPwdHistory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 5),
    _CfprApAaaUserClearPwdHistory_Type()
)
cfprApAaaUserClearPwdHistory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserClearPwdHistory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserClearPwdHistory.setDescription("Cisco Firepower aaa:User:clearPwdHistory managed object property")
_CfprApAaaUserConfigState_Type = CfprApAaaConfigState
_CfprApAaaUserConfigState_Object = MibTableColumn
cfprApAaaUserConfigState = _CfprApAaaUserConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 6),
    _CfprApAaaUserConfigState_Type()
)
cfprApAaaUserConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserConfigState.setDescription("Cisco Firepower aaa:User:configState managed object property")
_CfprApAaaUserConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaUserConfigStatusMessage_Object = MibTableColumn
cfprApAaaUserConfigStatusMessage = _CfprApAaaUserConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 7),
    _CfprApAaaUserConfigStatusMessage_Type()
)
cfprApAaaUserConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserConfigStatusMessage.setDescription("Cisco Firepower aaa:User:configStatusMessage managed object property")
_CfprApAaaUserDescr_Type = SnmpAdminString
_CfprApAaaUserDescr_Object = MibTableColumn
cfprApAaaUserDescr = _CfprApAaaUserDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 8),
    _CfprApAaaUserDescr_Type()
)
cfprApAaaUserDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDescr.setDescription("Cisco Firepower aaa:User:descr managed object property")
_CfprApAaaUserEmail_Type = SnmpAdminString
_CfprApAaaUserEmail_Object = MibTableColumn
cfprApAaaUserEmail = _CfprApAaaUserEmail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 9),
    _CfprApAaaUserEmail_Type()
)
cfprApAaaUserEmail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEmail.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEmail.setDescription("Cisco Firepower aaa:User:email managed object property")
_CfprApAaaUserEncPwd_Type = SnmpAdminString
_CfprApAaaUserEncPwd_Object = MibTableColumn
cfprApAaaUserEncPwd = _CfprApAaaUserEncPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 10),
    _CfprApAaaUserEncPwd_Type()
)
cfprApAaaUserEncPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEncPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEncPwd.setDescription("Cisco Firepower aaa:User:encPwd managed object property")
_CfprApAaaUserEncPwdSet_Type = TruthValue
_CfprApAaaUserEncPwdSet_Object = MibTableColumn
cfprApAaaUserEncPwdSet = _CfprApAaaUserEncPwdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 11),
    _CfprApAaaUserEncPwdSet_Type()
)
cfprApAaaUserEncPwdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEncPwdSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEncPwdSet.setDescription("Cisco Firepower aaa:User:encPwdSet managed object property")
_CfprApAaaUserExpiration_Type = DateAndTime
_CfprApAaaUserExpiration_Object = MibTableColumn
cfprApAaaUserExpiration = _CfprApAaaUserExpiration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 12),
    _CfprApAaaUserExpiration_Type()
)
cfprApAaaUserExpiration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserExpiration.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserExpiration.setDescription("Cisco Firepower aaa:User:expiration managed object property")
_CfprApAaaUserExpires_Type = TruthValue
_CfprApAaaUserExpires_Object = MibTableColumn
cfprApAaaUserExpires = _CfprApAaaUserExpires_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 13),
    _CfprApAaaUserExpires_Type()
)
cfprApAaaUserExpires.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserExpires.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserExpires.setDescription("Cisco Firepower aaa:User:expires managed object property")
_CfprApAaaUserFirstName_Type = SnmpAdminString
_CfprApAaaUserFirstName_Object = MibTableColumn
cfprApAaaUserFirstName = _CfprApAaaUserFirstName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 14),
    _CfprApAaaUserFirstName_Type()
)
cfprApAaaUserFirstName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserFirstName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserFirstName.setDescription("Cisco Firepower aaa:User:firstName managed object property")
_CfprApAaaUserLastName_Type = SnmpAdminString
_CfprApAaaUserLastName_Object = MibTableColumn
cfprApAaaUserLastName = _CfprApAaaUserLastName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 15),
    _CfprApAaaUserLastName_Type()
)
cfprApAaaUserLastName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserLastName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLastName.setDescription("Cisco Firepower aaa:User:lastName managed object property")
_CfprApAaaUserName_Type = SnmpAdminString
_CfprApAaaUserName_Object = MibTableColumn
cfprApAaaUserName = _CfprApAaaUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 16),
    _CfprApAaaUserName_Type()
)
cfprApAaaUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserName.setDescription("Cisco Firepower aaa:User:name managed object property")
_CfprApAaaUserPhone_Type = SnmpAdminString
_CfprApAaaUserPhone_Object = MibTableColumn
cfprApAaaUserPhone = _CfprApAaaUserPhone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 17),
    _CfprApAaaUserPhone_Type()
)
cfprApAaaUserPhone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserPhone.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserPhone.setDescription("Cisco Firepower aaa:User:phone managed object property")
_CfprApAaaUserPriv_Type = CfprApAaaAccess
_CfprApAaaUserPriv_Object = MibTableColumn
cfprApAaaUserPriv = _CfprApAaaUserPriv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 18),
    _CfprApAaaUserPriv_Type()
)
cfprApAaaUserPriv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserPriv.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserPriv.setDescription("Cisco Firepower aaa:User:priv managed object property")
_CfprApAaaUserPwd_Type = SnmpAdminString
_CfprApAaaUserPwd_Object = MibTableColumn
cfprApAaaUserPwd = _CfprApAaaUserPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 19),
    _CfprApAaaUserPwd_Type()
)
cfprApAaaUserPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserPwd.setDescription("Cisco Firepower aaa:User:pwd managed object property")
_CfprApAaaUserPwdSet_Type = TruthValue
_CfprApAaaUserPwdSet_Object = MibTableColumn
cfprApAaaUserPwdSet = _CfprApAaaUserPwdSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 49, 1, 21),
    _CfprApAaaUserPwdSet_Type()
)
cfprApAaaUserPwdSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserPwdSet.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserPwdSet.setDescription("Cisco Firepower aaa:User:pwdSet managed object property")
_CfprApAaaUserDataTable_Object = MibTable
cfprApAaaUserDataTable = _CfprApAaaUserDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50)
)
if mibBuilder.loadTexts:
    cfprApAaaUserDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataTable.setDescription("Cisco Firepower aaa:UserData managed object table")
_CfprApAaaUserDataEntry_Object = MibTableRow
cfprApAaaUserDataEntry = _CfprApAaaUserDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1)
)
cfprApAaaUserDataEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserDataInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataEntry.setDescription("Entry for the cfprApAaaUserDataTable table.")
_CfprApAaaUserDataInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserDataInstanceId_Object = MibTableColumn
cfprApAaaUserDataInstanceId = _CfprApAaaUserDataInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 1),
    _CfprApAaaUserDataInstanceId_Type()
)
cfprApAaaUserDataInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserDataInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserDataDn_Type = CfprApManagedObjectDn
_CfprApAaaUserDataDn_Object = MibTableColumn
cfprApAaaUserDataDn = _CfprApAaaUserDataDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 2),
    _CfprApAaaUserDataDn_Type()
)
cfprApAaaUserDataDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataDn.setDescription("Cisco Firepower aaa:UserData:dn managed object property")
_CfprApAaaUserDataRn_Type = SnmpAdminString
_CfprApAaaUserDataRn_Object = MibTableColumn
cfprApAaaUserDataRn = _CfprApAaaUserDataRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 3),
    _CfprApAaaUserDataRn_Type()
)
cfprApAaaUserDataRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataRn.setDescription("Cisco Firepower aaa:UserData:rn managed object property")
_CfprApAaaUserDataDescr_Type = SnmpAdminString
_CfprApAaaUserDataDescr_Object = MibTableColumn
cfprApAaaUserDataDescr = _CfprApAaaUserDataDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 4),
    _CfprApAaaUserDataDescr_Type()
)
cfprApAaaUserDataDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataDescr.setDescription("Cisco Firepower aaa:UserData:descr managed object property")
_CfprApAaaUserDataIntId_Type = SnmpAdminString
_CfprApAaaUserDataIntId_Object = MibTableColumn
cfprApAaaUserDataIntId = _CfprApAaaUserDataIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 5),
    _CfprApAaaUserDataIntId_Type()
)
cfprApAaaUserDataIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataIntId.setDescription("Cisco Firepower aaa:UserData:intId managed object property")
_CfprApAaaUserDataName_Type = SnmpAdminString
_CfprApAaaUserDataName_Object = MibTableColumn
cfprApAaaUserDataName = _CfprApAaaUserDataName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 6),
    _CfprApAaaUserDataName_Type()
)
cfprApAaaUserDataName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataName.setDescription("Cisco Firepower aaa:UserData:name managed object property")
_CfprApAaaUserDataPolicyLevel_Type = Gauge32
_CfprApAaaUserDataPolicyLevel_Object = MibTableColumn
cfprApAaaUserDataPolicyLevel = _CfprApAaaUserDataPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 7),
    _CfprApAaaUserDataPolicyLevel_Type()
)
cfprApAaaUserDataPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPolicyLevel.setDescription("Cisco Firepower aaa:UserData:policyLevel managed object property")
_CfprApAaaUserDataPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaUserDataPolicyOwner_Object = MibTableColumn
cfprApAaaUserDataPolicyOwner = _CfprApAaaUserDataPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 8),
    _CfprApAaaUserDataPolicyOwner_Type()
)
cfprApAaaUserDataPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPolicyOwner.setDescription("Cisco Firepower aaa:UserData:policyOwner managed object property")
_CfprApAaaUserDataPwdChangeCount_Type = Gauge32
_CfprApAaaUserDataPwdChangeCount_Object = MibTableColumn
cfprApAaaUserDataPwdChangeCount = _CfprApAaaUserDataPwdChangeCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 9),
    _CfprApAaaUserDataPwdChangeCount_Type()
)
cfprApAaaUserDataPwdChangeCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdChangeCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdChangeCount.setDescription("Cisco Firepower aaa:UserData:pwdChangeCount managed object property")
_CfprApAaaUserDataPwdChangeIntervalBegin_Type = DateAndTime
_CfprApAaaUserDataPwdChangeIntervalBegin_Object = MibTableColumn
cfprApAaaUserDataPwdChangeIntervalBegin = _CfprApAaaUserDataPwdChangeIntervalBegin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 10),
    _CfprApAaaUserDataPwdChangeIntervalBegin_Type()
)
cfprApAaaUserDataPwdChangeIntervalBegin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdChangeIntervalBegin.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdChangeIntervalBegin.setDescription("Cisco Firepower aaa:UserData:pwdChangeIntervalBegin managed object property")
_CfprApAaaUserDataPwdChangedDate_Type = DateAndTime
_CfprApAaaUserDataPwdChangedDate_Object = MibTableColumn
cfprApAaaUserDataPwdChangedDate = _CfprApAaaUserDataPwdChangedDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 11),
    _CfprApAaaUserDataPwdChangedDate_Type()
)
cfprApAaaUserDataPwdChangedDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdChangedDate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdChangedDate.setDescription("Cisco Firepower aaa:UserData:pwdChangedDate managed object property")
_CfprApAaaUserDataPwdHistory_Type = SnmpAdminString
_CfprApAaaUserDataPwdHistory_Object = MibTableColumn
cfprApAaaUserDataPwdHistory = _CfprApAaaUserDataPwdHistory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 50, 1, 12),
    _CfprApAaaUserDataPwdHistory_Type()
)
cfprApAaaUserDataPwdHistory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdHistory.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserDataPwdHistory.setDescription("Cisco Firepower aaa:UserData:pwdHistory managed object property")
_CfprApAaaUserEpTable_Object = MibTable
cfprApAaaUserEpTable = _CfprApAaaUserEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51)
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpTable.setDescription("Cisco Firepower aaa:UserEp managed object table")
_CfprApAaaUserEpEntry_Object = MibTableRow
cfprApAaaUserEpEntry = _CfprApAaaUserEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1)
)
cfprApAaaUserEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpEntry.setDescription("Entry for the cfprApAaaUserEpTable table.")
_CfprApAaaUserEpInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserEpInstanceId_Object = MibTableColumn
cfprApAaaUserEpInstanceId = _CfprApAaaUserEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 1),
    _CfprApAaaUserEpInstanceId_Type()
)
cfprApAaaUserEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserEpDn_Type = CfprApManagedObjectDn
_CfprApAaaUserEpDn_Object = MibTableColumn
cfprApAaaUserEpDn = _CfprApAaaUserEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 2),
    _CfprApAaaUserEpDn_Type()
)
cfprApAaaUserEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpDn.setDescription("Cisco Firepower aaa:UserEp:dn managed object property")
_CfprApAaaUserEpRn_Type = SnmpAdminString
_CfprApAaaUserEpRn_Object = MibTableColumn
cfprApAaaUserEpRn = _CfprApAaaUserEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 3),
    _CfprApAaaUserEpRn_Type()
)
cfprApAaaUserEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpRn.setDescription("Cisco Firepower aaa:UserEp:rn managed object property")
_CfprApAaaUserEpDescr_Type = SnmpAdminString
_CfprApAaaUserEpDescr_Object = MibTableColumn
cfprApAaaUserEpDescr = _CfprApAaaUserEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 4),
    _CfprApAaaUserEpDescr_Type()
)
cfprApAaaUserEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpDescr.setDescription("Cisco Firepower aaa:UserEp:descr managed object property")
_CfprApAaaUserEpFsmDescr_Type = SnmpAdminString
_CfprApAaaUserEpFsmDescr_Object = MibTableColumn
cfprApAaaUserEpFsmDescr = _CfprApAaaUserEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 5),
    _CfprApAaaUserEpFsmDescr_Type()
)
cfprApAaaUserEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmDescr.setDescription("Cisco Firepower aaa:UserEp:fsmDescr managed object property")
_CfprApAaaUserEpFsmPrev_Type = SnmpAdminString
_CfprApAaaUserEpFsmPrev_Object = MibTableColumn
cfprApAaaUserEpFsmPrev = _CfprApAaaUserEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 6),
    _CfprApAaaUserEpFsmPrev_Type()
)
cfprApAaaUserEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmPrev.setDescription("Cisco Firepower aaa:UserEp:fsmPrev managed object property")
_CfprApAaaUserEpFsmProgr_Type = Gauge32
_CfprApAaaUserEpFsmProgr_Object = MibTableColumn
cfprApAaaUserEpFsmProgr = _CfprApAaaUserEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 7),
    _CfprApAaaUserEpFsmProgr_Type()
)
cfprApAaaUserEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmProgr.setDescription("Cisco Firepower aaa:UserEp:fsmProgr managed object property")
_CfprApAaaUserEpFsmRmtInvErrCode_Type = Gauge32
_CfprApAaaUserEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApAaaUserEpFsmRmtInvErrCode = _CfprApAaaUserEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 8),
    _CfprApAaaUserEpFsmRmtInvErrCode_Type()
)
cfprApAaaUserEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtInvErrCode.setDescription("Cisco Firepower aaa:UserEp:fsmRmtInvErrCode managed object property")
_CfprApAaaUserEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApAaaUserEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApAaaUserEpFsmRmtInvErrDescr = _CfprApAaaUserEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 9),
    _CfprApAaaUserEpFsmRmtInvErrDescr_Type()
)
cfprApAaaUserEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtInvErrDescr.setDescription("Cisco Firepower aaa:UserEp:fsmRmtInvErrDescr managed object property")
_CfprApAaaUserEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaUserEpFsmRmtInvRslt_Object = MibTableColumn
cfprApAaaUserEpFsmRmtInvRslt = _CfprApAaaUserEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 10),
    _CfprApAaaUserEpFsmRmtInvRslt_Type()
)
cfprApAaaUserEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtInvRslt.setDescription("Cisco Firepower aaa:UserEp:fsmRmtInvRslt managed object property")
_CfprApAaaUserEpFsmStageDescr_Type = SnmpAdminString
_CfprApAaaUserEpFsmStageDescr_Object = MibTableColumn
cfprApAaaUserEpFsmStageDescr = _CfprApAaaUserEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 11),
    _CfprApAaaUserEpFsmStageDescr_Type()
)
cfprApAaaUserEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageDescr.setDescription("Cisco Firepower aaa:UserEp:fsmStageDescr managed object property")
_CfprApAaaUserEpFsmStamp_Type = DateAndTime
_CfprApAaaUserEpFsmStamp_Object = MibTableColumn
cfprApAaaUserEpFsmStamp = _CfprApAaaUserEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 12),
    _CfprApAaaUserEpFsmStamp_Type()
)
cfprApAaaUserEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStamp.setDescription("Cisco Firepower aaa:UserEp:fsmStamp managed object property")
_CfprApAaaUserEpFsmStatus_Type = SnmpAdminString
_CfprApAaaUserEpFsmStatus_Object = MibTableColumn
cfprApAaaUserEpFsmStatus = _CfprApAaaUserEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 13),
    _CfprApAaaUserEpFsmStatus_Type()
)
cfprApAaaUserEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStatus.setDescription("Cisco Firepower aaa:UserEp:fsmStatus managed object property")
_CfprApAaaUserEpFsmTry_Type = Gauge32
_CfprApAaaUserEpFsmTry_Object = MibTableColumn
cfprApAaaUserEpFsmTry = _CfprApAaaUserEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 14),
    _CfprApAaaUserEpFsmTry_Type()
)
cfprApAaaUserEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTry.setDescription("Cisco Firepower aaa:UserEp:fsmTry managed object property")
_CfprApAaaUserEpIntId_Type = SnmpAdminString
_CfprApAaaUserEpIntId_Object = MibTableColumn
cfprApAaaUserEpIntId = _CfprApAaaUserEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 15),
    _CfprApAaaUserEpIntId_Type()
)
cfprApAaaUserEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpIntId.setDescription("Cisco Firepower aaa:UserEp:intId managed object property")
_CfprApAaaUserEpMaxLoginAttempts_Type = Gauge32
_CfprApAaaUserEpMaxLoginAttempts_Object = MibTableColumn
cfprApAaaUserEpMaxLoginAttempts = _CfprApAaaUserEpMaxLoginAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 16),
    _CfprApAaaUserEpMaxLoginAttempts_Type()
)
cfprApAaaUserEpMaxLoginAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpMaxLoginAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpMaxLoginAttempts.setDescription("Cisco Firepower aaa:UserEp:maxLoginAttempts managed object property")
_CfprApAaaUserEpMinPwdLength_Type = Gauge32
_CfprApAaaUserEpMinPwdLength_Object = MibTableColumn
cfprApAaaUserEpMinPwdLength = _CfprApAaaUserEpMinPwdLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 17),
    _CfprApAaaUserEpMinPwdLength_Type()
)
cfprApAaaUserEpMinPwdLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpMinPwdLength.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpMinPwdLength.setDescription("Cisco Firepower aaa:UserEp:minPwdLength managed object property")
_CfprApAaaUserEpName_Type = SnmpAdminString
_CfprApAaaUserEpName_Object = MibTableColumn
cfprApAaaUserEpName = _CfprApAaaUserEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 18),
    _CfprApAaaUserEpName_Type()
)
cfprApAaaUserEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpName.setDescription("Cisco Firepower aaa:UserEp:name managed object property")
_CfprApAaaUserEpPolicyLevel_Type = Gauge32
_CfprApAaaUserEpPolicyLevel_Object = MibTableColumn
cfprApAaaUserEpPolicyLevel = _CfprApAaaUserEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 19),
    _CfprApAaaUserEpPolicyLevel_Type()
)
cfprApAaaUserEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpPolicyLevel.setDescription("Cisco Firepower aaa:UserEp:policyLevel managed object property")
_CfprApAaaUserEpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaUserEpPolicyOwner_Object = MibTableColumn
cfprApAaaUserEpPolicyOwner = _CfprApAaaUserEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 20),
    _CfprApAaaUserEpPolicyOwner_Type()
)
cfprApAaaUserEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpPolicyOwner.setDescription("Cisco Firepower aaa:UserEp:policyOwner managed object property")
_CfprApAaaUserEpPwdStrengthCheck_Type = TruthValue
_CfprApAaaUserEpPwdStrengthCheck_Object = MibTableColumn
cfprApAaaUserEpPwdStrengthCheck = _CfprApAaaUserEpPwdStrengthCheck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 21),
    _CfprApAaaUserEpPwdStrengthCheck_Type()
)
cfprApAaaUserEpPwdStrengthCheck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpPwdStrengthCheck.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpPwdStrengthCheck.setDescription("Cisco Firepower aaa:UserEp:pwdStrengthCheck managed object property")
_CfprApAaaUserEpUserAccountUnlockTime_Type = Gauge32
_CfprApAaaUserEpUserAccountUnlockTime_Object = MibTableColumn
cfprApAaaUserEpUserAccountUnlockTime = _CfprApAaaUserEpUserAccountUnlockTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 51, 1, 22),
    _CfprApAaaUserEpUserAccountUnlockTime_Type()
)
cfprApAaaUserEpUserAccountUnlockTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpUserAccountUnlockTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpUserAccountUnlockTime.setDescription("Cisco Firepower aaa:UserEp:userAccountUnlockTime managed object property")
_CfprApAaaUserEpFsmTable_Object = MibTable
cfprApAaaUserEpFsmTable = _CfprApAaaUserEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52)
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTable.setDescription("Cisco Firepower aaa:UserEpFsm managed object table")
_CfprApAaaUserEpFsmEntry_Object = MibTableRow
cfprApAaaUserEpFsmEntry = _CfprApAaaUserEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1)
)
cfprApAaaUserEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmEntry.setDescription("Entry for the cfprApAaaUserEpFsmTable table.")
_CfprApAaaUserEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserEpFsmInstanceId_Object = MibTableColumn
cfprApAaaUserEpFsmInstanceId = _CfprApAaaUserEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 1),
    _CfprApAaaUserEpFsmInstanceId_Type()
)
cfprApAaaUserEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserEpFsmDn_Type = CfprApManagedObjectDn
_CfprApAaaUserEpFsmDn_Object = MibTableColumn
cfprApAaaUserEpFsmDn = _CfprApAaaUserEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 2),
    _CfprApAaaUserEpFsmDn_Type()
)
cfprApAaaUserEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmDn.setDescription("Cisco Firepower aaa:UserEpFsm:dn managed object property")
_CfprApAaaUserEpFsmRn_Type = SnmpAdminString
_CfprApAaaUserEpFsmRn_Object = MibTableColumn
cfprApAaaUserEpFsmRn = _CfprApAaaUserEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 3),
    _CfprApAaaUserEpFsmRn_Type()
)
cfprApAaaUserEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRn.setDescription("Cisco Firepower aaa:UserEpFsm:rn managed object property")
_CfprApAaaUserEpFsmCompletionTime_Type = DateAndTime
_CfprApAaaUserEpFsmCompletionTime_Object = MibTableColumn
cfprApAaaUserEpFsmCompletionTime = _CfprApAaaUserEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 4),
    _CfprApAaaUserEpFsmCompletionTime_Type()
)
cfprApAaaUserEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmCompletionTime.setDescription("Cisco Firepower aaa:UserEpFsm:completionTime managed object property")
_CfprApAaaUserEpFsmCurrentFsm_Type = CfprApAaaUserEpFsmCurrentFsm
_CfprApAaaUserEpFsmCurrentFsm_Object = MibTableColumn
cfprApAaaUserEpFsmCurrentFsm = _CfprApAaaUserEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 5),
    _CfprApAaaUserEpFsmCurrentFsm_Type()
)
cfprApAaaUserEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmCurrentFsm.setDescription("Cisco Firepower aaa:UserEpFsm:currentFsm managed object property")
_CfprApAaaUserEpFsmDescrData_Type = SnmpAdminString
_CfprApAaaUserEpFsmDescrData_Object = MibTableColumn
cfprApAaaUserEpFsmDescrData = _CfprApAaaUserEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 6),
    _CfprApAaaUserEpFsmDescrData_Type()
)
cfprApAaaUserEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmDescrData.setDescription("Cisco Firepower aaa:UserEpFsm:descr managed object property")
_CfprApAaaUserEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaUserEpFsmFsmStatus_Object = MibTableColumn
cfprApAaaUserEpFsmFsmStatus = _CfprApAaaUserEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 7),
    _CfprApAaaUserEpFsmFsmStatus_Type()
)
cfprApAaaUserEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmFsmStatus.setDescription("Cisco Firepower aaa:UserEpFsm:fsmStatus managed object property")
_CfprApAaaUserEpFsmProgress_Type = Gauge32
_CfprApAaaUserEpFsmProgress_Object = MibTableColumn
cfprApAaaUserEpFsmProgress = _CfprApAaaUserEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 8),
    _CfprApAaaUserEpFsmProgress_Type()
)
cfprApAaaUserEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmProgress.setDescription("Cisco Firepower aaa:UserEpFsm:progress managed object property")
_CfprApAaaUserEpFsmRmtErrCode_Type = Gauge32
_CfprApAaaUserEpFsmRmtErrCode_Object = MibTableColumn
cfprApAaaUserEpFsmRmtErrCode = _CfprApAaaUserEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 9),
    _CfprApAaaUserEpFsmRmtErrCode_Type()
)
cfprApAaaUserEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtErrCode.setDescription("Cisco Firepower aaa:UserEpFsm:rmtErrCode managed object property")
_CfprApAaaUserEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApAaaUserEpFsmRmtErrDescr_Object = MibTableColumn
cfprApAaaUserEpFsmRmtErrDescr = _CfprApAaaUserEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 10),
    _CfprApAaaUserEpFsmRmtErrDescr_Type()
)
cfprApAaaUserEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtErrDescr.setDescription("Cisco Firepower aaa:UserEpFsm:rmtErrDescr managed object property")
_CfprApAaaUserEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApAaaUserEpFsmRmtRslt_Object = MibTableColumn
cfprApAaaUserEpFsmRmtRslt = _CfprApAaaUserEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 52, 1, 11),
    _CfprApAaaUserEpFsmRmtRslt_Type()
)
cfprApAaaUserEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmRmtRslt.setDescription("Cisco Firepower aaa:UserEpFsm:rmtRslt managed object property")
_CfprApAaaUserEpFsmStageTable_Object = MibTable
cfprApAaaUserEpFsmStageTable = _CfprApAaaUserEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53)
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageTable.setDescription("Cisco Firepower aaa:UserEpFsmStage managed object table")
_CfprApAaaUserEpFsmStageEntry_Object = MibTableRow
cfprApAaaUserEpFsmStageEntry = _CfprApAaaUserEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1)
)
cfprApAaaUserEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageEntry.setDescription("Entry for the cfprApAaaUserEpFsmStageTable table.")
_CfprApAaaUserEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserEpFsmStageInstanceId_Object = MibTableColumn
cfprApAaaUserEpFsmStageInstanceId = _CfprApAaaUserEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 1),
    _CfprApAaaUserEpFsmStageInstanceId_Type()
)
cfprApAaaUserEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApAaaUserEpFsmStageDn_Object = MibTableColumn
cfprApAaaUserEpFsmStageDn = _CfprApAaaUserEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 2),
    _CfprApAaaUserEpFsmStageDn_Type()
)
cfprApAaaUserEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageDn.setDescription("Cisco Firepower aaa:UserEpFsmStage:dn managed object property")
_CfprApAaaUserEpFsmStageRn_Type = SnmpAdminString
_CfprApAaaUserEpFsmStageRn_Object = MibTableColumn
cfprApAaaUserEpFsmStageRn = _CfprApAaaUserEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 3),
    _CfprApAaaUserEpFsmStageRn_Type()
)
cfprApAaaUserEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageRn.setDescription("Cisco Firepower aaa:UserEpFsmStage:rn managed object property")
_CfprApAaaUserEpFsmStageDescrData_Type = SnmpAdminString
_CfprApAaaUserEpFsmStageDescrData_Object = MibTableColumn
cfprApAaaUserEpFsmStageDescrData = _CfprApAaaUserEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 4),
    _CfprApAaaUserEpFsmStageDescrData_Type()
)
cfprApAaaUserEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageDescrData.setDescription("Cisco Firepower aaa:UserEpFsmStage:descr managed object property")
_CfprApAaaUserEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApAaaUserEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApAaaUserEpFsmStageLastUpdateTime = _CfprApAaaUserEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 5),
    _CfprApAaaUserEpFsmStageLastUpdateTime_Type()
)
cfprApAaaUserEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageLastUpdateTime.setDescription("Cisco Firepower aaa:UserEpFsmStage:lastUpdateTime managed object property")
_CfprApAaaUserEpFsmStageName_Type = CfprApAaaUserEpFsmStageName
_CfprApAaaUserEpFsmStageName_Object = MibTableColumn
cfprApAaaUserEpFsmStageName = _CfprApAaaUserEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 6),
    _CfprApAaaUserEpFsmStageName_Type()
)
cfprApAaaUserEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageName.setDescription("Cisco Firepower aaa:UserEpFsmStage:name managed object property")
_CfprApAaaUserEpFsmStageOrder_Type = Gauge32
_CfprApAaaUserEpFsmStageOrder_Object = MibTableColumn
cfprApAaaUserEpFsmStageOrder = _CfprApAaaUserEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 7),
    _CfprApAaaUserEpFsmStageOrder_Type()
)
cfprApAaaUserEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageOrder.setDescription("Cisco Firepower aaa:UserEpFsmStage:order managed object property")
_CfprApAaaUserEpFsmStageRetry_Type = Gauge32
_CfprApAaaUserEpFsmStageRetry_Object = MibTableColumn
cfprApAaaUserEpFsmStageRetry = _CfprApAaaUserEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 8),
    _CfprApAaaUserEpFsmStageRetry_Type()
)
cfprApAaaUserEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageRetry.setDescription("Cisco Firepower aaa:UserEpFsmStage:retry managed object property")
_CfprApAaaUserEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApAaaUserEpFsmStageStageStatus_Object = MibTableColumn
cfprApAaaUserEpFsmStageStageStatus = _CfprApAaaUserEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 53, 1, 9),
    _CfprApAaaUserEpFsmStageStageStatus_Type()
)
cfprApAaaUserEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmStageStageStatus.setDescription("Cisco Firepower aaa:UserEpFsmStage:stageStatus managed object property")
_CfprApAaaUserEpFsmTaskTable_Object = MibTable
cfprApAaaUserEpFsmTaskTable = _CfprApAaaUserEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54)
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskTable.setDescription("Cisco Firepower aaa:UserEpFsmTask managed object table")
_CfprApAaaUserEpFsmTaskEntry_Object = MibTableRow
cfprApAaaUserEpFsmTaskEntry = _CfprApAaaUserEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1)
)
cfprApAaaUserEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskEntry.setDescription("Entry for the cfprApAaaUserEpFsmTaskTable table.")
_CfprApAaaUserEpFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserEpFsmTaskInstanceId_Object = MibTableColumn
cfprApAaaUserEpFsmTaskInstanceId = _CfprApAaaUserEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1, 1),
    _CfprApAaaUserEpFsmTaskInstanceId_Type()
)
cfprApAaaUserEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserEpFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApAaaUserEpFsmTaskDn_Object = MibTableColumn
cfprApAaaUserEpFsmTaskDn = _CfprApAaaUserEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1, 2),
    _CfprApAaaUserEpFsmTaskDn_Type()
)
cfprApAaaUserEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskDn.setDescription("Cisco Firepower aaa:UserEpFsmTask:dn managed object property")
_CfprApAaaUserEpFsmTaskRn_Type = SnmpAdminString
_CfprApAaaUserEpFsmTaskRn_Object = MibTableColumn
cfprApAaaUserEpFsmTaskRn = _CfprApAaaUserEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1, 3),
    _CfprApAaaUserEpFsmTaskRn_Type()
)
cfprApAaaUserEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskRn.setDescription("Cisco Firepower aaa:UserEpFsmTask:rn managed object property")
_CfprApAaaUserEpFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApAaaUserEpFsmTaskCompletion_Object = MibTableColumn
cfprApAaaUserEpFsmTaskCompletion = _CfprApAaaUserEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1, 4),
    _CfprApAaaUserEpFsmTaskCompletion_Type()
)
cfprApAaaUserEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskCompletion.setDescription("Cisco Firepower aaa:UserEpFsmTask:completion managed object property")
_CfprApAaaUserEpFsmTaskFlags_Type = CfprApFsmFlags
_CfprApAaaUserEpFsmTaskFlags_Object = MibTableColumn
cfprApAaaUserEpFsmTaskFlags = _CfprApAaaUserEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1, 5),
    _CfprApAaaUserEpFsmTaskFlags_Type()
)
cfprApAaaUserEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskFlags.setDescription("Cisco Firepower aaa:UserEpFsmTask:flags managed object property")
_CfprApAaaUserEpFsmTaskItem_Type = CfprApAaaUserEpFsmTaskItem
_CfprApAaaUserEpFsmTaskItem_Object = MibTableColumn
cfprApAaaUserEpFsmTaskItem = _CfprApAaaUserEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1, 6),
    _CfprApAaaUserEpFsmTaskItem_Type()
)
cfprApAaaUserEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskItem.setDescription("Cisco Firepower aaa:UserEpFsmTask:item managed object property")
_CfprApAaaUserEpFsmTaskSeqId_Type = Gauge32
_CfprApAaaUserEpFsmTaskSeqId_Object = MibTableColumn
cfprApAaaUserEpFsmTaskSeqId = _CfprApAaaUserEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 54, 1, 7),
    _CfprApAaaUserEpFsmTaskSeqId_Type()
)
cfprApAaaUserEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserEpFsmTaskSeqId.setDescription("Cisco Firepower aaa:UserEpFsmTask:seqId managed object property")
_CfprApAaaUserLocaleTable_Object = MibTable
cfprApAaaUserLocaleTable = _CfprApAaaUserLocaleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55)
)
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleTable.setDescription("Cisco Firepower aaa:UserLocale managed object table")
_CfprApAaaUserLocaleEntry_Object = MibTableRow
cfprApAaaUserLocaleEntry = _CfprApAaaUserLocaleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1)
)
cfprApAaaUserLocaleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserLocaleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleEntry.setDescription("Entry for the cfprApAaaUserLocaleTable table.")
_CfprApAaaUserLocaleInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserLocaleInstanceId_Object = MibTableColumn
cfprApAaaUserLocaleInstanceId = _CfprApAaaUserLocaleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1, 1),
    _CfprApAaaUserLocaleInstanceId_Type()
)
cfprApAaaUserLocaleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserLocaleDn_Type = CfprApManagedObjectDn
_CfprApAaaUserLocaleDn_Object = MibTableColumn
cfprApAaaUserLocaleDn = _CfprApAaaUserLocaleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1, 2),
    _CfprApAaaUserLocaleDn_Type()
)
cfprApAaaUserLocaleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleDn.setDescription("Cisco Firepower aaa:UserLocale:dn managed object property")
_CfprApAaaUserLocaleRn_Type = SnmpAdminString
_CfprApAaaUserLocaleRn_Object = MibTableColumn
cfprApAaaUserLocaleRn = _CfprApAaaUserLocaleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1, 3),
    _CfprApAaaUserLocaleRn_Type()
)
cfprApAaaUserLocaleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleRn.setDescription("Cisco Firepower aaa:UserLocale:rn managed object property")
_CfprApAaaUserLocaleConfigState_Type = CfprApAaaConfigState
_CfprApAaaUserLocaleConfigState_Object = MibTableColumn
cfprApAaaUserLocaleConfigState = _CfprApAaaUserLocaleConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1, 4),
    _CfprApAaaUserLocaleConfigState_Type()
)
cfprApAaaUserLocaleConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleConfigState.setDescription("Cisco Firepower aaa:UserLocale:configState managed object property")
_CfprApAaaUserLocaleConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaUserLocaleConfigStatusMessage_Object = MibTableColumn
cfprApAaaUserLocaleConfigStatusMessage = _CfprApAaaUserLocaleConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1, 5),
    _CfprApAaaUserLocaleConfigStatusMessage_Type()
)
cfprApAaaUserLocaleConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleConfigStatusMessage.setDescription("Cisco Firepower aaa:UserLocale:configStatusMessage managed object property")
_CfprApAaaUserLocaleDescr_Type = SnmpAdminString
_CfprApAaaUserLocaleDescr_Object = MibTableColumn
cfprApAaaUserLocaleDescr = _CfprApAaaUserLocaleDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1, 6),
    _CfprApAaaUserLocaleDescr_Type()
)
cfprApAaaUserLocaleDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleDescr.setDescription("Cisco Firepower aaa:UserLocale:descr managed object property")
_CfprApAaaUserLocaleName_Type = SnmpAdminString
_CfprApAaaUserLocaleName_Object = MibTableColumn
cfprApAaaUserLocaleName = _CfprApAaaUserLocaleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 55, 1, 7),
    _CfprApAaaUserLocaleName_Type()
)
cfprApAaaUserLocaleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserLocaleName.setDescription("Cisco Firepower aaa:UserLocale:name managed object property")
_CfprApAaaUserRoleTable_Object = MibTable
cfprApAaaUserRoleTable = _CfprApAaaUserRoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56)
)
if mibBuilder.loadTexts:
    cfprApAaaUserRoleTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleTable.setDescription("Cisco Firepower aaa:UserRole managed object table")
_CfprApAaaUserRoleEntry_Object = MibTableRow
cfprApAaaUserRoleEntry = _CfprApAaaUserRoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1)
)
cfprApAaaUserRoleEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaUserRoleInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaUserRoleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleEntry.setDescription("Entry for the cfprApAaaUserRoleTable table.")
_CfprApAaaUserRoleInstanceId_Type = CfprApManagedObjectId
_CfprApAaaUserRoleInstanceId_Object = MibTableColumn
cfprApAaaUserRoleInstanceId = _CfprApAaaUserRoleInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1, 1),
    _CfprApAaaUserRoleInstanceId_Type()
)
cfprApAaaUserRoleInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaUserRoleDn_Type = CfprApManagedObjectDn
_CfprApAaaUserRoleDn_Object = MibTableColumn
cfprApAaaUserRoleDn = _CfprApAaaUserRoleDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1, 2),
    _CfprApAaaUserRoleDn_Type()
)
cfprApAaaUserRoleDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleDn.setDescription("Cisco Firepower aaa:UserRole:dn managed object property")
_CfprApAaaUserRoleRn_Type = SnmpAdminString
_CfprApAaaUserRoleRn_Object = MibTableColumn
cfprApAaaUserRoleRn = _CfprApAaaUserRoleRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1, 3),
    _CfprApAaaUserRoleRn_Type()
)
cfprApAaaUserRoleRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleRn.setDescription("Cisco Firepower aaa:UserRole:rn managed object property")
_CfprApAaaUserRoleConfigState_Type = CfprApAaaConfigState
_CfprApAaaUserRoleConfigState_Object = MibTableColumn
cfprApAaaUserRoleConfigState = _CfprApAaaUserRoleConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1, 4),
    _CfprApAaaUserRoleConfigState_Type()
)
cfprApAaaUserRoleConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleConfigState.setDescription("Cisco Firepower aaa:UserRole:configState managed object property")
_CfprApAaaUserRoleConfigStatusMessage_Type = SnmpAdminString
_CfprApAaaUserRoleConfigStatusMessage_Object = MibTableColumn
cfprApAaaUserRoleConfigStatusMessage = _CfprApAaaUserRoleConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1, 5),
    _CfprApAaaUserRoleConfigStatusMessage_Type()
)
cfprApAaaUserRoleConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleConfigStatusMessage.setDescription("Cisco Firepower aaa:UserRole:configStatusMessage managed object property")
_CfprApAaaUserRoleDescr_Type = SnmpAdminString
_CfprApAaaUserRoleDescr_Object = MibTableColumn
cfprApAaaUserRoleDescr = _CfprApAaaUserRoleDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1, 6),
    _CfprApAaaUserRoleDescr_Type()
)
cfprApAaaUserRoleDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleDescr.setDescription("Cisco Firepower aaa:UserRole:descr managed object property")
_CfprApAaaUserRoleName_Type = SnmpAdminString
_CfprApAaaUserRoleName_Object = MibTableColumn
cfprApAaaUserRoleName = _CfprApAaaUserRoleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 56, 1, 7),
    _CfprApAaaUserRoleName_Type()
)
cfprApAaaUserRoleName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaUserRoleName.setDescription("Cisco Firepower aaa:UserRole:name managed object property")
_CfprApAaaWebLoginTable_Object = MibTable
cfprApAaaWebLoginTable = _CfprApAaaWebLoginTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57)
)
if mibBuilder.loadTexts:
    cfprApAaaWebLoginTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginTable.setDescription("Cisco Firepower aaa:WebLogin managed object table")
_CfprApAaaWebLoginEntry_Object = MibTableRow
cfprApAaaWebLoginEntry = _CfprApAaaWebLoginEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1)
)
cfprApAaaWebLoginEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-AAA-MIB", "cfprApAaaWebLoginInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApAaaWebLoginEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginEntry.setDescription("Entry for the cfprApAaaWebLoginTable table.")
_CfprApAaaWebLoginInstanceId_Type = CfprApManagedObjectId
_CfprApAaaWebLoginInstanceId_Object = MibTableColumn
cfprApAaaWebLoginInstanceId = _CfprApAaaWebLoginInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 1),
    _CfprApAaaWebLoginInstanceId_Type()
)
cfprApAaaWebLoginInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApAaaWebLoginDn_Type = CfprApManagedObjectDn
_CfprApAaaWebLoginDn_Object = MibTableColumn
cfprApAaaWebLoginDn = _CfprApAaaWebLoginDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 2),
    _CfprApAaaWebLoginDn_Type()
)
cfprApAaaWebLoginDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginDn.setDescription("Cisco Firepower aaa:WebLogin:dn managed object property")
_CfprApAaaWebLoginRn_Type = SnmpAdminString
_CfprApAaaWebLoginRn_Object = MibTableColumn
cfprApAaaWebLoginRn = _CfprApAaaWebLoginRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 3),
    _CfprApAaaWebLoginRn_Type()
)
cfprApAaaWebLoginRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginRn.setDescription("Cisco Firepower aaa:WebLogin:rn managed object property")
_CfprApAaaWebLoginDescr_Type = SnmpAdminString
_CfprApAaaWebLoginDescr_Object = MibTableColumn
cfprApAaaWebLoginDescr = _CfprApAaaWebLoginDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 4),
    _CfprApAaaWebLoginDescr_Type()
)
cfprApAaaWebLoginDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginDescr.setDescription("Cisco Firepower aaa:WebLogin:descr managed object property")
_CfprApAaaWebLoginId_Type = SnmpAdminString
_CfprApAaaWebLoginId_Object = MibTableColumn
cfprApAaaWebLoginId = _CfprApAaaWebLoginId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 5),
    _CfprApAaaWebLoginId_Type()
)
cfprApAaaWebLoginId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginId.setDescription("Cisco Firepower aaa:WebLogin:id managed object property")
_CfprApAaaWebLoginIntId_Type = SnmpAdminString
_CfprApAaaWebLoginIntId_Object = MibTableColumn
cfprApAaaWebLoginIntId = _CfprApAaaWebLoginIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 6),
    _CfprApAaaWebLoginIntId_Type()
)
cfprApAaaWebLoginIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginIntId.setDescription("Cisco Firepower aaa:WebLogin:intId managed object property")
_CfprApAaaWebLoginLocalHost_Type = SnmpAdminString
_CfprApAaaWebLoginLocalHost_Object = MibTableColumn
cfprApAaaWebLoginLocalHost = _CfprApAaaWebLoginLocalHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 7),
    _CfprApAaaWebLoginLocalHost_Type()
)
cfprApAaaWebLoginLocalHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginLocalHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginLocalHost.setDescription("Cisco Firepower aaa:WebLogin:localHost managed object property")
_CfprApAaaWebLoginName_Type = SnmpAdminString
_CfprApAaaWebLoginName_Object = MibTableColumn
cfprApAaaWebLoginName = _CfprApAaaWebLoginName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 8),
    _CfprApAaaWebLoginName_Type()
)
cfprApAaaWebLoginName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginName.setDescription("Cisco Firepower aaa:WebLogin:name managed object property")
_CfprApAaaWebLoginPolicyLevel_Type = Gauge32
_CfprApAaaWebLoginPolicyLevel_Object = MibTableColumn
cfprApAaaWebLoginPolicyLevel = _CfprApAaaWebLoginPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 9),
    _CfprApAaaWebLoginPolicyLevel_Type()
)
cfprApAaaWebLoginPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginPolicyLevel.setDescription("Cisco Firepower aaa:WebLogin:policyLevel managed object property")
_CfprApAaaWebLoginPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApAaaWebLoginPolicyOwner_Object = MibTableColumn
cfprApAaaWebLoginPolicyOwner = _CfprApAaaWebLoginPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 10),
    _CfprApAaaWebLoginPolicyOwner_Type()
)
cfprApAaaWebLoginPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginPolicyOwner.setDescription("Cisco Firepower aaa:WebLogin:policyOwner managed object property")
_CfprApAaaWebLoginRemoteHost_Type = SnmpAdminString
_CfprApAaaWebLoginRemoteHost_Object = MibTableColumn
cfprApAaaWebLoginRemoteHost = _CfprApAaaWebLoginRemoteHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 11),
    _CfprApAaaWebLoginRemoteHost_Type()
)
cfprApAaaWebLoginRemoteHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginRemoteHost.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginRemoteHost.setDescription("Cisco Firepower aaa:WebLogin:remoteHost managed object property")
_CfprApAaaWebLoginSession_Type = CfprApAaaSession
_CfprApAaaWebLoginSession_Object = MibTableColumn
cfprApAaaWebLoginSession = _CfprApAaaWebLoginSession_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 12),
    _CfprApAaaWebLoginSession_Type()
)
cfprApAaaWebLoginSession.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginSession.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginSession.setDescription("Cisco Firepower aaa:WebLogin:session managed object property")
_CfprApAaaWebLoginSwitchId_Type = CfprApNetworkSwitchId
_CfprApAaaWebLoginSwitchId_Object = MibTableColumn
cfprApAaaWebLoginSwitchId = _CfprApAaaWebLoginSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 2, 57, 1, 13),
    _CfprApAaaWebLoginSwitchId_Type()
)
cfprApAaaWebLoginSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApAaaWebLoginSwitchId.setDescription("Cisco Firepower aaa:WebLogin:switchId managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-AAA-MIB",
    **{"cfprApAaaObjects": cfprApAaaObjects,
       "cfprApAaaAuthRealmTable": cfprApAaaAuthRealmTable,
       "cfprApAaaAuthRealmEntry": cfprApAaaAuthRealmEntry,
       "cfprApAaaAuthRealmInstanceId": cfprApAaaAuthRealmInstanceId,
       "cfprApAaaAuthRealmDn": cfprApAaaAuthRealmDn,
       "cfprApAaaAuthRealmRn": cfprApAaaAuthRealmRn,
       "cfprApAaaAuthRealmConLogin": cfprApAaaAuthRealmConLogin,
       "cfprApAaaAuthRealmDefLogin": cfprApAaaAuthRealmDefLogin,
       "cfprApAaaAuthRealmDefRolePolicy": cfprApAaaAuthRealmDefRolePolicy,
       "cfprApAaaAuthRealmDescr": cfprApAaaAuthRealmDescr,
       "cfprApAaaAuthRealmFsmDescr": cfprApAaaAuthRealmFsmDescr,
       "cfprApAaaAuthRealmFsmPrev": cfprApAaaAuthRealmFsmPrev,
       "cfprApAaaAuthRealmFsmProgr": cfprApAaaAuthRealmFsmProgr,
       "cfprApAaaAuthRealmFsmRmtInvErrCode": cfprApAaaAuthRealmFsmRmtInvErrCode,
       "cfprApAaaAuthRealmFsmRmtInvErrDescr": cfprApAaaAuthRealmFsmRmtInvErrDescr,
       "cfprApAaaAuthRealmFsmRmtInvRslt": cfprApAaaAuthRealmFsmRmtInvRslt,
       "cfprApAaaAuthRealmFsmStageDescr": cfprApAaaAuthRealmFsmStageDescr,
       "cfprApAaaAuthRealmFsmStamp": cfprApAaaAuthRealmFsmStamp,
       "cfprApAaaAuthRealmFsmStatus": cfprApAaaAuthRealmFsmStatus,
       "cfprApAaaAuthRealmFsmTry": cfprApAaaAuthRealmFsmTry,
       "cfprApAaaAuthRealmIntId": cfprApAaaAuthRealmIntId,
       "cfprApAaaAuthRealmName": cfprApAaaAuthRealmName,
       "cfprApAaaAuthRealmPolicyLevel": cfprApAaaAuthRealmPolicyLevel,
       "cfprApAaaAuthRealmPolicyOwner": cfprApAaaAuthRealmPolicyOwner,
       "cfprApAaaAuthRealmFsmTable": cfprApAaaAuthRealmFsmTable,
       "cfprApAaaAuthRealmFsmEntry": cfprApAaaAuthRealmFsmEntry,
       "cfprApAaaAuthRealmFsmInstanceId": cfprApAaaAuthRealmFsmInstanceId,
       "cfprApAaaAuthRealmFsmDn": cfprApAaaAuthRealmFsmDn,
       "cfprApAaaAuthRealmFsmRn": cfprApAaaAuthRealmFsmRn,
       "cfprApAaaAuthRealmFsmCompletionTime": cfprApAaaAuthRealmFsmCompletionTime,
       "cfprApAaaAuthRealmFsmCurrentFsm": cfprApAaaAuthRealmFsmCurrentFsm,
       "cfprApAaaAuthRealmFsmDescrData": cfprApAaaAuthRealmFsmDescrData,
       "cfprApAaaAuthRealmFsmFsmStatus": cfprApAaaAuthRealmFsmFsmStatus,
       "cfprApAaaAuthRealmFsmProgress": cfprApAaaAuthRealmFsmProgress,
       "cfprApAaaAuthRealmFsmRmtErrCode": cfprApAaaAuthRealmFsmRmtErrCode,
       "cfprApAaaAuthRealmFsmRmtErrDescr": cfprApAaaAuthRealmFsmRmtErrDescr,
       "cfprApAaaAuthRealmFsmRmtRslt": cfprApAaaAuthRealmFsmRmtRslt,
       "cfprApAaaAuthRealmFsmStageTable": cfprApAaaAuthRealmFsmStageTable,
       "cfprApAaaAuthRealmFsmStageEntry": cfprApAaaAuthRealmFsmStageEntry,
       "cfprApAaaAuthRealmFsmStageInstanceId": cfprApAaaAuthRealmFsmStageInstanceId,
       "cfprApAaaAuthRealmFsmStageDn": cfprApAaaAuthRealmFsmStageDn,
       "cfprApAaaAuthRealmFsmStageRn": cfprApAaaAuthRealmFsmStageRn,
       "cfprApAaaAuthRealmFsmStageDescrData": cfprApAaaAuthRealmFsmStageDescrData,
       "cfprApAaaAuthRealmFsmStageLastUpdateTime": cfprApAaaAuthRealmFsmStageLastUpdateTime,
       "cfprApAaaAuthRealmFsmStageName": cfprApAaaAuthRealmFsmStageName,
       "cfprApAaaAuthRealmFsmStageOrder": cfprApAaaAuthRealmFsmStageOrder,
       "cfprApAaaAuthRealmFsmStageRetry": cfprApAaaAuthRealmFsmStageRetry,
       "cfprApAaaAuthRealmFsmStageStageStatus": cfprApAaaAuthRealmFsmStageStageStatus,
       "cfprApAaaCimcSessionTable": cfprApAaaCimcSessionTable,
       "cfprApAaaCimcSessionEntry": cfprApAaaCimcSessionEntry,
       "cfprApAaaCimcSessionInstanceId": cfprApAaaCimcSessionInstanceId,
       "cfprApAaaCimcSessionDn": cfprApAaaCimcSessionDn,
       "cfprApAaaCimcSessionRn": cfprApAaaCimcSessionRn,
       "cfprApAaaCimcSessionAdminState": cfprApAaaCimcSessionAdminState,
       "cfprApAaaCimcSessionCimcAddr": cfprApAaaCimcSessionCimcAddr,
       "cfprApAaaCimcSessionId": cfprApAaaCimcSessionId,
       "cfprApAaaCimcSessionIntDel": cfprApAaaCimcSessionIntDel,
       "cfprApAaaCimcSessionIsDelete": cfprApAaaCimcSessionIsDelete,
       "cfprApAaaCimcSessionLastUpdatedTime": cfprApAaaCimcSessionLastUpdatedTime,
       "cfprApAaaCimcSessionLoginTime": cfprApAaaCimcSessionLoginTime,
       "cfprApAaaCimcSessionLsDn": cfprApAaaCimcSessionLsDn,
       "cfprApAaaCimcSessionPid": cfprApAaaCimcSessionPid,
       "cfprApAaaCimcSessionPnDn": cfprApAaaCimcSessionPnDn,
       "cfprApAaaCimcSessionPriv": cfprApAaaCimcSessionPriv,
       "cfprApAaaCimcSessionSourceAddr": cfprApAaaCimcSessionSourceAddr,
       "cfprApAaaCimcSessionType": cfprApAaaCimcSessionType,
       "cfprApAaaCimcSessionUser": cfprApAaaCimcSessionUser,
       "cfprApAaaConsoleAuthTable": cfprApAaaConsoleAuthTable,
       "cfprApAaaConsoleAuthEntry": cfprApAaaConsoleAuthEntry,
       "cfprApAaaConsoleAuthInstanceId": cfprApAaaConsoleAuthInstanceId,
       "cfprApAaaConsoleAuthDn": cfprApAaaConsoleAuthDn,
       "cfprApAaaConsoleAuthRn": cfprApAaaConsoleAuthRn,
       "cfprApAaaConsoleAuthDescr": cfprApAaaConsoleAuthDescr,
       "cfprApAaaConsoleAuthName": cfprApAaaConsoleAuthName,
       "cfprApAaaConsoleAuthOperProviderGroup": cfprApAaaConsoleAuthOperProviderGroup,
       "cfprApAaaConsoleAuthOperRealm": cfprApAaaConsoleAuthOperRealm,
       "cfprApAaaConsoleAuthProviderGroup": cfprApAaaConsoleAuthProviderGroup,
       "cfprApAaaConsoleAuthRealm": cfprApAaaConsoleAuthRealm,
       "cfprApAaaConsoleAuthUse2Factor": cfprApAaaConsoleAuthUse2Factor,
       "cfprApAaaDefaultAuthTable": cfprApAaaDefaultAuthTable,
       "cfprApAaaDefaultAuthEntry": cfprApAaaDefaultAuthEntry,
       "cfprApAaaDefaultAuthInstanceId": cfprApAaaDefaultAuthInstanceId,
       "cfprApAaaDefaultAuthDn": cfprApAaaDefaultAuthDn,
       "cfprApAaaDefaultAuthRn": cfprApAaaDefaultAuthRn,
       "cfprApAaaDefaultAuthDescr": cfprApAaaDefaultAuthDescr,
       "cfprApAaaDefaultAuthName": cfprApAaaDefaultAuthName,
       "cfprApAaaDefaultAuthOperProviderGroup": cfprApAaaDefaultAuthOperProviderGroup,
       "cfprApAaaDefaultAuthOperRealm": cfprApAaaDefaultAuthOperRealm,
       "cfprApAaaDefaultAuthProviderGroup": cfprApAaaDefaultAuthProviderGroup,
       "cfprApAaaDefaultAuthRealm": cfprApAaaDefaultAuthRealm,
       "cfprApAaaDefaultAuthRefreshPeriod": cfprApAaaDefaultAuthRefreshPeriod,
       "cfprApAaaDefaultAuthSessionTimeout": cfprApAaaDefaultAuthSessionTimeout,
       "cfprApAaaDefaultAuthUse2Factor": cfprApAaaDefaultAuthUse2Factor,
       "cfprApAaaDomainTable": cfprApAaaDomainTable,
       "cfprApAaaDomainEntry": cfprApAaaDomainEntry,
       "cfprApAaaDomainInstanceId": cfprApAaaDomainInstanceId,
       "cfprApAaaDomainDn": cfprApAaaDomainDn,
       "cfprApAaaDomainRn": cfprApAaaDomainRn,
       "cfprApAaaDomainDescr": cfprApAaaDomainDescr,
       "cfprApAaaDomainName": cfprApAaaDomainName,
       "cfprApAaaDomainRefreshPeriod": cfprApAaaDomainRefreshPeriod,
       "cfprApAaaDomainSessionTimeout": cfprApAaaDomainSessionTimeout,
       "cfprApAaaDomainAuthTable": cfprApAaaDomainAuthTable,
       "cfprApAaaDomainAuthEntry": cfprApAaaDomainAuthEntry,
       "cfprApAaaDomainAuthInstanceId": cfprApAaaDomainAuthInstanceId,
       "cfprApAaaDomainAuthDn": cfprApAaaDomainAuthDn,
       "cfprApAaaDomainAuthRn": cfprApAaaDomainAuthRn,
       "cfprApAaaDomainAuthDescr": cfprApAaaDomainAuthDescr,
       "cfprApAaaDomainAuthName": cfprApAaaDomainAuthName,
       "cfprApAaaDomainAuthOperProviderGroup": cfprApAaaDomainAuthOperProviderGroup,
       "cfprApAaaDomainAuthOperRealm": cfprApAaaDomainAuthOperRealm,
       "cfprApAaaDomainAuthProviderGroup": cfprApAaaDomainAuthProviderGroup,
       "cfprApAaaDomainAuthRealm": cfprApAaaDomainAuthRealm,
       "cfprApAaaDomainAuthUse2Factor": cfprApAaaDomainAuthUse2Factor,
       "cfprApAaaEpAuthProfileTable": cfprApAaaEpAuthProfileTable,
       "cfprApAaaEpAuthProfileEntry": cfprApAaaEpAuthProfileEntry,
       "cfprApAaaEpAuthProfileInstanceId": cfprApAaaEpAuthProfileInstanceId,
       "cfprApAaaEpAuthProfileDn": cfprApAaaEpAuthProfileDn,
       "cfprApAaaEpAuthProfileRn": cfprApAaaEpAuthProfileRn,
       "cfprApAaaEpAuthProfileDescr": cfprApAaaEpAuthProfileDescr,
       "cfprApAaaEpAuthProfileIntId": cfprApAaaEpAuthProfileIntId,
       "cfprApAaaEpAuthProfileIpmiOverLan": cfprApAaaEpAuthProfileIpmiOverLan,
       "cfprApAaaEpAuthProfileName": cfprApAaaEpAuthProfileName,
       "cfprApAaaEpAuthProfilePolicyLevel": cfprApAaaEpAuthProfilePolicyLevel,
       "cfprApAaaEpAuthProfilePolicyOwner": cfprApAaaEpAuthProfilePolicyOwner,
       "cfprApAaaEpFsmTable": cfprApAaaEpFsmTable,
       "cfprApAaaEpFsmEntry": cfprApAaaEpFsmEntry,
       "cfprApAaaEpFsmInstanceId": cfprApAaaEpFsmInstanceId,
       "cfprApAaaEpFsmDn": cfprApAaaEpFsmDn,
       "cfprApAaaEpFsmRn": cfprApAaaEpFsmRn,
       "cfprApAaaEpFsmCompletionTime": cfprApAaaEpFsmCompletionTime,
       "cfprApAaaEpFsmCurrentFsm": cfprApAaaEpFsmCurrentFsm,
       "cfprApAaaEpFsmDescr": cfprApAaaEpFsmDescr,
       "cfprApAaaEpFsmFsmStatus": cfprApAaaEpFsmFsmStatus,
       "cfprApAaaEpFsmProgress": cfprApAaaEpFsmProgress,
       "cfprApAaaEpFsmRmtErrCode": cfprApAaaEpFsmRmtErrCode,
       "cfprApAaaEpFsmRmtErrDescr": cfprApAaaEpFsmRmtErrDescr,
       "cfprApAaaEpFsmRmtRslt": cfprApAaaEpFsmRmtRslt,
       "cfprApAaaEpFsmStageTable": cfprApAaaEpFsmStageTable,
       "cfprApAaaEpFsmStageEntry": cfprApAaaEpFsmStageEntry,
       "cfprApAaaEpFsmStageInstanceId": cfprApAaaEpFsmStageInstanceId,
       "cfprApAaaEpFsmStageDn": cfprApAaaEpFsmStageDn,
       "cfprApAaaEpFsmStageRn": cfprApAaaEpFsmStageRn,
       "cfprApAaaEpFsmStageDescr": cfprApAaaEpFsmStageDescr,
       "cfprApAaaEpFsmStageLastUpdateTime": cfprApAaaEpFsmStageLastUpdateTime,
       "cfprApAaaEpFsmStageName": cfprApAaaEpFsmStageName,
       "cfprApAaaEpFsmStageOrder": cfprApAaaEpFsmStageOrder,
       "cfprApAaaEpFsmStageRetry": cfprApAaaEpFsmStageRetry,
       "cfprApAaaEpFsmStageStageStatus": cfprApAaaEpFsmStageStageStatus,
       "cfprApAaaEpFsmTaskTable": cfprApAaaEpFsmTaskTable,
       "cfprApAaaEpFsmTaskEntry": cfprApAaaEpFsmTaskEntry,
       "cfprApAaaEpFsmTaskInstanceId": cfprApAaaEpFsmTaskInstanceId,
       "cfprApAaaEpFsmTaskDn": cfprApAaaEpFsmTaskDn,
       "cfprApAaaEpFsmTaskRn": cfprApAaaEpFsmTaskRn,
       "cfprApAaaEpFsmTaskCompletion": cfprApAaaEpFsmTaskCompletion,
       "cfprApAaaEpFsmTaskFlags": cfprApAaaEpFsmTaskFlags,
       "cfprApAaaEpFsmTaskItem": cfprApAaaEpFsmTaskItem,
       "cfprApAaaEpFsmTaskSeqId": cfprApAaaEpFsmTaskSeqId,
       "cfprApAaaEpLoginTable": cfprApAaaEpLoginTable,
       "cfprApAaaEpLoginEntry": cfprApAaaEpLoginEntry,
       "cfprApAaaEpLoginInstanceId": cfprApAaaEpLoginInstanceId,
       "cfprApAaaEpLoginDn": cfprApAaaEpLoginDn,
       "cfprApAaaEpLoginRn": cfprApAaaEpLoginRn,
       "cfprApAaaEpLoginDescr": cfprApAaaEpLoginDescr,
       "cfprApAaaEpLoginId": cfprApAaaEpLoginId,
       "cfprApAaaEpLoginIntId": cfprApAaaEpLoginIntId,
       "cfprApAaaEpLoginLocalHost": cfprApAaaEpLoginLocalHost,
       "cfprApAaaEpLoginName": cfprApAaaEpLoginName,
       "cfprApAaaEpLoginPolicyLevel": cfprApAaaEpLoginPolicyLevel,
       "cfprApAaaEpLoginPolicyOwner": cfprApAaaEpLoginPolicyOwner,
       "cfprApAaaEpLoginRemoteHost": cfprApAaaEpLoginRemoteHost,
       "cfprApAaaEpLoginSession": cfprApAaaEpLoginSession,
       "cfprApAaaEpLoginSwitchId": cfprApAaaEpLoginSwitchId,
       "cfprApAaaEpUserTable": cfprApAaaEpUserTable,
       "cfprApAaaEpUserEntry": cfprApAaaEpUserEntry,
       "cfprApAaaEpUserInstanceId": cfprApAaaEpUserInstanceId,
       "cfprApAaaEpUserDn": cfprApAaaEpUserDn,
       "cfprApAaaEpUserRn": cfprApAaaEpUserRn,
       "cfprApAaaEpUserConfigState": cfprApAaaEpUserConfigState,
       "cfprApAaaEpUserConfigStatusMessage": cfprApAaaEpUserConfigStatusMessage,
       "cfprApAaaEpUserDescr": cfprApAaaEpUserDescr,
       "cfprApAaaEpUserName": cfprApAaaEpUserName,
       "cfprApAaaEpUserPriv": cfprApAaaEpUserPriv,
       "cfprApAaaEpUserPwd": cfprApAaaEpUserPwd,
       "cfprApAaaEpUserPwdSet": cfprApAaaEpUserPwdSet,
       "cfprApAaaExtMgmtCutThruTknTable": cfprApAaaExtMgmtCutThruTknTable,
       "cfprApAaaExtMgmtCutThruTknEntry": cfprApAaaExtMgmtCutThruTknEntry,
       "cfprApAaaExtMgmtCutThruTknInstanceId": cfprApAaaExtMgmtCutThruTknInstanceId,
       "cfprApAaaExtMgmtCutThruTknDn": cfprApAaaExtMgmtCutThruTknDn,
       "cfprApAaaExtMgmtCutThruTknRn": cfprApAaaExtMgmtCutThruTknRn,
       "cfprApAaaExtMgmtCutThruTknAuthDomain": cfprApAaaExtMgmtCutThruTknAuthDomain,
       "cfprApAaaExtMgmtCutThruTknAuthUser": cfprApAaaExtMgmtCutThruTknAuthUser,
       "cfprApAaaExtMgmtCutThruTknCreationTime": cfprApAaaExtMgmtCutThruTknCreationTime,
       "cfprApAaaExtMgmtCutThruTknDescr": cfprApAaaExtMgmtCutThruTknDescr,
       "cfprApAaaExtMgmtCutThruTknIntId": cfprApAaaExtMgmtCutThruTknIntId,
       "cfprApAaaExtMgmtCutThruTknLocales": cfprApAaaExtMgmtCutThruTknLocales,
       "cfprApAaaExtMgmtCutThruTknName": cfprApAaaExtMgmtCutThruTknName,
       "cfprApAaaExtMgmtCutThruTknPnDn": cfprApAaaExtMgmtCutThruTknPnDn,
       "cfprApAaaExtMgmtCutThruTknPolicyLevel": cfprApAaaExtMgmtCutThruTknPolicyLevel,
       "cfprApAaaExtMgmtCutThruTknPolicyOwner": cfprApAaaExtMgmtCutThruTknPolicyOwner,
       "cfprApAaaExtMgmtCutThruTknPriv": cfprApAaaExtMgmtCutThruTknPriv,
       "cfprApAaaExtMgmtCutThruTknRemote": cfprApAaaExtMgmtCutThruTknRemote,
       "cfprApAaaExtMgmtCutThruTknToken": cfprApAaaExtMgmtCutThruTknToken,
       "cfprApAaaExtMgmtCutThruTknType": cfprApAaaExtMgmtCutThruTknType,
       "cfprApAaaExtMgmtCutThruTknUser": cfprApAaaExtMgmtCutThruTknUser,
       "cfprApAaaLdapEpTable": cfprApAaaLdapEpTable,
       "cfprApAaaLdapEpEntry": cfprApAaaLdapEpEntry,
       "cfprApAaaLdapEpInstanceId": cfprApAaaLdapEpInstanceId,
       "cfprApAaaLdapEpDn": cfprApAaaLdapEpDn,
       "cfprApAaaLdapEpRn": cfprApAaaLdapEpRn,
       "cfprApAaaLdapEpAttribute": cfprApAaaLdapEpAttribute,
       "cfprApAaaLdapEpBasedn": cfprApAaaLdapEpBasedn,
       "cfprApAaaLdapEpDescr": cfprApAaaLdapEpDescr,
       "cfprApAaaLdapEpFilter": cfprApAaaLdapEpFilter,
       "cfprApAaaLdapEpFsmDescr": cfprApAaaLdapEpFsmDescr,
       "cfprApAaaLdapEpFsmPrev": cfprApAaaLdapEpFsmPrev,
       "cfprApAaaLdapEpFsmProgr": cfprApAaaLdapEpFsmProgr,
       "cfprApAaaLdapEpFsmRmtInvErrCode": cfprApAaaLdapEpFsmRmtInvErrCode,
       "cfprApAaaLdapEpFsmRmtInvErrDescr": cfprApAaaLdapEpFsmRmtInvErrDescr,
       "cfprApAaaLdapEpFsmRmtInvRslt": cfprApAaaLdapEpFsmRmtInvRslt,
       "cfprApAaaLdapEpFsmStageDescr": cfprApAaaLdapEpFsmStageDescr,
       "cfprApAaaLdapEpFsmStamp": cfprApAaaLdapEpFsmStamp,
       "cfprApAaaLdapEpFsmStatus": cfprApAaaLdapEpFsmStatus,
       "cfprApAaaLdapEpFsmTry": cfprApAaaLdapEpFsmTry,
       "cfprApAaaLdapEpIntId": cfprApAaaLdapEpIntId,
       "cfprApAaaLdapEpName": cfprApAaaLdapEpName,
       "cfprApAaaLdapEpPolicyLevel": cfprApAaaLdapEpPolicyLevel,
       "cfprApAaaLdapEpPolicyOwner": cfprApAaaLdapEpPolicyOwner,
       "cfprApAaaLdapEpRetries": cfprApAaaLdapEpRetries,
       "cfprApAaaLdapEpTimeout": cfprApAaaLdapEpTimeout,
       "cfprApAaaLdapEpFsmTable": cfprApAaaLdapEpFsmTable,
       "cfprApAaaLdapEpFsmEntry": cfprApAaaLdapEpFsmEntry,
       "cfprApAaaLdapEpFsmInstanceId": cfprApAaaLdapEpFsmInstanceId,
       "cfprApAaaLdapEpFsmDn": cfprApAaaLdapEpFsmDn,
       "cfprApAaaLdapEpFsmRn": cfprApAaaLdapEpFsmRn,
       "cfprApAaaLdapEpFsmCompletionTime": cfprApAaaLdapEpFsmCompletionTime,
       "cfprApAaaLdapEpFsmCurrentFsm": cfprApAaaLdapEpFsmCurrentFsm,
       "cfprApAaaLdapEpFsmDescrData": cfprApAaaLdapEpFsmDescrData,
       "cfprApAaaLdapEpFsmFsmStatus": cfprApAaaLdapEpFsmFsmStatus,
       "cfprApAaaLdapEpFsmProgress": cfprApAaaLdapEpFsmProgress,
       "cfprApAaaLdapEpFsmRmtErrCode": cfprApAaaLdapEpFsmRmtErrCode,
       "cfprApAaaLdapEpFsmRmtErrDescr": cfprApAaaLdapEpFsmRmtErrDescr,
       "cfprApAaaLdapEpFsmRmtRslt": cfprApAaaLdapEpFsmRmtRslt,
       "cfprApAaaLdapEpFsmStageTable": cfprApAaaLdapEpFsmStageTable,
       "cfprApAaaLdapEpFsmStageEntry": cfprApAaaLdapEpFsmStageEntry,
       "cfprApAaaLdapEpFsmStageInstanceId": cfprApAaaLdapEpFsmStageInstanceId,
       "cfprApAaaLdapEpFsmStageDn": cfprApAaaLdapEpFsmStageDn,
       "cfprApAaaLdapEpFsmStageRn": cfprApAaaLdapEpFsmStageRn,
       "cfprApAaaLdapEpFsmStageDescrData": cfprApAaaLdapEpFsmStageDescrData,
       "cfprApAaaLdapEpFsmStageLastUpdateTime": cfprApAaaLdapEpFsmStageLastUpdateTime,
       "cfprApAaaLdapEpFsmStageName": cfprApAaaLdapEpFsmStageName,
       "cfprApAaaLdapEpFsmStageOrder": cfprApAaaLdapEpFsmStageOrder,
       "cfprApAaaLdapEpFsmStageRetry": cfprApAaaLdapEpFsmStageRetry,
       "cfprApAaaLdapEpFsmStageStageStatus": cfprApAaaLdapEpFsmStageStageStatus,
       "cfprApAaaLdapGroupTable": cfprApAaaLdapGroupTable,
       "cfprApAaaLdapGroupEntry": cfprApAaaLdapGroupEntry,
       "cfprApAaaLdapGroupInstanceId": cfprApAaaLdapGroupInstanceId,
       "cfprApAaaLdapGroupDn": cfprApAaaLdapGroupDn,
       "cfprApAaaLdapGroupRn": cfprApAaaLdapGroupRn,
       "cfprApAaaLdapGroupDescr": cfprApAaaLdapGroupDescr,
       "cfprApAaaLdapGroupName": cfprApAaaLdapGroupName,
       "cfprApAaaLdapGroupRuleTable": cfprApAaaLdapGroupRuleTable,
       "cfprApAaaLdapGroupRuleEntry": cfprApAaaLdapGroupRuleEntry,
       "cfprApAaaLdapGroupRuleInstanceId": cfprApAaaLdapGroupRuleInstanceId,
       "cfprApAaaLdapGroupRuleDn": cfprApAaaLdapGroupRuleDn,
       "cfprApAaaLdapGroupRuleRn": cfprApAaaLdapGroupRuleRn,
       "cfprApAaaLdapGroupRuleAuthorization": cfprApAaaLdapGroupRuleAuthorization,
       "cfprApAaaLdapGroupRuleDescr": cfprApAaaLdapGroupRuleDescr,
       "cfprApAaaLdapGroupRuleName": cfprApAaaLdapGroupRuleName,
       "cfprApAaaLdapGroupRuleTargetAttr": cfprApAaaLdapGroupRuleTargetAttr,
       "cfprApAaaLdapGroupRuleTraversal": cfprApAaaLdapGroupRuleTraversal,
       "cfprApAaaLdapGroupRuleUsePrimaryGroup": cfprApAaaLdapGroupRuleUsePrimaryGroup,
       "cfprApAaaLdapProviderTable": cfprApAaaLdapProviderTable,
       "cfprApAaaLdapProviderEntry": cfprApAaaLdapProviderEntry,
       "cfprApAaaLdapProviderInstanceId": cfprApAaaLdapProviderInstanceId,
       "cfprApAaaLdapProviderDn": cfprApAaaLdapProviderDn,
       "cfprApAaaLdapProviderRn": cfprApAaaLdapProviderRn,
       "cfprApAaaLdapProviderAttribute": cfprApAaaLdapProviderAttribute,
       "cfprApAaaLdapProviderBasedn": cfprApAaaLdapProviderBasedn,
       "cfprApAaaLdapProviderDescr": cfprApAaaLdapProviderDescr,
       "cfprApAaaLdapProviderEnableSSL": cfprApAaaLdapProviderEnableSSL,
       "cfprApAaaLdapProviderEncKey": cfprApAaaLdapProviderEncKey,
       "cfprApAaaLdapProviderFilter": cfprApAaaLdapProviderFilter,
       "cfprApAaaLdapProviderKey": cfprApAaaLdapProviderKey,
       "cfprApAaaLdapProviderKeySet": cfprApAaaLdapProviderKeySet,
       "cfprApAaaLdapProviderName": cfprApAaaLdapProviderName,
       "cfprApAaaLdapProviderOrder": cfprApAaaLdapProviderOrder,
       "cfprApAaaLdapProviderPort": cfprApAaaLdapProviderPort,
       "cfprApAaaLdapProviderRetries": cfprApAaaLdapProviderRetries,
       "cfprApAaaLdapProviderRootdn": cfprApAaaLdapProviderRootdn,
       "cfprApAaaLdapProviderTimeout": cfprApAaaLdapProviderTimeout,
       "cfprApAaaLdapProviderVendor": cfprApAaaLdapProviderVendor,
       "cfprApAaaLocaleTable": cfprApAaaLocaleTable,
       "cfprApAaaLocaleEntry": cfprApAaaLocaleEntry,
       "cfprApAaaLocaleInstanceId": cfprApAaaLocaleInstanceId,
       "cfprApAaaLocaleDn": cfprApAaaLocaleDn,
       "cfprApAaaLocaleRn": cfprApAaaLocaleRn,
       "cfprApAaaLocaleConfigState": cfprApAaaLocaleConfigState,
       "cfprApAaaLocaleConfigStatusMessage": cfprApAaaLocaleConfigStatusMessage,
       "cfprApAaaLocaleDescr": cfprApAaaLocaleDescr,
       "cfprApAaaLocaleIntId": cfprApAaaLocaleIntId,
       "cfprApAaaLocaleName": cfprApAaaLocaleName,
       "cfprApAaaLocalePolicyLevel": cfprApAaaLocalePolicyLevel,
       "cfprApAaaLocalePolicyOwner": cfprApAaaLocalePolicyOwner,
       "cfprApAaaLogTable": cfprApAaaLogTable,
       "cfprApAaaLogEntry": cfprApAaaLogEntry,
       "cfprApAaaLogInstanceId": cfprApAaaLogInstanceId,
       "cfprApAaaLogDn": cfprApAaaLogDn,
       "cfprApAaaLogRn": cfprApAaaLogRn,
       "cfprApAaaLogMaxSize": cfprApAaaLogMaxSize,
       "cfprApAaaLogPurgeWindow": cfprApAaaLogPurgeWindow,
       "cfprApAaaLogSize": cfprApAaaLogSize,
       "cfprApAaaModLRTable": cfprApAaaModLRTable,
       "cfprApAaaModLREntry": cfprApAaaModLREntry,
       "cfprApAaaModLRInstanceId": cfprApAaaModLRInstanceId,
       "cfprApAaaModLRDn": cfprApAaaModLRDn,
       "cfprApAaaModLRRn": cfprApAaaModLRRn,
       "cfprApAaaModLRAffected": cfprApAaaModLRAffected,
       "cfprApAaaModLRCause": cfprApAaaModLRCause,
       "cfprApAaaModLRChangeSet": cfprApAaaModLRChangeSet,
       "cfprApAaaModLRCode": cfprApAaaModLRCode,
       "cfprApAaaModLRCreated": cfprApAaaModLRCreated,
       "cfprApAaaModLRDescr": cfprApAaaModLRDescr,
       "cfprApAaaModLRId": cfprApAaaModLRId,
       "cfprApAaaModLRInd": cfprApAaaModLRInd,
       "cfprApAaaModLRSessionId": cfprApAaaModLRSessionId,
       "cfprApAaaModLRSeverity": cfprApAaaModLRSeverity,
       "cfprApAaaModLRTrig": cfprApAaaModLRTrig,
       "cfprApAaaModLRTxId": cfprApAaaModLRTxId,
       "cfprApAaaModLRUser": cfprApAaaModLRUser,
       "cfprApAaaOrgTable": cfprApAaaOrgTable,
       "cfprApAaaOrgEntry": cfprApAaaOrgEntry,
       "cfprApAaaOrgInstanceId": cfprApAaaOrgInstanceId,
       "cfprApAaaOrgDn": cfprApAaaOrgDn,
       "cfprApAaaOrgRn": cfprApAaaOrgRn,
       "cfprApAaaOrgConfigState": cfprApAaaOrgConfigState,
       "cfprApAaaOrgConfigStatusMessage": cfprApAaaOrgConfigStatusMessage,
       "cfprApAaaOrgDescr": cfprApAaaOrgDescr,
       "cfprApAaaOrgName": cfprApAaaOrgName,
       "cfprApAaaOrgOrgDn": cfprApAaaOrgOrgDn,
       "cfprApAaaPreLoginBannerTable": cfprApAaaPreLoginBannerTable,
       "cfprApAaaPreLoginBannerEntry": cfprApAaaPreLoginBannerEntry,
       "cfprApAaaPreLoginBannerInstanceId": cfprApAaaPreLoginBannerInstanceId,
       "cfprApAaaPreLoginBannerDn": cfprApAaaPreLoginBannerDn,
       "cfprApAaaPreLoginBannerRn": cfprApAaaPreLoginBannerRn,
       "cfprApAaaPreLoginBannerDescr": cfprApAaaPreLoginBannerDescr,
       "cfprApAaaPreLoginBannerIntId": cfprApAaaPreLoginBannerIntId,
       "cfprApAaaPreLoginBannerMessage": cfprApAaaPreLoginBannerMessage,
       "cfprApAaaPreLoginBannerName": cfprApAaaPreLoginBannerName,
       "cfprApAaaPreLoginBannerPolicyLevel": cfprApAaaPreLoginBannerPolicyLevel,
       "cfprApAaaPreLoginBannerPolicyOwner": cfprApAaaPreLoginBannerPolicyOwner,
       "cfprApAaaProviderGroupTable": cfprApAaaProviderGroupTable,
       "cfprApAaaProviderGroupEntry": cfprApAaaProviderGroupEntry,
       "cfprApAaaProviderGroupInstanceId": cfprApAaaProviderGroupInstanceId,
       "cfprApAaaProviderGroupDn": cfprApAaaProviderGroupDn,
       "cfprApAaaProviderGroupRn": cfprApAaaProviderGroupRn,
       "cfprApAaaProviderGroupConfigState": cfprApAaaProviderGroupConfigState,
       "cfprApAaaProviderGroupDescr": cfprApAaaProviderGroupDescr,
       "cfprApAaaProviderGroupName": cfprApAaaProviderGroupName,
       "cfprApAaaProviderGroupSize": cfprApAaaProviderGroupSize,
       "cfprApAaaProviderRefTable": cfprApAaaProviderRefTable,
       "cfprApAaaProviderRefEntry": cfprApAaaProviderRefEntry,
       "cfprApAaaProviderRefInstanceId": cfprApAaaProviderRefInstanceId,
       "cfprApAaaProviderRefDn": cfprApAaaProviderRefDn,
       "cfprApAaaProviderRefRn": cfprApAaaProviderRefRn,
       "cfprApAaaProviderRefDescr": cfprApAaaProviderRefDescr,
       "cfprApAaaProviderRefName": cfprApAaaProviderRefName,
       "cfprApAaaProviderRefOrder": cfprApAaaProviderRefOrder,
       "cfprApAaaPwdProfileTable": cfprApAaaPwdProfileTable,
       "cfprApAaaPwdProfileEntry": cfprApAaaPwdProfileEntry,
       "cfprApAaaPwdProfileInstanceId": cfprApAaaPwdProfileInstanceId,
       "cfprApAaaPwdProfileDn": cfprApAaaPwdProfileDn,
       "cfprApAaaPwdProfileRn": cfprApAaaPwdProfileRn,
       "cfprApAaaPwdProfileChangeCount": cfprApAaaPwdProfileChangeCount,
       "cfprApAaaPwdProfileChangeDuringInterval": cfprApAaaPwdProfileChangeDuringInterval,
       "cfprApAaaPwdProfileChangeInterval": cfprApAaaPwdProfileChangeInterval,
       "cfprApAaaPwdProfileExpirationWarnTime": cfprApAaaPwdProfileExpirationWarnTime,
       "cfprApAaaPwdProfileHistoryCount": cfprApAaaPwdProfileHistoryCount,
       "cfprApAaaPwdProfileNoChangeInterval": cfprApAaaPwdProfileNoChangeInterval,
       "cfprApAaaRadiusEpTable": cfprApAaaRadiusEpTable,
       "cfprApAaaRadiusEpEntry": cfprApAaaRadiusEpEntry,
       "cfprApAaaRadiusEpInstanceId": cfprApAaaRadiusEpInstanceId,
       "cfprApAaaRadiusEpDn": cfprApAaaRadiusEpDn,
       "cfprApAaaRadiusEpRn": cfprApAaaRadiusEpRn,
       "cfprApAaaRadiusEpDescr": cfprApAaaRadiusEpDescr,
       "cfprApAaaRadiusEpFsmDescr": cfprApAaaRadiusEpFsmDescr,
       "cfprApAaaRadiusEpFsmPrev": cfprApAaaRadiusEpFsmPrev,
       "cfprApAaaRadiusEpFsmProgr": cfprApAaaRadiusEpFsmProgr,
       "cfprApAaaRadiusEpFsmRmtInvErrCode": cfprApAaaRadiusEpFsmRmtInvErrCode,
       "cfprApAaaRadiusEpFsmRmtInvErrDescr": cfprApAaaRadiusEpFsmRmtInvErrDescr,
       "cfprApAaaRadiusEpFsmRmtInvRslt": cfprApAaaRadiusEpFsmRmtInvRslt,
       "cfprApAaaRadiusEpFsmStageDescr": cfprApAaaRadiusEpFsmStageDescr,
       "cfprApAaaRadiusEpFsmStamp": cfprApAaaRadiusEpFsmStamp,
       "cfprApAaaRadiusEpFsmStatus": cfprApAaaRadiusEpFsmStatus,
       "cfprApAaaRadiusEpFsmTry": cfprApAaaRadiusEpFsmTry,
       "cfprApAaaRadiusEpIntId": cfprApAaaRadiusEpIntId,
       "cfprApAaaRadiusEpName": cfprApAaaRadiusEpName,
       "cfprApAaaRadiusEpPolicyLevel": cfprApAaaRadiusEpPolicyLevel,
       "cfprApAaaRadiusEpPolicyOwner": cfprApAaaRadiusEpPolicyOwner,
       "cfprApAaaRadiusEpRetries": cfprApAaaRadiusEpRetries,
       "cfprApAaaRadiusEpTimeout": cfprApAaaRadiusEpTimeout,
       "cfprApAaaRadiusEpFsmTable": cfprApAaaRadiusEpFsmTable,
       "cfprApAaaRadiusEpFsmEntry": cfprApAaaRadiusEpFsmEntry,
       "cfprApAaaRadiusEpFsmInstanceId": cfprApAaaRadiusEpFsmInstanceId,
       "cfprApAaaRadiusEpFsmDn": cfprApAaaRadiusEpFsmDn,
       "cfprApAaaRadiusEpFsmRn": cfprApAaaRadiusEpFsmRn,
       "cfprApAaaRadiusEpFsmCompletionTime": cfprApAaaRadiusEpFsmCompletionTime,
       "cfprApAaaRadiusEpFsmCurrentFsm": cfprApAaaRadiusEpFsmCurrentFsm,
       "cfprApAaaRadiusEpFsmDescrData": cfprApAaaRadiusEpFsmDescrData,
       "cfprApAaaRadiusEpFsmFsmStatus": cfprApAaaRadiusEpFsmFsmStatus,
       "cfprApAaaRadiusEpFsmProgress": cfprApAaaRadiusEpFsmProgress,
       "cfprApAaaRadiusEpFsmRmtErrCode": cfprApAaaRadiusEpFsmRmtErrCode,
       "cfprApAaaRadiusEpFsmRmtErrDescr": cfprApAaaRadiusEpFsmRmtErrDescr,
       "cfprApAaaRadiusEpFsmRmtRslt": cfprApAaaRadiusEpFsmRmtRslt,
       "cfprApAaaRadiusEpFsmStageTable": cfprApAaaRadiusEpFsmStageTable,
       "cfprApAaaRadiusEpFsmStageEntry": cfprApAaaRadiusEpFsmStageEntry,
       "cfprApAaaRadiusEpFsmStageInstanceId": cfprApAaaRadiusEpFsmStageInstanceId,
       "cfprApAaaRadiusEpFsmStageDn": cfprApAaaRadiusEpFsmStageDn,
       "cfprApAaaRadiusEpFsmStageRn": cfprApAaaRadiusEpFsmStageRn,
       "cfprApAaaRadiusEpFsmStageDescrData": cfprApAaaRadiusEpFsmStageDescrData,
       "cfprApAaaRadiusEpFsmStageLastUpdateTime": cfprApAaaRadiusEpFsmStageLastUpdateTime,
       "cfprApAaaRadiusEpFsmStageName": cfprApAaaRadiusEpFsmStageName,
       "cfprApAaaRadiusEpFsmStageOrder": cfprApAaaRadiusEpFsmStageOrder,
       "cfprApAaaRadiusEpFsmStageRetry": cfprApAaaRadiusEpFsmStageRetry,
       "cfprApAaaRadiusEpFsmStageStageStatus": cfprApAaaRadiusEpFsmStageStageStatus,
       "cfprApAaaRadiusProviderTable": cfprApAaaRadiusProviderTable,
       "cfprApAaaRadiusProviderEntry": cfprApAaaRadiusProviderEntry,
       "cfprApAaaRadiusProviderInstanceId": cfprApAaaRadiusProviderInstanceId,
       "cfprApAaaRadiusProviderDn": cfprApAaaRadiusProviderDn,
       "cfprApAaaRadiusProviderRn": cfprApAaaRadiusProviderRn,
       "cfprApAaaRadiusProviderAuthPort": cfprApAaaRadiusProviderAuthPort,
       "cfprApAaaRadiusProviderDescr": cfprApAaaRadiusProviderDescr,
       "cfprApAaaRadiusProviderEncKey": cfprApAaaRadiusProviderEncKey,
       "cfprApAaaRadiusProviderKey": cfprApAaaRadiusProviderKey,
       "cfprApAaaRadiusProviderKeySet": cfprApAaaRadiusProviderKeySet,
       "cfprApAaaRadiusProviderName": cfprApAaaRadiusProviderName,
       "cfprApAaaRadiusProviderOrder": cfprApAaaRadiusProviderOrder,
       "cfprApAaaRadiusProviderRetries": cfprApAaaRadiusProviderRetries,
       "cfprApAaaRadiusProviderService": cfprApAaaRadiusProviderService,
       "cfprApAaaRadiusProviderTimeout": cfprApAaaRadiusProviderTimeout,
       "cfprApAaaRealmFsmTable": cfprApAaaRealmFsmTable,
       "cfprApAaaRealmFsmEntry": cfprApAaaRealmFsmEntry,
       "cfprApAaaRealmFsmInstanceId": cfprApAaaRealmFsmInstanceId,
       "cfprApAaaRealmFsmDn": cfprApAaaRealmFsmDn,
       "cfprApAaaRealmFsmRn": cfprApAaaRealmFsmRn,
       "cfprApAaaRealmFsmCompletionTime": cfprApAaaRealmFsmCompletionTime,
       "cfprApAaaRealmFsmCurrentFsm": cfprApAaaRealmFsmCurrentFsm,
       "cfprApAaaRealmFsmDescr": cfprApAaaRealmFsmDescr,
       "cfprApAaaRealmFsmFsmStatus": cfprApAaaRealmFsmFsmStatus,
       "cfprApAaaRealmFsmProgress": cfprApAaaRealmFsmProgress,
       "cfprApAaaRealmFsmRmtErrCode": cfprApAaaRealmFsmRmtErrCode,
       "cfprApAaaRealmFsmRmtErrDescr": cfprApAaaRealmFsmRmtErrDescr,
       "cfprApAaaRealmFsmRmtRslt": cfprApAaaRealmFsmRmtRslt,
       "cfprApAaaRealmFsmStageTable": cfprApAaaRealmFsmStageTable,
       "cfprApAaaRealmFsmStageEntry": cfprApAaaRealmFsmStageEntry,
       "cfprApAaaRealmFsmStageInstanceId": cfprApAaaRealmFsmStageInstanceId,
       "cfprApAaaRealmFsmStageDn": cfprApAaaRealmFsmStageDn,
       "cfprApAaaRealmFsmStageRn": cfprApAaaRealmFsmStageRn,
       "cfprApAaaRealmFsmStageDescr": cfprApAaaRealmFsmStageDescr,
       "cfprApAaaRealmFsmStageLastUpdateTime": cfprApAaaRealmFsmStageLastUpdateTime,
       "cfprApAaaRealmFsmStageName": cfprApAaaRealmFsmStageName,
       "cfprApAaaRealmFsmStageOrder": cfprApAaaRealmFsmStageOrder,
       "cfprApAaaRealmFsmStageRetry": cfprApAaaRealmFsmStageRetry,
       "cfprApAaaRealmFsmStageStageStatus": cfprApAaaRealmFsmStageStageStatus,
       "cfprApAaaRealmFsmTaskTable": cfprApAaaRealmFsmTaskTable,
       "cfprApAaaRealmFsmTaskEntry": cfprApAaaRealmFsmTaskEntry,
       "cfprApAaaRealmFsmTaskInstanceId": cfprApAaaRealmFsmTaskInstanceId,
       "cfprApAaaRealmFsmTaskDn": cfprApAaaRealmFsmTaskDn,
       "cfprApAaaRealmFsmTaskRn": cfprApAaaRealmFsmTaskRn,
       "cfprApAaaRealmFsmTaskCompletion": cfprApAaaRealmFsmTaskCompletion,
       "cfprApAaaRealmFsmTaskFlags": cfprApAaaRealmFsmTaskFlags,
       "cfprApAaaRealmFsmTaskItem": cfprApAaaRealmFsmTaskItem,
       "cfprApAaaRealmFsmTaskSeqId": cfprApAaaRealmFsmTaskSeqId,
       "cfprApAaaRemoteUserTable": cfprApAaaRemoteUserTable,
       "cfprApAaaRemoteUserEntry": cfprApAaaRemoteUserEntry,
       "cfprApAaaRemoteUserInstanceId": cfprApAaaRemoteUserInstanceId,
       "cfprApAaaRemoteUserDn": cfprApAaaRemoteUserDn,
       "cfprApAaaRemoteUserRn": cfprApAaaRemoteUserRn,
       "cfprApAaaRemoteUserConfigState": cfprApAaaRemoteUserConfigState,
       "cfprApAaaRemoteUserConfigStatusMessage": cfprApAaaRemoteUserConfigStatusMessage,
       "cfprApAaaRemoteUserDescr": cfprApAaaRemoteUserDescr,
       "cfprApAaaRemoteUserName": cfprApAaaRemoteUserName,
       "cfprApAaaRemoteUserPwd": cfprApAaaRemoteUserPwd,
       "cfprApAaaRemoteUserPwdSet": cfprApAaaRemoteUserPwdSet,
       "cfprApAaaRoleTable": cfprApAaaRoleTable,
       "cfprApAaaRoleEntry": cfprApAaaRoleEntry,
       "cfprApAaaRoleInstanceId": cfprApAaaRoleInstanceId,
       "cfprApAaaRoleDn": cfprApAaaRoleDn,
       "cfprApAaaRoleRn": cfprApAaaRoleRn,
       "cfprApAaaRoleConfigState": cfprApAaaRoleConfigState,
       "cfprApAaaRoleConfigStatusMessage": cfprApAaaRoleConfigStatusMessage,
       "cfprApAaaRoleDescr": cfprApAaaRoleDescr,
       "cfprApAaaRoleIntId": cfprApAaaRoleIntId,
       "cfprApAaaRoleName": cfprApAaaRoleName,
       "cfprApAaaRolePolicyLevel": cfprApAaaRolePolicyLevel,
       "cfprApAaaRolePolicyOwner": cfprApAaaRolePolicyOwner,
       "cfprApAaaRolePriv": cfprApAaaRolePriv,
       "cfprApAaaSessionTable": cfprApAaaSessionTable,
       "cfprApAaaSessionEntry": cfprApAaaSessionEntry,
       "cfprApAaaSessionInstanceId": cfprApAaaSessionInstanceId,
       "cfprApAaaSessionDn": cfprApAaaSessionDn,
       "cfprApAaaSessionRn": cfprApAaaSessionRn,
       "cfprApAaaSessionHost": cfprApAaaSessionHost,
       "cfprApAaaSessionId": cfprApAaaSessionId,
       "cfprApAaaSessionIntDel": cfprApAaaSessionIntDel,
       "cfprApAaaSessionLoginTime": cfprApAaaSessionLoginTime,
       "cfprApAaaSessionPid": cfprApAaaSessionPid,
       "cfprApAaaSessionRefreshPeriod": cfprApAaaSessionRefreshPeriod,
       "cfprApAaaSessionSessionTimeout": cfprApAaaSessionSessionTimeout,
       "cfprApAaaSessionSwitchId": cfprApAaaSessionSwitchId,
       "cfprApAaaSessionTerm": cfprApAaaSessionTerm,
       "cfprApAaaSessionUi": cfprApAaaSessionUi,
       "cfprApAaaSessionUser": cfprApAaaSessionUser,
       "cfprApAaaSessionInfoTable": cfprApAaaSessionInfoTable,
       "cfprApAaaSessionInfoEntry": cfprApAaaSessionInfoEntry,
       "cfprApAaaSessionInfoInstanceId": cfprApAaaSessionInfoInstanceId,
       "cfprApAaaSessionInfoDn": cfprApAaaSessionInfoDn,
       "cfprApAaaSessionInfoRn": cfprApAaaSessionInfoRn,
       "cfprApAaaSessionInfoAddress": cfprApAaaSessionInfoAddress,
       "cfprApAaaSessionInfoDestIp": cfprApAaaSessionInfoDestIp,
       "cfprApAaaSessionInfoEtime": cfprApAaaSessionInfoEtime,
       "cfprApAaaSessionInfoId": cfprApAaaSessionInfoId,
       "cfprApAaaSessionInfoPriv": cfprApAaaSessionInfoPriv,
       "cfprApAaaSessionInfoType": cfprApAaaSessionInfoType,
       "cfprApAaaSessionInfoUser": cfprApAaaSessionInfoUser,
       "cfprApAaaSessionInfoUserType": cfprApAaaSessionInfoUserType,
       "cfprApAaaSessionInfoTableTable": cfprApAaaSessionInfoTableTable,
       "cfprApAaaSessionInfoTableEntry": cfprApAaaSessionInfoTableEntry,
       "cfprApAaaSessionInfoTableInstanceId": cfprApAaaSessionInfoTableInstanceId,
       "cfprApAaaSessionInfoTableDn": cfprApAaaSessionInfoTableDn,
       "cfprApAaaSessionInfoTableRn": cfprApAaaSessionInfoTableRn,
       "cfprApAaaSessionLRTable": cfprApAaaSessionLRTable,
       "cfprApAaaSessionLREntry": cfprApAaaSessionLREntry,
       "cfprApAaaSessionLRInstanceId": cfprApAaaSessionLRInstanceId,
       "cfprApAaaSessionLRDn": cfprApAaaSessionLRDn,
       "cfprApAaaSessionLRRn": cfprApAaaSessionLRRn,
       "cfprApAaaSessionLRAffected": cfprApAaaSessionLRAffected,
       "cfprApAaaSessionLRCause": cfprApAaaSessionLRCause,
       "cfprApAaaSessionLRChangeSet": cfprApAaaSessionLRChangeSet,
       "cfprApAaaSessionLRCode": cfprApAaaSessionLRCode,
       "cfprApAaaSessionLRCreated": cfprApAaaSessionLRCreated,
       "cfprApAaaSessionLRDescr": cfprApAaaSessionLRDescr,
       "cfprApAaaSessionLRId": cfprApAaaSessionLRId,
       "cfprApAaaSessionLRInd": cfprApAaaSessionLRInd,
       "cfprApAaaSessionLRSessionId": cfprApAaaSessionLRSessionId,
       "cfprApAaaSessionLRSeverity": cfprApAaaSessionLRSeverity,
       "cfprApAaaSessionLRTrig": cfprApAaaSessionLRTrig,
       "cfprApAaaSessionLRTxId": cfprApAaaSessionLRTxId,
       "cfprApAaaSessionLRUser": cfprApAaaSessionLRUser,
       "cfprApAaaShellLoginTable": cfprApAaaShellLoginTable,
       "cfprApAaaShellLoginEntry": cfprApAaaShellLoginEntry,
       "cfprApAaaShellLoginInstanceId": cfprApAaaShellLoginInstanceId,
       "cfprApAaaShellLoginDn": cfprApAaaShellLoginDn,
       "cfprApAaaShellLoginRn": cfprApAaaShellLoginRn,
       "cfprApAaaShellLoginDescr": cfprApAaaShellLoginDescr,
       "cfprApAaaShellLoginId": cfprApAaaShellLoginId,
       "cfprApAaaShellLoginIntId": cfprApAaaShellLoginIntId,
       "cfprApAaaShellLoginLocalHost": cfprApAaaShellLoginLocalHost,
       "cfprApAaaShellLoginName": cfprApAaaShellLoginName,
       "cfprApAaaShellLoginPolicyLevel": cfprApAaaShellLoginPolicyLevel,
       "cfprApAaaShellLoginPolicyOwner": cfprApAaaShellLoginPolicyOwner,
       "cfprApAaaShellLoginRemoteHost": cfprApAaaShellLoginRemoteHost,
       "cfprApAaaShellLoginSession": cfprApAaaShellLoginSession,
       "cfprApAaaShellLoginSwitchId": cfprApAaaShellLoginSwitchId,
       "cfprApAaaSshAuthTable": cfprApAaaSshAuthTable,
       "cfprApAaaSshAuthEntry": cfprApAaaSshAuthEntry,
       "cfprApAaaSshAuthInstanceId": cfprApAaaSshAuthInstanceId,
       "cfprApAaaSshAuthDn": cfprApAaaSshAuthDn,
       "cfprApAaaSshAuthRn": cfprApAaaSshAuthRn,
       "cfprApAaaSshAuthData": cfprApAaaSshAuthData,
       "cfprApAaaSshAuthOldStrType": cfprApAaaSshAuthOldStrType,
       "cfprApAaaSshAuthStrType": cfprApAaaSshAuthStrType,
       "cfprApAaaTacacsPlusEpTable": cfprApAaaTacacsPlusEpTable,
       "cfprApAaaTacacsPlusEpEntry": cfprApAaaTacacsPlusEpEntry,
       "cfprApAaaTacacsPlusEpInstanceId": cfprApAaaTacacsPlusEpInstanceId,
       "cfprApAaaTacacsPlusEpDn": cfprApAaaTacacsPlusEpDn,
       "cfprApAaaTacacsPlusEpRn": cfprApAaaTacacsPlusEpRn,
       "cfprApAaaTacacsPlusEpDescr": cfprApAaaTacacsPlusEpDescr,
       "cfprApAaaTacacsPlusEpFsmDescr": cfprApAaaTacacsPlusEpFsmDescr,
       "cfprApAaaTacacsPlusEpFsmPrev": cfprApAaaTacacsPlusEpFsmPrev,
       "cfprApAaaTacacsPlusEpFsmProgr": cfprApAaaTacacsPlusEpFsmProgr,
       "cfprApAaaTacacsPlusEpFsmRmtInvErrCode": cfprApAaaTacacsPlusEpFsmRmtInvErrCode,
       "cfprApAaaTacacsPlusEpFsmRmtInvErrDescr": cfprApAaaTacacsPlusEpFsmRmtInvErrDescr,
       "cfprApAaaTacacsPlusEpFsmRmtInvRslt": cfprApAaaTacacsPlusEpFsmRmtInvRslt,
       "cfprApAaaTacacsPlusEpFsmStageDescr": cfprApAaaTacacsPlusEpFsmStageDescr,
       "cfprApAaaTacacsPlusEpFsmStamp": cfprApAaaTacacsPlusEpFsmStamp,
       "cfprApAaaTacacsPlusEpFsmStatus": cfprApAaaTacacsPlusEpFsmStatus,
       "cfprApAaaTacacsPlusEpFsmTry": cfprApAaaTacacsPlusEpFsmTry,
       "cfprApAaaTacacsPlusEpIntId": cfprApAaaTacacsPlusEpIntId,
       "cfprApAaaTacacsPlusEpName": cfprApAaaTacacsPlusEpName,
       "cfprApAaaTacacsPlusEpPolicyLevel": cfprApAaaTacacsPlusEpPolicyLevel,
       "cfprApAaaTacacsPlusEpPolicyOwner": cfprApAaaTacacsPlusEpPolicyOwner,
       "cfprApAaaTacacsPlusEpRetries": cfprApAaaTacacsPlusEpRetries,
       "cfprApAaaTacacsPlusEpTimeout": cfprApAaaTacacsPlusEpTimeout,
       "cfprApAaaTacacsPlusEpFsmTable": cfprApAaaTacacsPlusEpFsmTable,
       "cfprApAaaTacacsPlusEpFsmEntry": cfprApAaaTacacsPlusEpFsmEntry,
       "cfprApAaaTacacsPlusEpFsmInstanceId": cfprApAaaTacacsPlusEpFsmInstanceId,
       "cfprApAaaTacacsPlusEpFsmDn": cfprApAaaTacacsPlusEpFsmDn,
       "cfprApAaaTacacsPlusEpFsmRn": cfprApAaaTacacsPlusEpFsmRn,
       "cfprApAaaTacacsPlusEpFsmCompletionTime": cfprApAaaTacacsPlusEpFsmCompletionTime,
       "cfprApAaaTacacsPlusEpFsmCurrentFsm": cfprApAaaTacacsPlusEpFsmCurrentFsm,
       "cfprApAaaTacacsPlusEpFsmDescrData": cfprApAaaTacacsPlusEpFsmDescrData,
       "cfprApAaaTacacsPlusEpFsmFsmStatus": cfprApAaaTacacsPlusEpFsmFsmStatus,
       "cfprApAaaTacacsPlusEpFsmProgress": cfprApAaaTacacsPlusEpFsmProgress,
       "cfprApAaaTacacsPlusEpFsmRmtErrCode": cfprApAaaTacacsPlusEpFsmRmtErrCode,
       "cfprApAaaTacacsPlusEpFsmRmtErrDescr": cfprApAaaTacacsPlusEpFsmRmtErrDescr,
       "cfprApAaaTacacsPlusEpFsmRmtRslt": cfprApAaaTacacsPlusEpFsmRmtRslt,
       "cfprApAaaTacacsPlusEpFsmStageTable": cfprApAaaTacacsPlusEpFsmStageTable,
       "cfprApAaaTacacsPlusEpFsmStageEntry": cfprApAaaTacacsPlusEpFsmStageEntry,
       "cfprApAaaTacacsPlusEpFsmStageInstanceId": cfprApAaaTacacsPlusEpFsmStageInstanceId,
       "cfprApAaaTacacsPlusEpFsmStageDn": cfprApAaaTacacsPlusEpFsmStageDn,
       "cfprApAaaTacacsPlusEpFsmStageRn": cfprApAaaTacacsPlusEpFsmStageRn,
       "cfprApAaaTacacsPlusEpFsmStageDescrData": cfprApAaaTacacsPlusEpFsmStageDescrData,
       "cfprApAaaTacacsPlusEpFsmStageLastUpdateTime": cfprApAaaTacacsPlusEpFsmStageLastUpdateTime,
       "cfprApAaaTacacsPlusEpFsmStageName": cfprApAaaTacacsPlusEpFsmStageName,
       "cfprApAaaTacacsPlusEpFsmStageOrder": cfprApAaaTacacsPlusEpFsmStageOrder,
       "cfprApAaaTacacsPlusEpFsmStageRetry": cfprApAaaTacacsPlusEpFsmStageRetry,
       "cfprApAaaTacacsPlusEpFsmStageStageStatus": cfprApAaaTacacsPlusEpFsmStageStageStatus,
       "cfprApAaaTacacsPlusProviderTable": cfprApAaaTacacsPlusProviderTable,
       "cfprApAaaTacacsPlusProviderEntry": cfprApAaaTacacsPlusProviderEntry,
       "cfprApAaaTacacsPlusProviderInstanceId": cfprApAaaTacacsPlusProviderInstanceId,
       "cfprApAaaTacacsPlusProviderDn": cfprApAaaTacacsPlusProviderDn,
       "cfprApAaaTacacsPlusProviderRn": cfprApAaaTacacsPlusProviderRn,
       "cfprApAaaTacacsPlusProviderDescr": cfprApAaaTacacsPlusProviderDescr,
       "cfprApAaaTacacsPlusProviderEncKey": cfprApAaaTacacsPlusProviderEncKey,
       "cfprApAaaTacacsPlusProviderKey": cfprApAaaTacacsPlusProviderKey,
       "cfprApAaaTacacsPlusProviderKeySet": cfprApAaaTacacsPlusProviderKeySet,
       "cfprApAaaTacacsPlusProviderName": cfprApAaaTacacsPlusProviderName,
       "cfprApAaaTacacsPlusProviderOrder": cfprApAaaTacacsPlusProviderOrder,
       "cfprApAaaTacacsPlusProviderPort": cfprApAaaTacacsPlusProviderPort,
       "cfprApAaaTacacsPlusProviderRetries": cfprApAaaTacacsPlusProviderRetries,
       "cfprApAaaTacacsPlusProviderTimeout": cfprApAaaTacacsPlusProviderTimeout,
       "cfprApAaaUserTable": cfprApAaaUserTable,
       "cfprApAaaUserEntry": cfprApAaaUserEntry,
       "cfprApAaaUserInstanceId": cfprApAaaUserInstanceId,
       "cfprApAaaUserDn": cfprApAaaUserDn,
       "cfprApAaaUserRn": cfprApAaaUserRn,
       "cfprApAaaUserAccountStatus": cfprApAaaUserAccountStatus,
       "cfprApAaaUserClearPwdHistory": cfprApAaaUserClearPwdHistory,
       "cfprApAaaUserConfigState": cfprApAaaUserConfigState,
       "cfprApAaaUserConfigStatusMessage": cfprApAaaUserConfigStatusMessage,
       "cfprApAaaUserDescr": cfprApAaaUserDescr,
       "cfprApAaaUserEmail": cfprApAaaUserEmail,
       "cfprApAaaUserEncPwd": cfprApAaaUserEncPwd,
       "cfprApAaaUserEncPwdSet": cfprApAaaUserEncPwdSet,
       "cfprApAaaUserExpiration": cfprApAaaUserExpiration,
       "cfprApAaaUserExpires": cfprApAaaUserExpires,
       "cfprApAaaUserFirstName": cfprApAaaUserFirstName,
       "cfprApAaaUserLastName": cfprApAaaUserLastName,
       "cfprApAaaUserName": cfprApAaaUserName,
       "cfprApAaaUserPhone": cfprApAaaUserPhone,
       "cfprApAaaUserPriv": cfprApAaaUserPriv,
       "cfprApAaaUserPwd": cfprApAaaUserPwd,
       "cfprApAaaUserPwdSet": cfprApAaaUserPwdSet,
       "cfprApAaaUserDataTable": cfprApAaaUserDataTable,
       "cfprApAaaUserDataEntry": cfprApAaaUserDataEntry,
       "cfprApAaaUserDataInstanceId": cfprApAaaUserDataInstanceId,
       "cfprApAaaUserDataDn": cfprApAaaUserDataDn,
       "cfprApAaaUserDataRn": cfprApAaaUserDataRn,
       "cfprApAaaUserDataDescr": cfprApAaaUserDataDescr,
       "cfprApAaaUserDataIntId": cfprApAaaUserDataIntId,
       "cfprApAaaUserDataName": cfprApAaaUserDataName,
       "cfprApAaaUserDataPolicyLevel": cfprApAaaUserDataPolicyLevel,
       "cfprApAaaUserDataPolicyOwner": cfprApAaaUserDataPolicyOwner,
       "cfprApAaaUserDataPwdChangeCount": cfprApAaaUserDataPwdChangeCount,
       "cfprApAaaUserDataPwdChangeIntervalBegin": cfprApAaaUserDataPwdChangeIntervalBegin,
       "cfprApAaaUserDataPwdChangedDate": cfprApAaaUserDataPwdChangedDate,
       "cfprApAaaUserDataPwdHistory": cfprApAaaUserDataPwdHistory,
       "cfprApAaaUserEpTable": cfprApAaaUserEpTable,
       "cfprApAaaUserEpEntry": cfprApAaaUserEpEntry,
       "cfprApAaaUserEpInstanceId": cfprApAaaUserEpInstanceId,
       "cfprApAaaUserEpDn": cfprApAaaUserEpDn,
       "cfprApAaaUserEpRn": cfprApAaaUserEpRn,
       "cfprApAaaUserEpDescr": cfprApAaaUserEpDescr,
       "cfprApAaaUserEpFsmDescr": cfprApAaaUserEpFsmDescr,
       "cfprApAaaUserEpFsmPrev": cfprApAaaUserEpFsmPrev,
       "cfprApAaaUserEpFsmProgr": cfprApAaaUserEpFsmProgr,
       "cfprApAaaUserEpFsmRmtInvErrCode": cfprApAaaUserEpFsmRmtInvErrCode,
       "cfprApAaaUserEpFsmRmtInvErrDescr": cfprApAaaUserEpFsmRmtInvErrDescr,
       "cfprApAaaUserEpFsmRmtInvRslt": cfprApAaaUserEpFsmRmtInvRslt,
       "cfprApAaaUserEpFsmStageDescr": cfprApAaaUserEpFsmStageDescr,
       "cfprApAaaUserEpFsmStamp": cfprApAaaUserEpFsmStamp,
       "cfprApAaaUserEpFsmStatus": cfprApAaaUserEpFsmStatus,
       "cfprApAaaUserEpFsmTry": cfprApAaaUserEpFsmTry,
       "cfprApAaaUserEpIntId": cfprApAaaUserEpIntId,
       "cfprApAaaUserEpMaxLoginAttempts": cfprApAaaUserEpMaxLoginAttempts,
       "cfprApAaaUserEpMinPwdLength": cfprApAaaUserEpMinPwdLength,
       "cfprApAaaUserEpName": cfprApAaaUserEpName,
       "cfprApAaaUserEpPolicyLevel": cfprApAaaUserEpPolicyLevel,
       "cfprApAaaUserEpPolicyOwner": cfprApAaaUserEpPolicyOwner,
       "cfprApAaaUserEpPwdStrengthCheck": cfprApAaaUserEpPwdStrengthCheck,
       "cfprApAaaUserEpUserAccountUnlockTime": cfprApAaaUserEpUserAccountUnlockTime,
       "cfprApAaaUserEpFsmTable": cfprApAaaUserEpFsmTable,
       "cfprApAaaUserEpFsmEntry": cfprApAaaUserEpFsmEntry,
       "cfprApAaaUserEpFsmInstanceId": cfprApAaaUserEpFsmInstanceId,
       "cfprApAaaUserEpFsmDn": cfprApAaaUserEpFsmDn,
       "cfprApAaaUserEpFsmRn": cfprApAaaUserEpFsmRn,
       "cfprApAaaUserEpFsmCompletionTime": cfprApAaaUserEpFsmCompletionTime,
       "cfprApAaaUserEpFsmCurrentFsm": cfprApAaaUserEpFsmCurrentFsm,
       "cfprApAaaUserEpFsmDescrData": cfprApAaaUserEpFsmDescrData,
       "cfprApAaaUserEpFsmFsmStatus": cfprApAaaUserEpFsmFsmStatus,
       "cfprApAaaUserEpFsmProgress": cfprApAaaUserEpFsmProgress,
       "cfprApAaaUserEpFsmRmtErrCode": cfprApAaaUserEpFsmRmtErrCode,
       "cfprApAaaUserEpFsmRmtErrDescr": cfprApAaaUserEpFsmRmtErrDescr,
       "cfprApAaaUserEpFsmRmtRslt": cfprApAaaUserEpFsmRmtRslt,
       "cfprApAaaUserEpFsmStageTable": cfprApAaaUserEpFsmStageTable,
       "cfprApAaaUserEpFsmStageEntry": cfprApAaaUserEpFsmStageEntry,
       "cfprApAaaUserEpFsmStageInstanceId": cfprApAaaUserEpFsmStageInstanceId,
       "cfprApAaaUserEpFsmStageDn": cfprApAaaUserEpFsmStageDn,
       "cfprApAaaUserEpFsmStageRn": cfprApAaaUserEpFsmStageRn,
       "cfprApAaaUserEpFsmStageDescrData": cfprApAaaUserEpFsmStageDescrData,
       "cfprApAaaUserEpFsmStageLastUpdateTime": cfprApAaaUserEpFsmStageLastUpdateTime,
       "cfprApAaaUserEpFsmStageName": cfprApAaaUserEpFsmStageName,
       "cfprApAaaUserEpFsmStageOrder": cfprApAaaUserEpFsmStageOrder,
       "cfprApAaaUserEpFsmStageRetry": cfprApAaaUserEpFsmStageRetry,
       "cfprApAaaUserEpFsmStageStageStatus": cfprApAaaUserEpFsmStageStageStatus,
       "cfprApAaaUserEpFsmTaskTable": cfprApAaaUserEpFsmTaskTable,
       "cfprApAaaUserEpFsmTaskEntry": cfprApAaaUserEpFsmTaskEntry,
       "cfprApAaaUserEpFsmTaskInstanceId": cfprApAaaUserEpFsmTaskInstanceId,
       "cfprApAaaUserEpFsmTaskDn": cfprApAaaUserEpFsmTaskDn,
       "cfprApAaaUserEpFsmTaskRn": cfprApAaaUserEpFsmTaskRn,
       "cfprApAaaUserEpFsmTaskCompletion": cfprApAaaUserEpFsmTaskCompletion,
       "cfprApAaaUserEpFsmTaskFlags": cfprApAaaUserEpFsmTaskFlags,
       "cfprApAaaUserEpFsmTaskItem": cfprApAaaUserEpFsmTaskItem,
       "cfprApAaaUserEpFsmTaskSeqId": cfprApAaaUserEpFsmTaskSeqId,
       "cfprApAaaUserLocaleTable": cfprApAaaUserLocaleTable,
       "cfprApAaaUserLocaleEntry": cfprApAaaUserLocaleEntry,
       "cfprApAaaUserLocaleInstanceId": cfprApAaaUserLocaleInstanceId,
       "cfprApAaaUserLocaleDn": cfprApAaaUserLocaleDn,
       "cfprApAaaUserLocaleRn": cfprApAaaUserLocaleRn,
       "cfprApAaaUserLocaleConfigState": cfprApAaaUserLocaleConfigState,
       "cfprApAaaUserLocaleConfigStatusMessage": cfprApAaaUserLocaleConfigStatusMessage,
       "cfprApAaaUserLocaleDescr": cfprApAaaUserLocaleDescr,
       "cfprApAaaUserLocaleName": cfprApAaaUserLocaleName,
       "cfprApAaaUserRoleTable": cfprApAaaUserRoleTable,
       "cfprApAaaUserRoleEntry": cfprApAaaUserRoleEntry,
       "cfprApAaaUserRoleInstanceId": cfprApAaaUserRoleInstanceId,
       "cfprApAaaUserRoleDn": cfprApAaaUserRoleDn,
       "cfprApAaaUserRoleRn": cfprApAaaUserRoleRn,
       "cfprApAaaUserRoleConfigState": cfprApAaaUserRoleConfigState,
       "cfprApAaaUserRoleConfigStatusMessage": cfprApAaaUserRoleConfigStatusMessage,
       "cfprApAaaUserRoleDescr": cfprApAaaUserRoleDescr,
       "cfprApAaaUserRoleName": cfprApAaaUserRoleName,
       "cfprApAaaWebLoginTable": cfprApAaaWebLoginTable,
       "cfprApAaaWebLoginEntry": cfprApAaaWebLoginEntry,
       "cfprApAaaWebLoginInstanceId": cfprApAaaWebLoginInstanceId,
       "cfprApAaaWebLoginDn": cfprApAaaWebLoginDn,
       "cfprApAaaWebLoginRn": cfprApAaaWebLoginRn,
       "cfprApAaaWebLoginDescr": cfprApAaaWebLoginDescr,
       "cfprApAaaWebLoginId": cfprApAaaWebLoginId,
       "cfprApAaaWebLoginIntId": cfprApAaaWebLoginIntId,
       "cfprApAaaWebLoginLocalHost": cfprApAaaWebLoginLocalHost,
       "cfprApAaaWebLoginName": cfprApAaaWebLoginName,
       "cfprApAaaWebLoginPolicyLevel": cfprApAaaWebLoginPolicyLevel,
       "cfprApAaaWebLoginPolicyOwner": cfprApAaaWebLoginPolicyOwner,
       "cfprApAaaWebLoginRemoteHost": cfprApAaaWebLoginRemoteHost,
       "cfprApAaaWebLoginSession": cfprApAaaWebLoginSession,
       "cfprApAaaWebLoginSwitchId": cfprApAaaWebLoginSwitchId}
)
