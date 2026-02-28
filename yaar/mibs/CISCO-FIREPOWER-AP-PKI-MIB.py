# SNMP MIB module (CISCO-FIREPOWER-AP-PKI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-PKI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:22:06 2026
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
 CfprApConditionRemoteInvRslt,
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus,
 CfprApPkiCertStatus,
 CfprApPkiEpFsmCurrentFsm,
 CfprApPkiEpFsmStageName,
 CfprApPkiEpFsmTaskItem,
 CfprApPkiKeyringState,
 CfprApPkiModulus,
 CfprApPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApAaaConfigState",
    "CfprApConditionRemoteInvRslt",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApPkiCertStatus",
    "CfprApPkiEpFsmCurrentFsm",
    "CfprApPkiEpFsmStageName",
    "CfprApPkiEpFsmTaskItem",
    "CfprApPkiKeyringState",
    "CfprApPkiModulus",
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

cfprApPkiObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61)
)
if mibBuilder.loadTexts:
    cfprApPkiObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApPkiObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApPkiObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApPkiObjects.setDescription("MIB representation of the Cisco Firepower PKI management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApPkiCertReqTable_Object = MibTable
cfprApPkiCertReqTable = _CfprApPkiCertReqTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1)
)
if mibBuilder.loadTexts:
    cfprApPkiCertReqTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqTable.setDescription("Cisco Firepower pki:CertReq managed object table")
_CfprApPkiCertReqEntry_Object = MibTableRow
cfprApPkiCertReqEntry = _CfprApPkiCertReqEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1)
)
cfprApPkiCertReqEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PKI-MIB", "cfprApPkiCertReqInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApPkiCertReqEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqEntry.setDescription("Entry for the cfprApPkiCertReqTable table.")
_CfprApPkiCertReqInstanceId_Type = CfprApManagedObjectId
_CfprApPkiCertReqInstanceId_Object = MibTableColumn
cfprApPkiCertReqInstanceId = _CfprApPkiCertReqInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 1),
    _CfprApPkiCertReqInstanceId_Type()
)
cfprApPkiCertReqInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApPkiCertReqInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApPkiCertReqDn_Type = CfprApManagedObjectDn
_CfprApPkiCertReqDn_Object = MibTableColumn
cfprApPkiCertReqDn = _CfprApPkiCertReqDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 2),
    _CfprApPkiCertReqDn_Type()
)
cfprApPkiCertReqDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqDn.setDescription("Cisco Firepower pki:CertReq:dn managed object property")
_CfprApPkiCertReqRn_Type = SnmpAdminString
_CfprApPkiCertReqRn_Object = MibTableColumn
cfprApPkiCertReqRn = _CfprApPkiCertReqRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 3),
    _CfprApPkiCertReqRn_Type()
)
cfprApPkiCertReqRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqRn.setDescription("Cisco Firepower pki:CertReq:rn managed object property")
_CfprApPkiCertReqCountry_Type = SnmpAdminString
_CfprApPkiCertReqCountry_Object = MibTableColumn
cfprApPkiCertReqCountry = _CfprApPkiCertReqCountry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 4),
    _CfprApPkiCertReqCountry_Type()
)
cfprApPkiCertReqCountry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqCountry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqCountry.setDescription("Cisco Firepower pki:CertReq:country managed object property")
_CfprApPkiCertReqDns_Type = SnmpAdminString
_CfprApPkiCertReqDns_Object = MibTableColumn
cfprApPkiCertReqDns = _CfprApPkiCertReqDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 5),
    _CfprApPkiCertReqDns_Type()
)
cfprApPkiCertReqDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqDns.setDescription("Cisco Firepower pki:CertReq:dns managed object property")
_CfprApPkiCertReqEmail_Type = SnmpAdminString
_CfprApPkiCertReqEmail_Object = MibTableColumn
cfprApPkiCertReqEmail = _CfprApPkiCertReqEmail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 6),
    _CfprApPkiCertReqEmail_Type()
)
cfprApPkiCertReqEmail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqEmail.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqEmail.setDescription("Cisco Firepower pki:CertReq:email managed object property")
_CfprApPkiCertReqIp_Type = InetAddressIPv4
_CfprApPkiCertReqIp_Object = MibTableColumn
cfprApPkiCertReqIp = _CfprApPkiCertReqIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 7),
    _CfprApPkiCertReqIp_Type()
)
cfprApPkiCertReqIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIp.setDescription("Cisco Firepower pki:CertReq:ip managed object property")
_CfprApPkiCertReqIpA_Type = InetAddressIPv4
_CfprApPkiCertReqIpA_Object = MibTableColumn
cfprApPkiCertReqIpA = _CfprApPkiCertReqIpA_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 8),
    _CfprApPkiCertReqIpA_Type()
)
cfprApPkiCertReqIpA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpA.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpA.setDescription("Cisco Firepower pki:CertReq:ipA managed object property")
_CfprApPkiCertReqIpB_Type = InetAddressIPv4
_CfprApPkiCertReqIpB_Object = MibTableColumn
cfprApPkiCertReqIpB = _CfprApPkiCertReqIpB_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 9),
    _CfprApPkiCertReqIpB_Type()
)
cfprApPkiCertReqIpB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpB.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpB.setDescription("Cisco Firepower pki:CertReq:ipB managed object property")
_CfprApPkiCertReqIpv6_Type = InetAddressIPv6
_CfprApPkiCertReqIpv6_Object = MibTableColumn
cfprApPkiCertReqIpv6 = _CfprApPkiCertReqIpv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 10),
    _CfprApPkiCertReqIpv6_Type()
)
cfprApPkiCertReqIpv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpv6.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpv6.setDescription("Cisco Firepower pki:CertReq:ipv6 managed object property")
_CfprApPkiCertReqIpv6A_Type = InetAddressIPv6
_CfprApPkiCertReqIpv6A_Object = MibTableColumn
cfprApPkiCertReqIpv6A = _CfprApPkiCertReqIpv6A_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 11),
    _CfprApPkiCertReqIpv6A_Type()
)
cfprApPkiCertReqIpv6A.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpv6A.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpv6A.setDescription("Cisco Firepower pki:CertReq:ipv6A managed object property")
_CfprApPkiCertReqIpv6B_Type = InetAddressIPv6
_CfprApPkiCertReqIpv6B_Object = MibTableColumn
cfprApPkiCertReqIpv6B = _CfprApPkiCertReqIpv6B_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 12),
    _CfprApPkiCertReqIpv6B_Type()
)
cfprApPkiCertReqIpv6B.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpv6B.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqIpv6B.setDescription("Cisco Firepower pki:CertReq:ipv6B managed object property")
_CfprApPkiCertReqLocality_Type = SnmpAdminString
_CfprApPkiCertReqLocality_Object = MibTableColumn
cfprApPkiCertReqLocality = _CfprApPkiCertReqLocality_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 13),
    _CfprApPkiCertReqLocality_Type()
)
cfprApPkiCertReqLocality.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqLocality.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqLocality.setDescription("Cisco Firepower pki:CertReq:locality managed object property")
_CfprApPkiCertReqOrgName_Type = SnmpAdminString
_CfprApPkiCertReqOrgName_Object = MibTableColumn
cfprApPkiCertReqOrgName = _CfprApPkiCertReqOrgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 14),
    _CfprApPkiCertReqOrgName_Type()
)
cfprApPkiCertReqOrgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqOrgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqOrgName.setDescription("Cisco Firepower pki:CertReq:orgName managed object property")
_CfprApPkiCertReqOrgUnitName_Type = SnmpAdminString
_CfprApPkiCertReqOrgUnitName_Object = MibTableColumn
cfprApPkiCertReqOrgUnitName = _CfprApPkiCertReqOrgUnitName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 15),
    _CfprApPkiCertReqOrgUnitName_Type()
)
cfprApPkiCertReqOrgUnitName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqOrgUnitName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqOrgUnitName.setDescription("Cisco Firepower pki:CertReq:orgUnitName managed object property")
_CfprApPkiCertReqPwd_Type = SnmpAdminString
_CfprApPkiCertReqPwd_Object = MibTableColumn
cfprApPkiCertReqPwd = _CfprApPkiCertReqPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 16),
    _CfprApPkiCertReqPwd_Type()
)
cfprApPkiCertReqPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqPwd.setDescription("Cisco Firepower pki:CertReq:pwd managed object property")
_CfprApPkiCertReqReq_Type = SnmpAdminString
_CfprApPkiCertReqReq_Object = MibTableColumn
cfprApPkiCertReqReq = _CfprApPkiCertReqReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 17),
    _CfprApPkiCertReqReq_Type()
)
cfprApPkiCertReqReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqReq.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqReq.setDescription("Cisco Firepower pki:CertReq:req managed object property")
_CfprApPkiCertReqState_Type = SnmpAdminString
_CfprApPkiCertReqState_Object = MibTableColumn
cfprApPkiCertReqState = _CfprApPkiCertReqState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 18),
    _CfprApPkiCertReqState_Type()
)
cfprApPkiCertReqState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqState.setDescription("Cisco Firepower pki:CertReq:state managed object property")
_CfprApPkiCertReqSubjName_Type = SnmpAdminString
_CfprApPkiCertReqSubjName_Object = MibTableColumn
cfprApPkiCertReqSubjName = _CfprApPkiCertReqSubjName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 1, 1, 19),
    _CfprApPkiCertReqSubjName_Type()
)
cfprApPkiCertReqSubjName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiCertReqSubjName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiCertReqSubjName.setDescription("Cisco Firepower pki:CertReq:subjName managed object property")
_CfprApPkiEpTable_Object = MibTable
cfprApPkiEpTable = _CfprApPkiEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2)
)
if mibBuilder.loadTexts:
    cfprApPkiEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpTable.setDescription("Cisco Firepower pki:Ep managed object table")
_CfprApPkiEpEntry_Object = MibTableRow
cfprApPkiEpEntry = _CfprApPkiEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1)
)
cfprApPkiEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PKI-MIB", "cfprApPkiEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApPkiEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpEntry.setDescription("Entry for the cfprApPkiEpTable table.")
_CfprApPkiEpInstanceId_Type = CfprApManagedObjectId
_CfprApPkiEpInstanceId_Object = MibTableColumn
cfprApPkiEpInstanceId = _CfprApPkiEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 1),
    _CfprApPkiEpInstanceId_Type()
)
cfprApPkiEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApPkiEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApPkiEpDn_Type = CfprApManagedObjectDn
_CfprApPkiEpDn_Object = MibTableColumn
cfprApPkiEpDn = _CfprApPkiEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 2),
    _CfprApPkiEpDn_Type()
)
cfprApPkiEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpDn.setDescription("Cisco Firepower pki:Ep:dn managed object property")
_CfprApPkiEpRn_Type = SnmpAdminString
_CfprApPkiEpRn_Object = MibTableColumn
cfprApPkiEpRn = _CfprApPkiEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 3),
    _CfprApPkiEpRn_Type()
)
cfprApPkiEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpRn.setDescription("Cisco Firepower pki:Ep:rn managed object property")
_CfprApPkiEpDescr_Type = SnmpAdminString
_CfprApPkiEpDescr_Object = MibTableColumn
cfprApPkiEpDescr = _CfprApPkiEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 4),
    _CfprApPkiEpDescr_Type()
)
cfprApPkiEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpDescr.setDescription("Cisco Firepower pki:Ep:descr managed object property")
_CfprApPkiEpFsmDescr_Type = SnmpAdminString
_CfprApPkiEpFsmDescr_Object = MibTableColumn
cfprApPkiEpFsmDescr = _CfprApPkiEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 5),
    _CfprApPkiEpFsmDescr_Type()
)
cfprApPkiEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmDescr.setDescription("Cisco Firepower pki:Ep:fsmDescr managed object property")
_CfprApPkiEpFsmPrev_Type = SnmpAdminString
_CfprApPkiEpFsmPrev_Object = MibTableColumn
cfprApPkiEpFsmPrev = _CfprApPkiEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 6),
    _CfprApPkiEpFsmPrev_Type()
)
cfprApPkiEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmPrev.setDescription("Cisco Firepower pki:Ep:fsmPrev managed object property")
_CfprApPkiEpFsmProgr_Type = Gauge32
_CfprApPkiEpFsmProgr_Object = MibTableColumn
cfprApPkiEpFsmProgr = _CfprApPkiEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 7),
    _CfprApPkiEpFsmProgr_Type()
)
cfprApPkiEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmProgr.setDescription("Cisco Firepower pki:Ep:fsmProgr managed object property")
_CfprApPkiEpFsmRmtInvErrCode_Type = Gauge32
_CfprApPkiEpFsmRmtInvErrCode_Object = MibTableColumn
cfprApPkiEpFsmRmtInvErrCode = _CfprApPkiEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 8),
    _CfprApPkiEpFsmRmtInvErrCode_Type()
)
cfprApPkiEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtInvErrCode.setDescription("Cisco Firepower pki:Ep:fsmRmtInvErrCode managed object property")
_CfprApPkiEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApPkiEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprApPkiEpFsmRmtInvErrDescr = _CfprApPkiEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 9),
    _CfprApPkiEpFsmRmtInvErrDescr_Type()
)
cfprApPkiEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtInvErrDescr.setDescription("Cisco Firepower pki:Ep:fsmRmtInvErrDescr managed object property")
_CfprApPkiEpFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApPkiEpFsmRmtInvRslt_Object = MibTableColumn
cfprApPkiEpFsmRmtInvRslt = _CfprApPkiEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 10),
    _CfprApPkiEpFsmRmtInvRslt_Type()
)
cfprApPkiEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtInvRslt.setDescription("Cisco Firepower pki:Ep:fsmRmtInvRslt managed object property")
_CfprApPkiEpFsmStageDescr_Type = SnmpAdminString
_CfprApPkiEpFsmStageDescr_Object = MibTableColumn
cfprApPkiEpFsmStageDescr = _CfprApPkiEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 11),
    _CfprApPkiEpFsmStageDescr_Type()
)
cfprApPkiEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageDescr.setDescription("Cisco Firepower pki:Ep:fsmStageDescr managed object property")
_CfprApPkiEpFsmStamp_Type = DateAndTime
_CfprApPkiEpFsmStamp_Object = MibTableColumn
cfprApPkiEpFsmStamp = _CfprApPkiEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 12),
    _CfprApPkiEpFsmStamp_Type()
)
cfprApPkiEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStamp.setDescription("Cisco Firepower pki:Ep:fsmStamp managed object property")
_CfprApPkiEpFsmStatus_Type = SnmpAdminString
_CfprApPkiEpFsmStatus_Object = MibTableColumn
cfprApPkiEpFsmStatus = _CfprApPkiEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 13),
    _CfprApPkiEpFsmStatus_Type()
)
cfprApPkiEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStatus.setDescription("Cisco Firepower pki:Ep:fsmStatus managed object property")
_CfprApPkiEpFsmTry_Type = Gauge32
_CfprApPkiEpFsmTry_Object = MibTableColumn
cfprApPkiEpFsmTry = _CfprApPkiEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 14),
    _CfprApPkiEpFsmTry_Type()
)
cfprApPkiEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTry.setDescription("Cisco Firepower pki:Ep:fsmTry managed object property")
_CfprApPkiEpIntId_Type = SnmpAdminString
_CfprApPkiEpIntId_Object = MibTableColumn
cfprApPkiEpIntId = _CfprApPkiEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 15),
    _CfprApPkiEpIntId_Type()
)
cfprApPkiEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpIntId.setDescription("Cisco Firepower pki:Ep:intId managed object property")
_CfprApPkiEpName_Type = SnmpAdminString
_CfprApPkiEpName_Object = MibTableColumn
cfprApPkiEpName = _CfprApPkiEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 16),
    _CfprApPkiEpName_Type()
)
cfprApPkiEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpName.setDescription("Cisco Firepower pki:Ep:name managed object property")
_CfprApPkiEpPolicyLevel_Type = Gauge32
_CfprApPkiEpPolicyLevel_Object = MibTableColumn
cfprApPkiEpPolicyLevel = _CfprApPkiEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 17),
    _CfprApPkiEpPolicyLevel_Type()
)
cfprApPkiEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpPolicyLevel.setDescription("Cisco Firepower pki:Ep:policyLevel managed object property")
_CfprApPkiEpPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApPkiEpPolicyOwner_Object = MibTableColumn
cfprApPkiEpPolicyOwner = _CfprApPkiEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 2, 1, 18),
    _CfprApPkiEpPolicyOwner_Type()
)
cfprApPkiEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpPolicyOwner.setDescription("Cisco Firepower pki:Ep:policyOwner managed object property")
_CfprApPkiEpFsmTable_Object = MibTable
cfprApPkiEpFsmTable = _CfprApPkiEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3)
)
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTable.setDescription("Cisco Firepower pki:EpFsm managed object table")
_CfprApPkiEpFsmEntry_Object = MibTableRow
cfprApPkiEpFsmEntry = _CfprApPkiEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1)
)
cfprApPkiEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PKI-MIB", "cfprApPkiEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApPkiEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmEntry.setDescription("Entry for the cfprApPkiEpFsmTable table.")
_CfprApPkiEpFsmInstanceId_Type = CfprApManagedObjectId
_CfprApPkiEpFsmInstanceId_Object = MibTableColumn
cfprApPkiEpFsmInstanceId = _CfprApPkiEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 1),
    _CfprApPkiEpFsmInstanceId_Type()
)
cfprApPkiEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApPkiEpFsmDn_Type = CfprApManagedObjectDn
_CfprApPkiEpFsmDn_Object = MibTableColumn
cfprApPkiEpFsmDn = _CfprApPkiEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 2),
    _CfprApPkiEpFsmDn_Type()
)
cfprApPkiEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmDn.setDescription("Cisco Firepower pki:EpFsm:dn managed object property")
_CfprApPkiEpFsmRn_Type = SnmpAdminString
_CfprApPkiEpFsmRn_Object = MibTableColumn
cfprApPkiEpFsmRn = _CfprApPkiEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 3),
    _CfprApPkiEpFsmRn_Type()
)
cfprApPkiEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRn.setDescription("Cisco Firepower pki:EpFsm:rn managed object property")
_CfprApPkiEpFsmCompletionTime_Type = DateAndTime
_CfprApPkiEpFsmCompletionTime_Object = MibTableColumn
cfprApPkiEpFsmCompletionTime = _CfprApPkiEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 4),
    _CfprApPkiEpFsmCompletionTime_Type()
)
cfprApPkiEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmCompletionTime.setDescription("Cisco Firepower pki:EpFsm:completionTime managed object property")
_CfprApPkiEpFsmCurrentFsm_Type = CfprApPkiEpFsmCurrentFsm
_CfprApPkiEpFsmCurrentFsm_Object = MibTableColumn
cfprApPkiEpFsmCurrentFsm = _CfprApPkiEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 5),
    _CfprApPkiEpFsmCurrentFsm_Type()
)
cfprApPkiEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmCurrentFsm.setDescription("Cisco Firepower pki:EpFsm:currentFsm managed object property")
_CfprApPkiEpFsmDescrData_Type = SnmpAdminString
_CfprApPkiEpFsmDescrData_Object = MibTableColumn
cfprApPkiEpFsmDescrData = _CfprApPkiEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 6),
    _CfprApPkiEpFsmDescrData_Type()
)
cfprApPkiEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmDescrData.setDescription("Cisco Firepower pki:EpFsm:descr managed object property")
_CfprApPkiEpFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApPkiEpFsmFsmStatus_Object = MibTableColumn
cfprApPkiEpFsmFsmStatus = _CfprApPkiEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 7),
    _CfprApPkiEpFsmFsmStatus_Type()
)
cfprApPkiEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmFsmStatus.setDescription("Cisco Firepower pki:EpFsm:fsmStatus managed object property")
_CfprApPkiEpFsmProgress_Type = Gauge32
_CfprApPkiEpFsmProgress_Object = MibTableColumn
cfprApPkiEpFsmProgress = _CfprApPkiEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 8),
    _CfprApPkiEpFsmProgress_Type()
)
cfprApPkiEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmProgress.setDescription("Cisco Firepower pki:EpFsm:progress managed object property")
_CfprApPkiEpFsmRmtErrCode_Type = Gauge32
_CfprApPkiEpFsmRmtErrCode_Object = MibTableColumn
cfprApPkiEpFsmRmtErrCode = _CfprApPkiEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 9),
    _CfprApPkiEpFsmRmtErrCode_Type()
)
cfprApPkiEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtErrCode.setDescription("Cisco Firepower pki:EpFsm:rmtErrCode managed object property")
_CfprApPkiEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprApPkiEpFsmRmtErrDescr_Object = MibTableColumn
cfprApPkiEpFsmRmtErrDescr = _CfprApPkiEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 10),
    _CfprApPkiEpFsmRmtErrDescr_Type()
)
cfprApPkiEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtErrDescr.setDescription("Cisco Firepower pki:EpFsm:rmtErrDescr managed object property")
_CfprApPkiEpFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApPkiEpFsmRmtRslt_Object = MibTableColumn
cfprApPkiEpFsmRmtRslt = _CfprApPkiEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 3, 1, 11),
    _CfprApPkiEpFsmRmtRslt_Type()
)
cfprApPkiEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmRmtRslt.setDescription("Cisco Firepower pki:EpFsm:rmtRslt managed object property")
_CfprApPkiEpFsmStageTable_Object = MibTable
cfprApPkiEpFsmStageTable = _CfprApPkiEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4)
)
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageTable.setDescription("Cisco Firepower pki:EpFsmStage managed object table")
_CfprApPkiEpFsmStageEntry_Object = MibTableRow
cfprApPkiEpFsmStageEntry = _CfprApPkiEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1)
)
cfprApPkiEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PKI-MIB", "cfprApPkiEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageEntry.setDescription("Entry for the cfprApPkiEpFsmStageTable table.")
_CfprApPkiEpFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApPkiEpFsmStageInstanceId_Object = MibTableColumn
cfprApPkiEpFsmStageInstanceId = _CfprApPkiEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 1),
    _CfprApPkiEpFsmStageInstanceId_Type()
)
cfprApPkiEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApPkiEpFsmStageDn_Type = CfprApManagedObjectDn
_CfprApPkiEpFsmStageDn_Object = MibTableColumn
cfprApPkiEpFsmStageDn = _CfprApPkiEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 2),
    _CfprApPkiEpFsmStageDn_Type()
)
cfprApPkiEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageDn.setDescription("Cisco Firepower pki:EpFsmStage:dn managed object property")
_CfprApPkiEpFsmStageRn_Type = SnmpAdminString
_CfprApPkiEpFsmStageRn_Object = MibTableColumn
cfprApPkiEpFsmStageRn = _CfprApPkiEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 3),
    _CfprApPkiEpFsmStageRn_Type()
)
cfprApPkiEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageRn.setDescription("Cisco Firepower pki:EpFsmStage:rn managed object property")
_CfprApPkiEpFsmStageDescrData_Type = SnmpAdminString
_CfprApPkiEpFsmStageDescrData_Object = MibTableColumn
cfprApPkiEpFsmStageDescrData = _CfprApPkiEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 4),
    _CfprApPkiEpFsmStageDescrData_Type()
)
cfprApPkiEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageDescrData.setDescription("Cisco Firepower pki:EpFsmStage:descr managed object property")
_CfprApPkiEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprApPkiEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprApPkiEpFsmStageLastUpdateTime = _CfprApPkiEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 5),
    _CfprApPkiEpFsmStageLastUpdateTime_Type()
)
cfprApPkiEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageLastUpdateTime.setDescription("Cisco Firepower pki:EpFsmStage:lastUpdateTime managed object property")
_CfprApPkiEpFsmStageName_Type = CfprApPkiEpFsmStageName
_CfprApPkiEpFsmStageName_Object = MibTableColumn
cfprApPkiEpFsmStageName = _CfprApPkiEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 6),
    _CfprApPkiEpFsmStageName_Type()
)
cfprApPkiEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageName.setDescription("Cisco Firepower pki:EpFsmStage:name managed object property")
_CfprApPkiEpFsmStageOrder_Type = Gauge32
_CfprApPkiEpFsmStageOrder_Object = MibTableColumn
cfprApPkiEpFsmStageOrder = _CfprApPkiEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 7),
    _CfprApPkiEpFsmStageOrder_Type()
)
cfprApPkiEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageOrder.setDescription("Cisco Firepower pki:EpFsmStage:order managed object property")
_CfprApPkiEpFsmStageRetry_Type = Gauge32
_CfprApPkiEpFsmStageRetry_Object = MibTableColumn
cfprApPkiEpFsmStageRetry = _CfprApPkiEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 8),
    _CfprApPkiEpFsmStageRetry_Type()
)
cfprApPkiEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageRetry.setDescription("Cisco Firepower pki:EpFsmStage:retry managed object property")
_CfprApPkiEpFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApPkiEpFsmStageStageStatus_Object = MibTableColumn
cfprApPkiEpFsmStageStageStatus = _CfprApPkiEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 4, 1, 9),
    _CfprApPkiEpFsmStageStageStatus_Type()
)
cfprApPkiEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmStageStageStatus.setDescription("Cisco Firepower pki:EpFsmStage:stageStatus managed object property")
_CfprApPkiEpFsmTaskTable_Object = MibTable
cfprApPkiEpFsmTaskTable = _CfprApPkiEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5)
)
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskTable.setDescription("Cisco Firepower pki:EpFsmTask managed object table")
_CfprApPkiEpFsmTaskEntry_Object = MibTableRow
cfprApPkiEpFsmTaskEntry = _CfprApPkiEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1)
)
cfprApPkiEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PKI-MIB", "cfprApPkiEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskEntry.setDescription("Entry for the cfprApPkiEpFsmTaskTable table.")
_CfprApPkiEpFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApPkiEpFsmTaskInstanceId_Object = MibTableColumn
cfprApPkiEpFsmTaskInstanceId = _CfprApPkiEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1, 1),
    _CfprApPkiEpFsmTaskInstanceId_Type()
)
cfprApPkiEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApPkiEpFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApPkiEpFsmTaskDn_Object = MibTableColumn
cfprApPkiEpFsmTaskDn = _CfprApPkiEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1, 2),
    _CfprApPkiEpFsmTaskDn_Type()
)
cfprApPkiEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskDn.setDescription("Cisco Firepower pki:EpFsmTask:dn managed object property")
_CfprApPkiEpFsmTaskRn_Type = SnmpAdminString
_CfprApPkiEpFsmTaskRn_Object = MibTableColumn
cfprApPkiEpFsmTaskRn = _CfprApPkiEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1, 3),
    _CfprApPkiEpFsmTaskRn_Type()
)
cfprApPkiEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskRn.setDescription("Cisco Firepower pki:EpFsmTask:rn managed object property")
_CfprApPkiEpFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApPkiEpFsmTaskCompletion_Object = MibTableColumn
cfprApPkiEpFsmTaskCompletion = _CfprApPkiEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1, 4),
    _CfprApPkiEpFsmTaskCompletion_Type()
)
cfprApPkiEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskCompletion.setDescription("Cisco Firepower pki:EpFsmTask:completion managed object property")
_CfprApPkiEpFsmTaskFlags_Type = CfprApFsmFlags
_CfprApPkiEpFsmTaskFlags_Object = MibTableColumn
cfprApPkiEpFsmTaskFlags = _CfprApPkiEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1, 5),
    _CfprApPkiEpFsmTaskFlags_Type()
)
cfprApPkiEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskFlags.setDescription("Cisco Firepower pki:EpFsmTask:flags managed object property")
_CfprApPkiEpFsmTaskItem_Type = CfprApPkiEpFsmTaskItem
_CfprApPkiEpFsmTaskItem_Object = MibTableColumn
cfprApPkiEpFsmTaskItem = _CfprApPkiEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1, 6),
    _CfprApPkiEpFsmTaskItem_Type()
)
cfprApPkiEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskItem.setDescription("Cisco Firepower pki:EpFsmTask:item managed object property")
_CfprApPkiEpFsmTaskSeqId_Type = Gauge32
_CfprApPkiEpFsmTaskSeqId_Object = MibTableColumn
cfprApPkiEpFsmTaskSeqId = _CfprApPkiEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 5, 1, 7),
    _CfprApPkiEpFsmTaskSeqId_Type()
)
cfprApPkiEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiEpFsmTaskSeqId.setDescription("Cisco Firepower pki:EpFsmTask:seqId managed object property")
_CfprApPkiKeyRingTable_Object = MibTable
cfprApPkiKeyRingTable = _CfprApPkiKeyRingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6)
)
if mibBuilder.loadTexts:
    cfprApPkiKeyRingTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingTable.setDescription("Cisco Firepower pki:KeyRing managed object table")
_CfprApPkiKeyRingEntry_Object = MibTableRow
cfprApPkiKeyRingEntry = _CfprApPkiKeyRingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1)
)
cfprApPkiKeyRingEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PKI-MIB", "cfprApPkiKeyRingInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApPkiKeyRingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingEntry.setDescription("Entry for the cfprApPkiKeyRingTable table.")
_CfprApPkiKeyRingInstanceId_Type = CfprApManagedObjectId
_CfprApPkiKeyRingInstanceId_Object = MibTableColumn
cfprApPkiKeyRingInstanceId = _CfprApPkiKeyRingInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 1),
    _CfprApPkiKeyRingInstanceId_Type()
)
cfprApPkiKeyRingInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApPkiKeyRingDn_Type = CfprApManagedObjectDn
_CfprApPkiKeyRingDn_Object = MibTableColumn
cfprApPkiKeyRingDn = _CfprApPkiKeyRingDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 2),
    _CfprApPkiKeyRingDn_Type()
)
cfprApPkiKeyRingDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingDn.setDescription("Cisco Firepower pki:KeyRing:dn managed object property")
_CfprApPkiKeyRingRn_Type = SnmpAdminString
_CfprApPkiKeyRingRn_Object = MibTableColumn
cfprApPkiKeyRingRn = _CfprApPkiKeyRingRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 3),
    _CfprApPkiKeyRingRn_Type()
)
cfprApPkiKeyRingRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingRn.setDescription("Cisco Firepower pki:KeyRing:rn managed object property")
_CfprApPkiKeyRingAdminState_Type = CfprApPkiKeyringState
_CfprApPkiKeyRingAdminState_Object = MibTableColumn
cfprApPkiKeyRingAdminState = _CfprApPkiKeyRingAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 4),
    _CfprApPkiKeyRingAdminState_Type()
)
cfprApPkiKeyRingAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingAdminState.setDescription("Cisco Firepower pki:KeyRing:adminState managed object property")
_CfprApPkiKeyRingCert_Type = SnmpAdminString
_CfprApPkiKeyRingCert_Object = MibTableColumn
cfprApPkiKeyRingCert = _CfprApPkiKeyRingCert_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 5),
    _CfprApPkiKeyRingCert_Type()
)
cfprApPkiKeyRingCert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingCert.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingCert.setDescription("Cisco Firepower pki:KeyRing:cert managed object property")
_CfprApPkiKeyRingCertStatus_Type = CfprApPkiCertStatus
_CfprApPkiKeyRingCertStatus_Object = MibTableColumn
cfprApPkiKeyRingCertStatus = _CfprApPkiKeyRingCertStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 6),
    _CfprApPkiKeyRingCertStatus_Type()
)
cfprApPkiKeyRingCertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingCertStatus.setDescription("Cisco Firepower pki:KeyRing:certStatus managed object property")
_CfprApPkiKeyRingConfigState_Type = CfprApAaaConfigState
_CfprApPkiKeyRingConfigState_Object = MibTableColumn
cfprApPkiKeyRingConfigState = _CfprApPkiKeyRingConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 7),
    _CfprApPkiKeyRingConfigState_Type()
)
cfprApPkiKeyRingConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingConfigState.setDescription("Cisco Firepower pki:KeyRing:configState managed object property")
_CfprApPkiKeyRingConfigStatusMessage_Type = SnmpAdminString
_CfprApPkiKeyRingConfigStatusMessage_Object = MibTableColumn
cfprApPkiKeyRingConfigStatusMessage = _CfprApPkiKeyRingConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 8),
    _CfprApPkiKeyRingConfigStatusMessage_Type()
)
cfprApPkiKeyRingConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingConfigStatusMessage.setDescription("Cisco Firepower pki:KeyRing:configStatusMessage managed object property")
_CfprApPkiKeyRingDescr_Type = SnmpAdminString
_CfprApPkiKeyRingDescr_Object = MibTableColumn
cfprApPkiKeyRingDescr = _CfprApPkiKeyRingDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 9),
    _CfprApPkiKeyRingDescr_Type()
)
cfprApPkiKeyRingDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingDescr.setDescription("Cisco Firepower pki:KeyRing:descr managed object property")
_CfprApPkiKeyRingIntId_Type = SnmpAdminString
_CfprApPkiKeyRingIntId_Object = MibTableColumn
cfprApPkiKeyRingIntId = _CfprApPkiKeyRingIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 10),
    _CfprApPkiKeyRingIntId_Type()
)
cfprApPkiKeyRingIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingIntId.setDescription("Cisco Firepower pki:KeyRing:intId managed object property")
_CfprApPkiKeyRingKey_Type = SnmpAdminString
_CfprApPkiKeyRingKey_Object = MibTableColumn
cfprApPkiKeyRingKey = _CfprApPkiKeyRingKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 11),
    _CfprApPkiKeyRingKey_Type()
)
cfprApPkiKeyRingKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingKey.setDescription("Cisco Firepower pki:KeyRing:key managed object property")
_CfprApPkiKeyRingModulus_Type = CfprApPkiModulus
_CfprApPkiKeyRingModulus_Object = MibTableColumn
cfprApPkiKeyRingModulus = _CfprApPkiKeyRingModulus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 12),
    _CfprApPkiKeyRingModulus_Type()
)
cfprApPkiKeyRingModulus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingModulus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingModulus.setDescription("Cisco Firepower pki:KeyRing:modulus managed object property")
_CfprApPkiKeyRingName_Type = SnmpAdminString
_CfprApPkiKeyRingName_Object = MibTableColumn
cfprApPkiKeyRingName = _CfprApPkiKeyRingName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 13),
    _CfprApPkiKeyRingName_Type()
)
cfprApPkiKeyRingName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingName.setDescription("Cisco Firepower pki:KeyRing:name managed object property")
_CfprApPkiKeyRingPolicyLevel_Type = Gauge32
_CfprApPkiKeyRingPolicyLevel_Object = MibTableColumn
cfprApPkiKeyRingPolicyLevel = _CfprApPkiKeyRingPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 14),
    _CfprApPkiKeyRingPolicyLevel_Type()
)
cfprApPkiKeyRingPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingPolicyLevel.setDescription("Cisco Firepower pki:KeyRing:policyLevel managed object property")
_CfprApPkiKeyRingPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApPkiKeyRingPolicyOwner_Object = MibTableColumn
cfprApPkiKeyRingPolicyOwner = _CfprApPkiKeyRingPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 15),
    _CfprApPkiKeyRingPolicyOwner_Type()
)
cfprApPkiKeyRingPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingPolicyOwner.setDescription("Cisco Firepower pki:KeyRing:policyOwner managed object property")
_CfprApPkiKeyRingRegen_Type = TruthValue
_CfprApPkiKeyRingRegen_Object = MibTableColumn
cfprApPkiKeyRingRegen = _CfprApPkiKeyRingRegen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 16),
    _CfprApPkiKeyRingRegen_Type()
)
cfprApPkiKeyRingRegen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingRegen.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingRegen.setDescription("Cisco Firepower pki:KeyRing:regen managed object property")
_CfprApPkiKeyRingTp_Type = SnmpAdminString
_CfprApPkiKeyRingTp_Object = MibTableColumn
cfprApPkiKeyRingTp = _CfprApPkiKeyRingTp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 6, 1, 17),
    _CfprApPkiKeyRingTp_Type()
)
cfprApPkiKeyRingTp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingTp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiKeyRingTp.setDescription("Cisco Firepower pki:KeyRing:tp managed object property")
_CfprApPkiTPTable_Object = MibTable
cfprApPkiTPTable = _CfprApPkiTPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7)
)
if mibBuilder.loadTexts:
    cfprApPkiTPTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPTable.setDescription("Cisco Firepower pki:TP managed object table")
_CfprApPkiTPEntry_Object = MibTableRow
cfprApPkiTPEntry = _CfprApPkiTPEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1)
)
cfprApPkiTPEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-PKI-MIB", "cfprApPkiTPInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApPkiTPEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPEntry.setDescription("Entry for the cfprApPkiTPTable table.")
_CfprApPkiTPInstanceId_Type = CfprApManagedObjectId
_CfprApPkiTPInstanceId_Object = MibTableColumn
cfprApPkiTPInstanceId = _CfprApPkiTPInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 1),
    _CfprApPkiTPInstanceId_Type()
)
cfprApPkiTPInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApPkiTPInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApPkiTPDn_Type = CfprApManagedObjectDn
_CfprApPkiTPDn_Object = MibTableColumn
cfprApPkiTPDn = _CfprApPkiTPDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 2),
    _CfprApPkiTPDn_Type()
)
cfprApPkiTPDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPDn.setDescription("Cisco Firepower pki:TP:dn managed object property")
_CfprApPkiTPRn_Type = SnmpAdminString
_CfprApPkiTPRn_Object = MibTableColumn
cfprApPkiTPRn = _CfprApPkiTPRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 3),
    _CfprApPkiTPRn_Type()
)
cfprApPkiTPRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPRn.setDescription("Cisco Firepower pki:TP:rn managed object property")
_CfprApPkiTPCertChain_Type = SnmpAdminString
_CfprApPkiTPCertChain_Object = MibTableColumn
cfprApPkiTPCertChain = _CfprApPkiTPCertChain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 4),
    _CfprApPkiTPCertChain_Type()
)
cfprApPkiTPCertChain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPCertChain.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPCertChain.setDescription("Cisco Firepower pki:TP:certChain managed object property")
_CfprApPkiTPCertStatus_Type = CfprApPkiCertStatus
_CfprApPkiTPCertStatus_Object = MibTableColumn
cfprApPkiTPCertStatus = _CfprApPkiTPCertStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 5),
    _CfprApPkiTPCertStatus_Type()
)
cfprApPkiTPCertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPCertStatus.setDescription("Cisco Firepower pki:TP:certStatus managed object property")
_CfprApPkiTPDescr_Type = SnmpAdminString
_CfprApPkiTPDescr_Object = MibTableColumn
cfprApPkiTPDescr = _CfprApPkiTPDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 6),
    _CfprApPkiTPDescr_Type()
)
cfprApPkiTPDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPDescr.setDescription("Cisco Firepower pki:TP:descr managed object property")
_CfprApPkiTPFp_Type = SnmpAdminString
_CfprApPkiTPFp_Object = MibTableColumn
cfprApPkiTPFp = _CfprApPkiTPFp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 7),
    _CfprApPkiTPFp_Type()
)
cfprApPkiTPFp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPFp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPFp.setDescription("Cisco Firepower pki:TP:fp managed object property")
_CfprApPkiTPIntId_Type = SnmpAdminString
_CfprApPkiTPIntId_Object = MibTableColumn
cfprApPkiTPIntId = _CfprApPkiTPIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 8),
    _CfprApPkiTPIntId_Type()
)
cfprApPkiTPIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPIntId.setDescription("Cisco Firepower pki:TP:intId managed object property")
_CfprApPkiTPName_Type = SnmpAdminString
_CfprApPkiTPName_Object = MibTableColumn
cfprApPkiTPName = _CfprApPkiTPName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 9),
    _CfprApPkiTPName_Type()
)
cfprApPkiTPName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPName.setDescription("Cisco Firepower pki:TP:name managed object property")
_CfprApPkiTPNumCerts_Type = Gauge32
_CfprApPkiTPNumCerts_Object = MibTableColumn
cfprApPkiTPNumCerts = _CfprApPkiTPNumCerts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 10),
    _CfprApPkiTPNumCerts_Type()
)
cfprApPkiTPNumCerts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPNumCerts.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPNumCerts.setDescription("Cisco Firepower pki:TP:numCerts managed object property")
_CfprApPkiTPPolicyLevel_Type = Gauge32
_CfprApPkiTPPolicyLevel_Object = MibTableColumn
cfprApPkiTPPolicyLevel = _CfprApPkiTPPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 11),
    _CfprApPkiTPPolicyLevel_Type()
)
cfprApPkiTPPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPPolicyLevel.setDescription("Cisco Firepower pki:TP:policyLevel managed object property")
_CfprApPkiTPPolicyOwner_Type = CfprApPolicyPolicyOwner
_CfprApPkiTPPolicyOwner_Object = MibTableColumn
cfprApPkiTPPolicyOwner = _CfprApPkiTPPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 61, 7, 1, 12),
    _CfprApPkiTPPolicyOwner_Type()
)
cfprApPkiTPPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApPkiTPPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprApPkiTPPolicyOwner.setDescription("Cisco Firepower pki:TP:policyOwner managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-PKI-MIB",
    **{"cfprApPkiObjects": cfprApPkiObjects,
       "cfprApPkiCertReqTable": cfprApPkiCertReqTable,
       "cfprApPkiCertReqEntry": cfprApPkiCertReqEntry,
       "cfprApPkiCertReqInstanceId": cfprApPkiCertReqInstanceId,
       "cfprApPkiCertReqDn": cfprApPkiCertReqDn,
       "cfprApPkiCertReqRn": cfprApPkiCertReqRn,
       "cfprApPkiCertReqCountry": cfprApPkiCertReqCountry,
       "cfprApPkiCertReqDns": cfprApPkiCertReqDns,
       "cfprApPkiCertReqEmail": cfprApPkiCertReqEmail,
       "cfprApPkiCertReqIp": cfprApPkiCertReqIp,
       "cfprApPkiCertReqIpA": cfprApPkiCertReqIpA,
       "cfprApPkiCertReqIpB": cfprApPkiCertReqIpB,
       "cfprApPkiCertReqIpv6": cfprApPkiCertReqIpv6,
       "cfprApPkiCertReqIpv6A": cfprApPkiCertReqIpv6A,
       "cfprApPkiCertReqIpv6B": cfprApPkiCertReqIpv6B,
       "cfprApPkiCertReqLocality": cfprApPkiCertReqLocality,
       "cfprApPkiCertReqOrgName": cfprApPkiCertReqOrgName,
       "cfprApPkiCertReqOrgUnitName": cfprApPkiCertReqOrgUnitName,
       "cfprApPkiCertReqPwd": cfprApPkiCertReqPwd,
       "cfprApPkiCertReqReq": cfprApPkiCertReqReq,
       "cfprApPkiCertReqState": cfprApPkiCertReqState,
       "cfprApPkiCertReqSubjName": cfprApPkiCertReqSubjName,
       "cfprApPkiEpTable": cfprApPkiEpTable,
       "cfprApPkiEpEntry": cfprApPkiEpEntry,
       "cfprApPkiEpInstanceId": cfprApPkiEpInstanceId,
       "cfprApPkiEpDn": cfprApPkiEpDn,
       "cfprApPkiEpRn": cfprApPkiEpRn,
       "cfprApPkiEpDescr": cfprApPkiEpDescr,
       "cfprApPkiEpFsmDescr": cfprApPkiEpFsmDescr,
       "cfprApPkiEpFsmPrev": cfprApPkiEpFsmPrev,
       "cfprApPkiEpFsmProgr": cfprApPkiEpFsmProgr,
       "cfprApPkiEpFsmRmtInvErrCode": cfprApPkiEpFsmRmtInvErrCode,
       "cfprApPkiEpFsmRmtInvErrDescr": cfprApPkiEpFsmRmtInvErrDescr,
       "cfprApPkiEpFsmRmtInvRslt": cfprApPkiEpFsmRmtInvRslt,
       "cfprApPkiEpFsmStageDescr": cfprApPkiEpFsmStageDescr,
       "cfprApPkiEpFsmStamp": cfprApPkiEpFsmStamp,
       "cfprApPkiEpFsmStatus": cfprApPkiEpFsmStatus,
       "cfprApPkiEpFsmTry": cfprApPkiEpFsmTry,
       "cfprApPkiEpIntId": cfprApPkiEpIntId,
       "cfprApPkiEpName": cfprApPkiEpName,
       "cfprApPkiEpPolicyLevel": cfprApPkiEpPolicyLevel,
       "cfprApPkiEpPolicyOwner": cfprApPkiEpPolicyOwner,
       "cfprApPkiEpFsmTable": cfprApPkiEpFsmTable,
       "cfprApPkiEpFsmEntry": cfprApPkiEpFsmEntry,
       "cfprApPkiEpFsmInstanceId": cfprApPkiEpFsmInstanceId,
       "cfprApPkiEpFsmDn": cfprApPkiEpFsmDn,
       "cfprApPkiEpFsmRn": cfprApPkiEpFsmRn,
       "cfprApPkiEpFsmCompletionTime": cfprApPkiEpFsmCompletionTime,
       "cfprApPkiEpFsmCurrentFsm": cfprApPkiEpFsmCurrentFsm,
       "cfprApPkiEpFsmDescrData": cfprApPkiEpFsmDescrData,
       "cfprApPkiEpFsmFsmStatus": cfprApPkiEpFsmFsmStatus,
       "cfprApPkiEpFsmProgress": cfprApPkiEpFsmProgress,
       "cfprApPkiEpFsmRmtErrCode": cfprApPkiEpFsmRmtErrCode,
       "cfprApPkiEpFsmRmtErrDescr": cfprApPkiEpFsmRmtErrDescr,
       "cfprApPkiEpFsmRmtRslt": cfprApPkiEpFsmRmtRslt,
       "cfprApPkiEpFsmStageTable": cfprApPkiEpFsmStageTable,
       "cfprApPkiEpFsmStageEntry": cfprApPkiEpFsmStageEntry,
       "cfprApPkiEpFsmStageInstanceId": cfprApPkiEpFsmStageInstanceId,
       "cfprApPkiEpFsmStageDn": cfprApPkiEpFsmStageDn,
       "cfprApPkiEpFsmStageRn": cfprApPkiEpFsmStageRn,
       "cfprApPkiEpFsmStageDescrData": cfprApPkiEpFsmStageDescrData,
       "cfprApPkiEpFsmStageLastUpdateTime": cfprApPkiEpFsmStageLastUpdateTime,
       "cfprApPkiEpFsmStageName": cfprApPkiEpFsmStageName,
       "cfprApPkiEpFsmStageOrder": cfprApPkiEpFsmStageOrder,
       "cfprApPkiEpFsmStageRetry": cfprApPkiEpFsmStageRetry,
       "cfprApPkiEpFsmStageStageStatus": cfprApPkiEpFsmStageStageStatus,
       "cfprApPkiEpFsmTaskTable": cfprApPkiEpFsmTaskTable,
       "cfprApPkiEpFsmTaskEntry": cfprApPkiEpFsmTaskEntry,
       "cfprApPkiEpFsmTaskInstanceId": cfprApPkiEpFsmTaskInstanceId,
       "cfprApPkiEpFsmTaskDn": cfprApPkiEpFsmTaskDn,
       "cfprApPkiEpFsmTaskRn": cfprApPkiEpFsmTaskRn,
       "cfprApPkiEpFsmTaskCompletion": cfprApPkiEpFsmTaskCompletion,
       "cfprApPkiEpFsmTaskFlags": cfprApPkiEpFsmTaskFlags,
       "cfprApPkiEpFsmTaskItem": cfprApPkiEpFsmTaskItem,
       "cfprApPkiEpFsmTaskSeqId": cfprApPkiEpFsmTaskSeqId,
       "cfprApPkiKeyRingTable": cfprApPkiKeyRingTable,
       "cfprApPkiKeyRingEntry": cfprApPkiKeyRingEntry,
       "cfprApPkiKeyRingInstanceId": cfprApPkiKeyRingInstanceId,
       "cfprApPkiKeyRingDn": cfprApPkiKeyRingDn,
       "cfprApPkiKeyRingRn": cfprApPkiKeyRingRn,
       "cfprApPkiKeyRingAdminState": cfprApPkiKeyRingAdminState,
       "cfprApPkiKeyRingCert": cfprApPkiKeyRingCert,
       "cfprApPkiKeyRingCertStatus": cfprApPkiKeyRingCertStatus,
       "cfprApPkiKeyRingConfigState": cfprApPkiKeyRingConfigState,
       "cfprApPkiKeyRingConfigStatusMessage": cfprApPkiKeyRingConfigStatusMessage,
       "cfprApPkiKeyRingDescr": cfprApPkiKeyRingDescr,
       "cfprApPkiKeyRingIntId": cfprApPkiKeyRingIntId,
       "cfprApPkiKeyRingKey": cfprApPkiKeyRingKey,
       "cfprApPkiKeyRingModulus": cfprApPkiKeyRingModulus,
       "cfprApPkiKeyRingName": cfprApPkiKeyRingName,
       "cfprApPkiKeyRingPolicyLevel": cfprApPkiKeyRingPolicyLevel,
       "cfprApPkiKeyRingPolicyOwner": cfprApPkiKeyRingPolicyOwner,
       "cfprApPkiKeyRingRegen": cfprApPkiKeyRingRegen,
       "cfprApPkiKeyRingTp": cfprApPkiKeyRingTp,
       "cfprApPkiTPTable": cfprApPkiTPTable,
       "cfprApPkiTPEntry": cfprApPkiTPEntry,
       "cfprApPkiTPInstanceId": cfprApPkiTPInstanceId,
       "cfprApPkiTPDn": cfprApPkiTPDn,
       "cfprApPkiTPRn": cfprApPkiTPRn,
       "cfprApPkiTPCertChain": cfprApPkiTPCertChain,
       "cfprApPkiTPCertStatus": cfprApPkiTPCertStatus,
       "cfprApPkiTPDescr": cfprApPkiTPDescr,
       "cfprApPkiTPFp": cfprApPkiTPFp,
       "cfprApPkiTPIntId": cfprApPkiTPIntId,
       "cfprApPkiTPName": cfprApPkiTPName,
       "cfprApPkiTPNumCerts": cfprApPkiTPNumCerts,
       "cfprApPkiTPPolicyLevel": cfprApPkiTPPolicyLevel,
       "cfprApPkiTPPolicyOwner": cfprApPkiTPPolicyOwner}
)
