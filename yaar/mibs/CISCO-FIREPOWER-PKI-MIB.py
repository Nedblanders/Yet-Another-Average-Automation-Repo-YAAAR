# SNMP MIB module (CISCO-FIREPOWER-PKI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-PKI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:27:11 2026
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

(CfprAaaConfigState,
 CfprAaaFqdnEnforceType,
 CfprConditionRemoteInvRslt,
 CfprFsmCompletion,
 CfprFsmFlags,
 CfprFsmFsmStageStatus,
 CfprPkiCertRevokeMethod,
 CfprPkiCertStatus,
 CfprPkiEc,
 CfprPkiEpFsmCurrentFsm,
 CfprPkiEpFsmStageName,
 CfprPkiEpFsmTaskItem,
 CfprPkiImportActivity,
 CfprPkiKeyringState,
 CfprPkiModulus,
 CfprPkiTpAutoImportImportControlStatus,
 CfprPkiTransferState,
 CfprPkiTransport,
 CfprPkiTransportNoLocal,
 CfprPkiType,
 CfprPolicyPolicyOwner) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprAaaConfigState",
    "CfprAaaFqdnEnforceType",
    "CfprConditionRemoteInvRslt",
    "CfprFsmCompletion",
    "CfprFsmFlags",
    "CfprFsmFsmStageStatus",
    "CfprPkiCertRevokeMethod",
    "CfprPkiCertStatus",
    "CfprPkiEc",
    "CfprPkiEpFsmCurrentFsm",
    "CfprPkiEpFsmStageName",
    "CfprPkiEpFsmTaskItem",
    "CfprPkiImportActivity",
    "CfprPkiKeyringState",
    "CfprPkiModulus",
    "CfprPkiTpAutoImportImportControlStatus",
    "CfprPkiTransferState",
    "CfprPkiTransport",
    "CfprPkiTransportNoLocal",
    "CfprPkiType",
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

cfprPkiObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61)
)
if mibBuilder.loadTexts:
    cfprPkiObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprPkiObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprPkiObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprPkiObjects.setDescription("MIB representation of the Cisco Firepower PKI management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprPkiCertReqTable_Object = MibTable
cfprPkiCertReqTable = _CfprPkiCertReqTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1)
)
if mibBuilder.loadTexts:
    cfprPkiCertReqTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqTable.setDescription("Cisco Firepower pki:CertReq managed object table")
_CfprPkiCertReqEntry_Object = MibTableRow
cfprPkiCertReqEntry = _CfprPkiCertReqEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1)
)
cfprPkiCertReqEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiCertReqInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiCertReqEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqEntry.setDescription("Entry for the cfprPkiCertReqTable table.")
_CfprPkiCertReqInstanceId_Type = CfprManagedObjectId
_CfprPkiCertReqInstanceId_Object = MibTableColumn
cfprPkiCertReqInstanceId = _CfprPkiCertReqInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 1),
    _CfprPkiCertReqInstanceId_Type()
)
cfprPkiCertReqInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiCertReqInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiCertReqDn_Type = CfprManagedObjectDn
_CfprPkiCertReqDn_Object = MibTableColumn
cfprPkiCertReqDn = _CfprPkiCertReqDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 2),
    _CfprPkiCertReqDn_Type()
)
cfprPkiCertReqDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqDn.setDescription("Cisco Firepower pki:CertReq:dn managed object property")
_CfprPkiCertReqRn_Type = SnmpAdminString
_CfprPkiCertReqRn_Object = MibTableColumn
cfprPkiCertReqRn = _CfprPkiCertReqRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 3),
    _CfprPkiCertReqRn_Type()
)
cfprPkiCertReqRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqRn.setDescription("Cisco Firepower pki:CertReq:rn managed object property")
_CfprPkiCertReqCountry_Type = SnmpAdminString
_CfprPkiCertReqCountry_Object = MibTableColumn
cfprPkiCertReqCountry = _CfprPkiCertReqCountry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 4),
    _CfprPkiCertReqCountry_Type()
)
cfprPkiCertReqCountry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqCountry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqCountry.setDescription("Cisco Firepower pki:CertReq:country managed object property")
_CfprPkiCertReqDns_Type = SnmpAdminString
_CfprPkiCertReqDns_Object = MibTableColumn
cfprPkiCertReqDns = _CfprPkiCertReqDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 5),
    _CfprPkiCertReqDns_Type()
)
cfprPkiCertReqDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqDns.setDescription("Cisco Firepower pki:CertReq:dns managed object property")
_CfprPkiCertReqEmail_Type = SnmpAdminString
_CfprPkiCertReqEmail_Object = MibTableColumn
cfprPkiCertReqEmail = _CfprPkiCertReqEmail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 6),
    _CfprPkiCertReqEmail_Type()
)
cfprPkiCertReqEmail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqEmail.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqEmail.setDescription("Cisco Firepower pki:CertReq:email managed object property")
_CfprPkiCertReqIp_Type = SnmpAdminString
_CfprPkiCertReqIp_Object = MibTableColumn
cfprPkiCertReqIp = _CfprPkiCertReqIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 7),
    _CfprPkiCertReqIp_Type()
)
cfprPkiCertReqIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqIp.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqIp.setDescription("Cisco Firepower pki:CertReq:ip managed object property")
_CfprPkiCertReqIpA_Type = InetAddressIPv4
_CfprPkiCertReqIpA_Object = MibTableColumn
cfprPkiCertReqIpA = _CfprPkiCertReqIpA_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 8),
    _CfprPkiCertReqIpA_Type()
)
cfprPkiCertReqIpA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpA.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpA.setDescription("Cisco Firepower pki:CertReq:ipA managed object property")
_CfprPkiCertReqIpB_Type = InetAddressIPv4
_CfprPkiCertReqIpB_Object = MibTableColumn
cfprPkiCertReqIpB = _CfprPkiCertReqIpB_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 9),
    _CfprPkiCertReqIpB_Type()
)
cfprPkiCertReqIpB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpB.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpB.setDescription("Cisco Firepower pki:CertReq:ipB managed object property")
_CfprPkiCertReqIpv6_Type = SnmpAdminString
_CfprPkiCertReqIpv6_Object = MibTableColumn
cfprPkiCertReqIpv6 = _CfprPkiCertReqIpv6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 10),
    _CfprPkiCertReqIpv6_Type()
)
cfprPkiCertReqIpv6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpv6.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpv6.setDescription("Cisco Firepower pki:CertReq:ipv6 managed object property")
_CfprPkiCertReqIpv6A_Type = InetAddressIPv6
_CfprPkiCertReqIpv6A_Object = MibTableColumn
cfprPkiCertReqIpv6A = _CfprPkiCertReqIpv6A_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 11),
    _CfprPkiCertReqIpv6A_Type()
)
cfprPkiCertReqIpv6A.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpv6A.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpv6A.setDescription("Cisco Firepower pki:CertReq:ipv6A managed object property")
_CfprPkiCertReqIpv6B_Type = InetAddressIPv6
_CfprPkiCertReqIpv6B_Object = MibTableColumn
cfprPkiCertReqIpv6B = _CfprPkiCertReqIpv6B_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 12),
    _CfprPkiCertReqIpv6B_Type()
)
cfprPkiCertReqIpv6B.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpv6B.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqIpv6B.setDescription("Cisco Firepower pki:CertReq:ipv6B managed object property")
_CfprPkiCertReqLocality_Type = SnmpAdminString
_CfprPkiCertReqLocality_Object = MibTableColumn
cfprPkiCertReqLocality = _CfprPkiCertReqLocality_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 13),
    _CfprPkiCertReqLocality_Type()
)
cfprPkiCertReqLocality.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqLocality.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqLocality.setDescription("Cisco Firepower pki:CertReq:locality managed object property")
_CfprPkiCertReqOrgName_Type = SnmpAdminString
_CfprPkiCertReqOrgName_Object = MibTableColumn
cfprPkiCertReqOrgName = _CfprPkiCertReqOrgName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 14),
    _CfprPkiCertReqOrgName_Type()
)
cfprPkiCertReqOrgName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqOrgName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqOrgName.setDescription("Cisco Firepower pki:CertReq:orgName managed object property")
_CfprPkiCertReqOrgUnitName_Type = SnmpAdminString
_CfprPkiCertReqOrgUnitName_Object = MibTableColumn
cfprPkiCertReqOrgUnitName = _CfprPkiCertReqOrgUnitName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 15),
    _CfprPkiCertReqOrgUnitName_Type()
)
cfprPkiCertReqOrgUnitName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqOrgUnitName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqOrgUnitName.setDescription("Cisco Firepower pki:CertReq:orgUnitName managed object property")
_CfprPkiCertReqPwd_Type = SnmpAdminString
_CfprPkiCertReqPwd_Object = MibTableColumn
cfprPkiCertReqPwd = _CfprPkiCertReqPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 16),
    _CfprPkiCertReqPwd_Type()
)
cfprPkiCertReqPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqPwd.setDescription("Cisco Firepower pki:CertReq:pwd managed object property")
_CfprPkiCertReqReq_Type = SnmpAdminString
_CfprPkiCertReqReq_Object = MibTableColumn
cfprPkiCertReqReq = _CfprPkiCertReqReq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 17),
    _CfprPkiCertReqReq_Type()
)
cfprPkiCertReqReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqReq.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqReq.setDescription("Cisco Firepower pki:CertReq:req managed object property")
_CfprPkiCertReqState_Type = SnmpAdminString
_CfprPkiCertReqState_Object = MibTableColumn
cfprPkiCertReqState = _CfprPkiCertReqState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 18),
    _CfprPkiCertReqState_Type()
)
cfprPkiCertReqState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqState.setDescription("Cisco Firepower pki:CertReq:state managed object property")
_CfprPkiCertReqSubjName_Type = SnmpAdminString
_CfprPkiCertReqSubjName_Object = MibTableColumn
cfprPkiCertReqSubjName = _CfprPkiCertReqSubjName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 1, 1, 19),
    _CfprPkiCertReqSubjName_Type()
)
cfprPkiCertReqSubjName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertReqSubjName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertReqSubjName.setDescription("Cisco Firepower pki:CertReq:subjName managed object property")
_CfprPkiEpTable_Object = MibTable
cfprPkiEpTable = _CfprPkiEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2)
)
if mibBuilder.loadTexts:
    cfprPkiEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpTable.setDescription("Cisco Firepower pki:Ep managed object table")
_CfprPkiEpEntry_Object = MibTableRow
cfprPkiEpEntry = _CfprPkiEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1)
)
cfprPkiEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpEntry.setDescription("Entry for the cfprPkiEpTable table.")
_CfprPkiEpInstanceId_Type = CfprManagedObjectId
_CfprPkiEpInstanceId_Object = MibTableColumn
cfprPkiEpInstanceId = _CfprPkiEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 1),
    _CfprPkiEpInstanceId_Type()
)
cfprPkiEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiEpDn_Type = CfprManagedObjectDn
_CfprPkiEpDn_Object = MibTableColumn
cfprPkiEpDn = _CfprPkiEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 2),
    _CfprPkiEpDn_Type()
)
cfprPkiEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpDn.setDescription("Cisco Firepower pki:Ep:dn managed object property")
_CfprPkiEpRn_Type = SnmpAdminString
_CfprPkiEpRn_Object = MibTableColumn
cfprPkiEpRn = _CfprPkiEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 3),
    _CfprPkiEpRn_Type()
)
cfprPkiEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpRn.setDescription("Cisco Firepower pki:Ep:rn managed object property")
_CfprPkiEpDescr_Type = SnmpAdminString
_CfprPkiEpDescr_Object = MibTableColumn
cfprPkiEpDescr = _CfprPkiEpDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 4),
    _CfprPkiEpDescr_Type()
)
cfprPkiEpDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpDescr.setDescription("Cisco Firepower pki:Ep:descr managed object property")
_CfprPkiEpFsmDescr_Type = SnmpAdminString
_CfprPkiEpFsmDescr_Object = MibTableColumn
cfprPkiEpFsmDescr = _CfprPkiEpFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 5),
    _CfprPkiEpFsmDescr_Type()
)
cfprPkiEpFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmDescr.setDescription("Cisco Firepower pki:Ep:fsmDescr managed object property")
_CfprPkiEpFsmPrev_Type = SnmpAdminString
_CfprPkiEpFsmPrev_Object = MibTableColumn
cfprPkiEpFsmPrev = _CfprPkiEpFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 6),
    _CfprPkiEpFsmPrev_Type()
)
cfprPkiEpFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmPrev.setDescription("Cisco Firepower pki:Ep:fsmPrev managed object property")
_CfprPkiEpFsmProgr_Type = Gauge32
_CfprPkiEpFsmProgr_Object = MibTableColumn
cfprPkiEpFsmProgr = _CfprPkiEpFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 7),
    _CfprPkiEpFsmProgr_Type()
)
cfprPkiEpFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmProgr.setDescription("Cisco Firepower pki:Ep:fsmProgr managed object property")
_CfprPkiEpFsmRmtInvErrCode_Type = Gauge32
_CfprPkiEpFsmRmtInvErrCode_Object = MibTableColumn
cfprPkiEpFsmRmtInvErrCode = _CfprPkiEpFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 8),
    _CfprPkiEpFsmRmtInvErrCode_Type()
)
cfprPkiEpFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtInvErrCode.setDescription("Cisco Firepower pki:Ep:fsmRmtInvErrCode managed object property")
_CfprPkiEpFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprPkiEpFsmRmtInvErrDescr_Object = MibTableColumn
cfprPkiEpFsmRmtInvErrDescr = _CfprPkiEpFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 9),
    _CfprPkiEpFsmRmtInvErrDescr_Type()
)
cfprPkiEpFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtInvErrDescr.setDescription("Cisco Firepower pki:Ep:fsmRmtInvErrDescr managed object property")
_CfprPkiEpFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprPkiEpFsmRmtInvRslt_Object = MibTableColumn
cfprPkiEpFsmRmtInvRslt = _CfprPkiEpFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 10),
    _CfprPkiEpFsmRmtInvRslt_Type()
)
cfprPkiEpFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtInvRslt.setDescription("Cisco Firepower pki:Ep:fsmRmtInvRslt managed object property")
_CfprPkiEpFsmStageDescr_Type = SnmpAdminString
_CfprPkiEpFsmStageDescr_Object = MibTableColumn
cfprPkiEpFsmStageDescr = _CfprPkiEpFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 11),
    _CfprPkiEpFsmStageDescr_Type()
)
cfprPkiEpFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageDescr.setDescription("Cisco Firepower pki:Ep:fsmStageDescr managed object property")
_CfprPkiEpFsmStamp_Type = DateAndTime
_CfprPkiEpFsmStamp_Object = MibTableColumn
cfprPkiEpFsmStamp = _CfprPkiEpFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 12),
    _CfprPkiEpFsmStamp_Type()
)
cfprPkiEpFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStamp.setDescription("Cisco Firepower pki:Ep:fsmStamp managed object property")
_CfprPkiEpFsmStatus_Type = SnmpAdminString
_CfprPkiEpFsmStatus_Object = MibTableColumn
cfprPkiEpFsmStatus = _CfprPkiEpFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 13),
    _CfprPkiEpFsmStatus_Type()
)
cfprPkiEpFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStatus.setDescription("Cisco Firepower pki:Ep:fsmStatus managed object property")
_CfprPkiEpFsmTry_Type = Gauge32
_CfprPkiEpFsmTry_Object = MibTableColumn
cfprPkiEpFsmTry = _CfprPkiEpFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 14),
    _CfprPkiEpFsmTry_Type()
)
cfprPkiEpFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTry.setDescription("Cisco Firepower pki:Ep:fsmTry managed object property")
_CfprPkiEpIntId_Type = SnmpAdminString
_CfprPkiEpIntId_Object = MibTableColumn
cfprPkiEpIntId = _CfprPkiEpIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 15),
    _CfprPkiEpIntId_Type()
)
cfprPkiEpIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpIntId.setDescription("Cisco Firepower pki:Ep:intId managed object property")
_CfprPkiEpName_Type = SnmpAdminString
_CfprPkiEpName_Object = MibTableColumn
cfprPkiEpName = _CfprPkiEpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 16),
    _CfprPkiEpName_Type()
)
cfprPkiEpName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpName.setDescription("Cisco Firepower pki:Ep:name managed object property")
_CfprPkiEpPolicyLevel_Type = Gauge32
_CfprPkiEpPolicyLevel_Object = MibTableColumn
cfprPkiEpPolicyLevel = _CfprPkiEpPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 17),
    _CfprPkiEpPolicyLevel_Type()
)
cfprPkiEpPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpPolicyLevel.setDescription("Cisco Firepower pki:Ep:policyLevel managed object property")
_CfprPkiEpPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPkiEpPolicyOwner_Object = MibTableColumn
cfprPkiEpPolicyOwner = _CfprPkiEpPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 2, 1, 18),
    _CfprPkiEpPolicyOwner_Type()
)
cfprPkiEpPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpPolicyOwner.setDescription("Cisco Firepower pki:Ep:policyOwner managed object property")
_CfprPkiEpFsmTable_Object = MibTable
cfprPkiEpFsmTable = _CfprPkiEpFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3)
)
if mibBuilder.loadTexts:
    cfprPkiEpFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTable.setDescription("Cisco Firepower pki:EpFsm managed object table")
_CfprPkiEpFsmEntry_Object = MibTableRow
cfprPkiEpFsmEntry = _CfprPkiEpFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1)
)
cfprPkiEpFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiEpFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiEpFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmEntry.setDescription("Entry for the cfprPkiEpFsmTable table.")
_CfprPkiEpFsmInstanceId_Type = CfprManagedObjectId
_CfprPkiEpFsmInstanceId_Object = MibTableColumn
cfprPkiEpFsmInstanceId = _CfprPkiEpFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 1),
    _CfprPkiEpFsmInstanceId_Type()
)
cfprPkiEpFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiEpFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiEpFsmDn_Type = CfprManagedObjectDn
_CfprPkiEpFsmDn_Object = MibTableColumn
cfprPkiEpFsmDn = _CfprPkiEpFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 2),
    _CfprPkiEpFsmDn_Type()
)
cfprPkiEpFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmDn.setDescription("Cisco Firepower pki:EpFsm:dn managed object property")
_CfprPkiEpFsmRn_Type = SnmpAdminString
_CfprPkiEpFsmRn_Object = MibTableColumn
cfprPkiEpFsmRn = _CfprPkiEpFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 3),
    _CfprPkiEpFsmRn_Type()
)
cfprPkiEpFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRn.setDescription("Cisco Firepower pki:EpFsm:rn managed object property")
_CfprPkiEpFsmCompletionTime_Type = DateAndTime
_CfprPkiEpFsmCompletionTime_Object = MibTableColumn
cfprPkiEpFsmCompletionTime = _CfprPkiEpFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 4),
    _CfprPkiEpFsmCompletionTime_Type()
)
cfprPkiEpFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmCompletionTime.setDescription("Cisco Firepower pki:EpFsm:completionTime managed object property")
_CfprPkiEpFsmCurrentFsm_Type = CfprPkiEpFsmCurrentFsm
_CfprPkiEpFsmCurrentFsm_Object = MibTableColumn
cfprPkiEpFsmCurrentFsm = _CfprPkiEpFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 5),
    _CfprPkiEpFsmCurrentFsm_Type()
)
cfprPkiEpFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmCurrentFsm.setDescription("Cisco Firepower pki:EpFsm:currentFsm managed object property")
_CfprPkiEpFsmDescrData_Type = SnmpAdminString
_CfprPkiEpFsmDescrData_Object = MibTableColumn
cfprPkiEpFsmDescrData = _CfprPkiEpFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 6),
    _CfprPkiEpFsmDescrData_Type()
)
cfprPkiEpFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmDescrData.setDescription("Cisco Firepower pki:EpFsm:descr managed object property")
_CfprPkiEpFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprPkiEpFsmFsmStatus_Object = MibTableColumn
cfprPkiEpFsmFsmStatus = _CfprPkiEpFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 7),
    _CfprPkiEpFsmFsmStatus_Type()
)
cfprPkiEpFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmFsmStatus.setDescription("Cisco Firepower pki:EpFsm:fsmStatus managed object property")
_CfprPkiEpFsmProgress_Type = Gauge32
_CfprPkiEpFsmProgress_Object = MibTableColumn
cfprPkiEpFsmProgress = _CfprPkiEpFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 8),
    _CfprPkiEpFsmProgress_Type()
)
cfprPkiEpFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmProgress.setDescription("Cisco Firepower pki:EpFsm:progress managed object property")
_CfprPkiEpFsmRmtErrCode_Type = Gauge32
_CfprPkiEpFsmRmtErrCode_Object = MibTableColumn
cfprPkiEpFsmRmtErrCode = _CfprPkiEpFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 9),
    _CfprPkiEpFsmRmtErrCode_Type()
)
cfprPkiEpFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtErrCode.setDescription("Cisco Firepower pki:EpFsm:rmtErrCode managed object property")
_CfprPkiEpFsmRmtErrDescr_Type = SnmpAdminString
_CfprPkiEpFsmRmtErrDescr_Object = MibTableColumn
cfprPkiEpFsmRmtErrDescr = _CfprPkiEpFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 10),
    _CfprPkiEpFsmRmtErrDescr_Type()
)
cfprPkiEpFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtErrDescr.setDescription("Cisco Firepower pki:EpFsm:rmtErrDescr managed object property")
_CfprPkiEpFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprPkiEpFsmRmtRslt_Object = MibTableColumn
cfprPkiEpFsmRmtRslt = _CfprPkiEpFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 3, 1, 11),
    _CfprPkiEpFsmRmtRslt_Type()
)
cfprPkiEpFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmRmtRslt.setDescription("Cisco Firepower pki:EpFsm:rmtRslt managed object property")
_CfprPkiEpFsmStageTable_Object = MibTable
cfprPkiEpFsmStageTable = _CfprPkiEpFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4)
)
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageTable.setDescription("Cisco Firepower pki:EpFsmStage managed object table")
_CfprPkiEpFsmStageEntry_Object = MibTableRow
cfprPkiEpFsmStageEntry = _CfprPkiEpFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1)
)
cfprPkiEpFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiEpFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageEntry.setDescription("Entry for the cfprPkiEpFsmStageTable table.")
_CfprPkiEpFsmStageInstanceId_Type = CfprManagedObjectId
_CfprPkiEpFsmStageInstanceId_Object = MibTableColumn
cfprPkiEpFsmStageInstanceId = _CfprPkiEpFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 1),
    _CfprPkiEpFsmStageInstanceId_Type()
)
cfprPkiEpFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiEpFsmStageDn_Type = CfprManagedObjectDn
_CfprPkiEpFsmStageDn_Object = MibTableColumn
cfprPkiEpFsmStageDn = _CfprPkiEpFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 2),
    _CfprPkiEpFsmStageDn_Type()
)
cfprPkiEpFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageDn.setDescription("Cisco Firepower pki:EpFsmStage:dn managed object property")
_CfprPkiEpFsmStageRn_Type = SnmpAdminString
_CfprPkiEpFsmStageRn_Object = MibTableColumn
cfprPkiEpFsmStageRn = _CfprPkiEpFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 3),
    _CfprPkiEpFsmStageRn_Type()
)
cfprPkiEpFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageRn.setDescription("Cisco Firepower pki:EpFsmStage:rn managed object property")
_CfprPkiEpFsmStageDescrData_Type = SnmpAdminString
_CfprPkiEpFsmStageDescrData_Object = MibTableColumn
cfprPkiEpFsmStageDescrData = _CfprPkiEpFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 4),
    _CfprPkiEpFsmStageDescrData_Type()
)
cfprPkiEpFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageDescrData.setDescription("Cisco Firepower pki:EpFsmStage:descr managed object property")
_CfprPkiEpFsmStageLastUpdateTime_Type = DateAndTime
_CfprPkiEpFsmStageLastUpdateTime_Object = MibTableColumn
cfprPkiEpFsmStageLastUpdateTime = _CfprPkiEpFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 5),
    _CfprPkiEpFsmStageLastUpdateTime_Type()
)
cfprPkiEpFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageLastUpdateTime.setDescription("Cisco Firepower pki:EpFsmStage:lastUpdateTime managed object property")
_CfprPkiEpFsmStageName_Type = CfprPkiEpFsmStageName
_CfprPkiEpFsmStageName_Object = MibTableColumn
cfprPkiEpFsmStageName = _CfprPkiEpFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 6),
    _CfprPkiEpFsmStageName_Type()
)
cfprPkiEpFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageName.setDescription("Cisco Firepower pki:EpFsmStage:name managed object property")
_CfprPkiEpFsmStageOrder_Type = Gauge32
_CfprPkiEpFsmStageOrder_Object = MibTableColumn
cfprPkiEpFsmStageOrder = _CfprPkiEpFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 7),
    _CfprPkiEpFsmStageOrder_Type()
)
cfprPkiEpFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageOrder.setDescription("Cisco Firepower pki:EpFsmStage:order managed object property")
_CfprPkiEpFsmStageRetry_Type = Gauge32
_CfprPkiEpFsmStageRetry_Object = MibTableColumn
cfprPkiEpFsmStageRetry = _CfprPkiEpFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 8),
    _CfprPkiEpFsmStageRetry_Type()
)
cfprPkiEpFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageRetry.setDescription("Cisco Firepower pki:EpFsmStage:retry managed object property")
_CfprPkiEpFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprPkiEpFsmStageStageStatus_Object = MibTableColumn
cfprPkiEpFsmStageStageStatus = _CfprPkiEpFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 4, 1, 9),
    _CfprPkiEpFsmStageStageStatus_Type()
)
cfprPkiEpFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmStageStageStatus.setDescription("Cisco Firepower pki:EpFsmStage:stageStatus managed object property")
_CfprPkiEpFsmTaskTable_Object = MibTable
cfprPkiEpFsmTaskTable = _CfprPkiEpFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5)
)
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskTable.setDescription("Cisco Firepower pki:EpFsmTask managed object table")
_CfprPkiEpFsmTaskEntry_Object = MibTableRow
cfprPkiEpFsmTaskEntry = _CfprPkiEpFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1)
)
cfprPkiEpFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiEpFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskEntry.setDescription("Entry for the cfprPkiEpFsmTaskTable table.")
_CfprPkiEpFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprPkiEpFsmTaskInstanceId_Object = MibTableColumn
cfprPkiEpFsmTaskInstanceId = _CfprPkiEpFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1, 1),
    _CfprPkiEpFsmTaskInstanceId_Type()
)
cfprPkiEpFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiEpFsmTaskDn_Type = CfprManagedObjectDn
_CfprPkiEpFsmTaskDn_Object = MibTableColumn
cfprPkiEpFsmTaskDn = _CfprPkiEpFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1, 2),
    _CfprPkiEpFsmTaskDn_Type()
)
cfprPkiEpFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskDn.setDescription("Cisco Firepower pki:EpFsmTask:dn managed object property")
_CfprPkiEpFsmTaskRn_Type = SnmpAdminString
_CfprPkiEpFsmTaskRn_Object = MibTableColumn
cfprPkiEpFsmTaskRn = _CfprPkiEpFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1, 3),
    _CfprPkiEpFsmTaskRn_Type()
)
cfprPkiEpFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskRn.setDescription("Cisco Firepower pki:EpFsmTask:rn managed object property")
_CfprPkiEpFsmTaskCompletion_Type = CfprFsmCompletion
_CfprPkiEpFsmTaskCompletion_Object = MibTableColumn
cfprPkiEpFsmTaskCompletion = _CfprPkiEpFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1, 4),
    _CfprPkiEpFsmTaskCompletion_Type()
)
cfprPkiEpFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskCompletion.setDescription("Cisco Firepower pki:EpFsmTask:completion managed object property")
_CfprPkiEpFsmTaskFlags_Type = CfprFsmFlags
_CfprPkiEpFsmTaskFlags_Object = MibTableColumn
cfprPkiEpFsmTaskFlags = _CfprPkiEpFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1, 5),
    _CfprPkiEpFsmTaskFlags_Type()
)
cfprPkiEpFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskFlags.setDescription("Cisco Firepower pki:EpFsmTask:flags managed object property")
_CfprPkiEpFsmTaskItem_Type = CfprPkiEpFsmTaskItem
_CfprPkiEpFsmTaskItem_Object = MibTableColumn
cfprPkiEpFsmTaskItem = _CfprPkiEpFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1, 6),
    _CfprPkiEpFsmTaskItem_Type()
)
cfprPkiEpFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskItem.setDescription("Cisco Firepower pki:EpFsmTask:item managed object property")
_CfprPkiEpFsmTaskSeqId_Type = Gauge32
_CfprPkiEpFsmTaskSeqId_Object = MibTableColumn
cfprPkiEpFsmTaskSeqId = _CfprPkiEpFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 5, 1, 7),
    _CfprPkiEpFsmTaskSeqId_Type()
)
cfprPkiEpFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiEpFsmTaskSeqId.setDescription("Cisco Firepower pki:EpFsmTask:seqId managed object property")
_CfprPkiKeyRingTable_Object = MibTable
cfprPkiKeyRingTable = _CfprPkiKeyRingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6)
)
if mibBuilder.loadTexts:
    cfprPkiKeyRingTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingTable.setDescription("Cisco Firepower pki:KeyRing managed object table")
_CfprPkiKeyRingEntry_Object = MibTableRow
cfprPkiKeyRingEntry = _CfprPkiKeyRingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1)
)
cfprPkiKeyRingEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiKeyRingInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiKeyRingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingEntry.setDescription("Entry for the cfprPkiKeyRingTable table.")
_CfprPkiKeyRingInstanceId_Type = CfprManagedObjectId
_CfprPkiKeyRingInstanceId_Object = MibTableColumn
cfprPkiKeyRingInstanceId = _CfprPkiKeyRingInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 1),
    _CfprPkiKeyRingInstanceId_Type()
)
cfprPkiKeyRingInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiKeyRingInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiKeyRingDn_Type = CfprManagedObjectDn
_CfprPkiKeyRingDn_Object = MibTableColumn
cfprPkiKeyRingDn = _CfprPkiKeyRingDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 2),
    _CfprPkiKeyRingDn_Type()
)
cfprPkiKeyRingDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingDn.setDescription("Cisco Firepower pki:KeyRing:dn managed object property")
_CfprPkiKeyRingRn_Type = SnmpAdminString
_CfprPkiKeyRingRn_Object = MibTableColumn
cfprPkiKeyRingRn = _CfprPkiKeyRingRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 3),
    _CfprPkiKeyRingRn_Type()
)
cfprPkiKeyRingRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingRn.setDescription("Cisco Firepower pki:KeyRing:rn managed object property")
_CfprPkiKeyRingAdminState_Type = CfprPkiKeyringState
_CfprPkiKeyRingAdminState_Object = MibTableColumn
cfprPkiKeyRingAdminState = _CfprPkiKeyRingAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 4),
    _CfprPkiKeyRingAdminState_Type()
)
cfprPkiKeyRingAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingAdminState.setDescription("Cisco Firepower pki:KeyRing:adminState managed object property")
_CfprPkiKeyRingCert_Type = SnmpAdminString
_CfprPkiKeyRingCert_Object = MibTableColumn
cfprPkiKeyRingCert = _CfprPkiKeyRingCert_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 5),
    _CfprPkiKeyRingCert_Type()
)
cfprPkiKeyRingCert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingCert.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingCert.setDescription("Cisco Firepower pki:KeyRing:cert managed object property")
_CfprPkiKeyRingCertStatus_Type = CfprPkiCertStatus
_CfprPkiKeyRingCertStatus_Object = MibTableColumn
cfprPkiKeyRingCertStatus = _CfprPkiKeyRingCertStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 6),
    _CfprPkiKeyRingCertStatus_Type()
)
cfprPkiKeyRingCertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingCertStatus.setDescription("Cisco Firepower pki:KeyRing:certStatus managed object property")
_CfprPkiKeyRingConfigState_Type = CfprAaaConfigState
_CfprPkiKeyRingConfigState_Object = MibTableColumn
cfprPkiKeyRingConfigState = _CfprPkiKeyRingConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 7),
    _CfprPkiKeyRingConfigState_Type()
)
cfprPkiKeyRingConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingConfigState.setDescription("Cisco Firepower pki:KeyRing:configState managed object property")
_CfprPkiKeyRingConfigStatusMessage_Type = SnmpAdminString
_CfprPkiKeyRingConfigStatusMessage_Object = MibTableColumn
cfprPkiKeyRingConfigStatusMessage = _CfprPkiKeyRingConfigStatusMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 8),
    _CfprPkiKeyRingConfigStatusMessage_Type()
)
cfprPkiKeyRingConfigStatusMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingConfigStatusMessage.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingConfigStatusMessage.setDescription("Cisco Firepower pki:KeyRing:configStatusMessage managed object property")
_CfprPkiKeyRingDescr_Type = SnmpAdminString
_CfprPkiKeyRingDescr_Object = MibTableColumn
cfprPkiKeyRingDescr = _CfprPkiKeyRingDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 9),
    _CfprPkiKeyRingDescr_Type()
)
cfprPkiKeyRingDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingDescr.setDescription("Cisco Firepower pki:KeyRing:descr managed object property")
_CfprPkiKeyRingIntId_Type = SnmpAdminString
_CfprPkiKeyRingIntId_Object = MibTableColumn
cfprPkiKeyRingIntId = _CfprPkiKeyRingIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 10),
    _CfprPkiKeyRingIntId_Type()
)
cfprPkiKeyRingIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingIntId.setDescription("Cisco Firepower pki:KeyRing:intId managed object property")
_CfprPkiKeyRingKey_Type = SnmpAdminString
_CfprPkiKeyRingKey_Object = MibTableColumn
cfprPkiKeyRingKey = _CfprPkiKeyRingKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 11),
    _CfprPkiKeyRingKey_Type()
)
cfprPkiKeyRingKey.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingKey.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingKey.setDescription("Cisco Firepower pki:KeyRing:key managed object property")
_CfprPkiKeyRingModulus_Type = CfprPkiModulus
_CfprPkiKeyRingModulus_Object = MibTableColumn
cfprPkiKeyRingModulus = _CfprPkiKeyRingModulus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 12),
    _CfprPkiKeyRingModulus_Type()
)
cfprPkiKeyRingModulus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingModulus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingModulus.setDescription("Cisco Firepower pki:KeyRing:modulus managed object property")
_CfprPkiKeyRingName_Type = SnmpAdminString
_CfprPkiKeyRingName_Object = MibTableColumn
cfprPkiKeyRingName = _CfprPkiKeyRingName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 13),
    _CfprPkiKeyRingName_Type()
)
cfprPkiKeyRingName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingName.setDescription("Cisco Firepower pki:KeyRing:name managed object property")
_CfprPkiKeyRingPolicyLevel_Type = Gauge32
_CfprPkiKeyRingPolicyLevel_Object = MibTableColumn
cfprPkiKeyRingPolicyLevel = _CfprPkiKeyRingPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 14),
    _CfprPkiKeyRingPolicyLevel_Type()
)
cfprPkiKeyRingPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingPolicyLevel.setDescription("Cisco Firepower pki:KeyRing:policyLevel managed object property")
_CfprPkiKeyRingPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPkiKeyRingPolicyOwner_Object = MibTableColumn
cfprPkiKeyRingPolicyOwner = _CfprPkiKeyRingPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 15),
    _CfprPkiKeyRingPolicyOwner_Type()
)
cfprPkiKeyRingPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingPolicyOwner.setDescription("Cisco Firepower pki:KeyRing:policyOwner managed object property")
_CfprPkiKeyRingRegen_Type = TruthValue
_CfprPkiKeyRingRegen_Object = MibTableColumn
cfprPkiKeyRingRegen = _CfprPkiKeyRingRegen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 16),
    _CfprPkiKeyRingRegen_Type()
)
cfprPkiKeyRingRegen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingRegen.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingRegen.setDescription("Cisco Firepower pki:KeyRing:regen managed object property")
_CfprPkiKeyRingTp_Type = SnmpAdminString
_CfprPkiKeyRingTp_Object = MibTableColumn
cfprPkiKeyRingTp = _CfprPkiKeyRingTp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 17),
    _CfprPkiKeyRingTp_Type()
)
cfprPkiKeyRingTp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingTp.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingTp.setDescription("Cisco Firepower pki:KeyRing:tp managed object property")
_CfprPkiKeyRingZeroized_Type = TruthValue
_CfprPkiKeyRingZeroized_Object = MibTableColumn
cfprPkiKeyRingZeroized = _CfprPkiKeyRingZeroized_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 18),
    _CfprPkiKeyRingZeroized_Type()
)
cfprPkiKeyRingZeroized.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingZeroized.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingZeroized.setDescription("Cisco Firepower pki:KeyRing:zeroized managed object property")
_CfprPkiKeyRingEc_Type = CfprPkiEc
_CfprPkiKeyRingEc_Object = MibTableColumn
cfprPkiKeyRingEc = _CfprPkiKeyRingEc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 19),
    _CfprPkiKeyRingEc_Type()
)
cfprPkiKeyRingEc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingEc.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingEc.setDescription("Cisco Firepower pki:KeyRing:ec managed object property")
_CfprPkiKeyRingFqdnEnforce_Type = CfprAaaFqdnEnforceType
_CfprPkiKeyRingFqdnEnforce_Object = MibTableColumn
cfprPkiKeyRingFqdnEnforce = _CfprPkiKeyRingFqdnEnforce_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 20),
    _CfprPkiKeyRingFqdnEnforce_Type()
)
cfprPkiKeyRingFqdnEnforce.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingFqdnEnforce.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingFqdnEnforce.setDescription("Cisco Firepower pki:KeyRing:fqdnEnforce managed object property")
_CfprPkiKeyRingType_Type = CfprPkiType
_CfprPkiKeyRingType_Object = MibTableColumn
cfprPkiKeyRingType = _CfprPkiKeyRingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 6, 1, 21),
    _CfprPkiKeyRingType_Type()
)
cfprPkiKeyRingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiKeyRingType.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiKeyRingType.setDescription("Cisco Firepower pki:KeyRing:type managed object property")
_CfprPkiTPTable_Object = MibTable
cfprPkiTPTable = _CfprPkiTPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7)
)
if mibBuilder.loadTexts:
    cfprPkiTPTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPTable.setDescription("Cisco Firepower pki:TP managed object table")
_CfprPkiTPEntry_Object = MibTableRow
cfprPkiTPEntry = _CfprPkiTPEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1)
)
cfprPkiTPEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiTPInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiTPEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPEntry.setDescription("Entry for the cfprPkiTPTable table.")
_CfprPkiTPInstanceId_Type = CfprManagedObjectId
_CfprPkiTPInstanceId_Object = MibTableColumn
cfprPkiTPInstanceId = _CfprPkiTPInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 1),
    _CfprPkiTPInstanceId_Type()
)
cfprPkiTPInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiTPInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiTPDn_Type = CfprManagedObjectDn
_CfprPkiTPDn_Object = MibTableColumn
cfprPkiTPDn = _CfprPkiTPDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 2),
    _CfprPkiTPDn_Type()
)
cfprPkiTPDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPDn.setDescription("Cisco Firepower pki:TP:dn managed object property")
_CfprPkiTPRn_Type = SnmpAdminString
_CfprPkiTPRn_Object = MibTableColumn
cfprPkiTPRn = _CfprPkiTPRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 3),
    _CfprPkiTPRn_Type()
)
cfprPkiTPRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPRn.setDescription("Cisco Firepower pki:TP:rn managed object property")
_CfprPkiTPCertChain_Type = SnmpAdminString
_CfprPkiTPCertChain_Object = MibTableColumn
cfprPkiTPCertChain = _CfprPkiTPCertChain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 4),
    _CfprPkiTPCertChain_Type()
)
cfprPkiTPCertChain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPCertChain.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPCertChain.setDescription("Cisco Firepower pki:TP:certChain managed object property")
_CfprPkiTPCertStatus_Type = CfprPkiCertStatus
_CfprPkiTPCertStatus_Object = MibTableColumn
cfprPkiTPCertStatus = _CfprPkiTPCertStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 5),
    _CfprPkiTPCertStatus_Type()
)
cfprPkiTPCertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPCertStatus.setDescription("Cisco Firepower pki:TP:certStatus managed object property")
_CfprPkiTPDescr_Type = SnmpAdminString
_CfprPkiTPDescr_Object = MibTableColumn
cfprPkiTPDescr = _CfprPkiTPDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 6),
    _CfprPkiTPDescr_Type()
)
cfprPkiTPDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPDescr.setDescription("Cisco Firepower pki:TP:descr managed object property")
_CfprPkiTPFp_Type = SnmpAdminString
_CfprPkiTPFp_Object = MibTableColumn
cfprPkiTPFp = _CfprPkiTPFp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 7),
    _CfprPkiTPFp_Type()
)
cfprPkiTPFp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPFp.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPFp.setDescription("Cisco Firepower pki:TP:fp managed object property")
_CfprPkiTPIntId_Type = SnmpAdminString
_CfprPkiTPIntId_Object = MibTableColumn
cfprPkiTPIntId = _CfprPkiTPIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 8),
    _CfprPkiTPIntId_Type()
)
cfprPkiTPIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPIntId.setDescription("Cisco Firepower pki:TP:intId managed object property")
_CfprPkiTPName_Type = SnmpAdminString
_CfprPkiTPName_Object = MibTableColumn
cfprPkiTPName = _CfprPkiTPName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 9),
    _CfprPkiTPName_Type()
)
cfprPkiTPName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPName.setDescription("Cisco Firepower pki:TP:name managed object property")
_CfprPkiTPNumCerts_Type = Gauge32
_CfprPkiTPNumCerts_Object = MibTableColumn
cfprPkiTPNumCerts = _CfprPkiTPNumCerts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 10),
    _CfprPkiTPNumCerts_Type()
)
cfprPkiTPNumCerts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPNumCerts.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPNumCerts.setDescription("Cisco Firepower pki:TP:numCerts managed object property")
_CfprPkiTPPolicyLevel_Type = Gauge32
_CfprPkiTPPolicyLevel_Object = MibTableColumn
cfprPkiTPPolicyLevel = _CfprPkiTPPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 11),
    _CfprPkiTPPolicyLevel_Type()
)
cfprPkiTPPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPPolicyLevel.setDescription("Cisco Firepower pki:TP:policyLevel managed object property")
_CfprPkiTPPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPkiTPPolicyOwner_Object = MibTableColumn
cfprPkiTPPolicyOwner = _CfprPkiTPPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 12),
    _CfprPkiTPPolicyOwner_Type()
)
cfprPkiTPPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPPolicyOwner.setDescription("Cisco Firepower pki:TP:policyOwner managed object property")
_CfprPkiTPCertChainDecode_Type = SnmpAdminString
_CfprPkiTPCertChainDecode_Object = MibTableColumn
cfprPkiTPCertChainDecode = _CfprPkiTPCertChainDecode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 7, 1, 13),
    _CfprPkiTPCertChainDecode_Type()
)
cfprPkiTPCertChainDecode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTPCertChainDecode.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTPCertChainDecode.setDescription("Cisco Firepower pki:TP:certChainDecode managed object property")
_CfprPkiCertRevokeTable_Object = MibTable
cfprPkiCertRevokeTable = _CfprPkiCertRevokeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8)
)
if mibBuilder.loadTexts:
    cfprPkiCertRevokeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeTable.setDescription("Cisco Firepower pki:CertRevoke managed object table")
_CfprPkiCertRevokeEntry_Object = MibTableRow
cfprPkiCertRevokeEntry = _CfprPkiCertRevokeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1)
)
cfprPkiCertRevokeEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiCertRevokeInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiCertRevokeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeEntry.setDescription("Entry for the cfprPkiCertRevokeTable table.")
_CfprPkiCertRevokeInstanceId_Type = CfprManagedObjectId
_CfprPkiCertRevokeInstanceId_Object = MibTableColumn
cfprPkiCertRevokeInstanceId = _CfprPkiCertRevokeInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 1),
    _CfprPkiCertRevokeInstanceId_Type()
)
cfprPkiCertRevokeInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiCertRevokeDn_Type = CfprManagedObjectDn
_CfprPkiCertRevokeDn_Object = MibTableColumn
cfprPkiCertRevokeDn = _CfprPkiCertRevokeDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 2),
    _CfprPkiCertRevokeDn_Type()
)
cfprPkiCertRevokeDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeDn.setDescription("Cisco Firepower pki:CertRevoke:dn managed object property")
_CfprPkiCertRevokeRn_Type = SnmpAdminString
_CfprPkiCertRevokeRn_Object = MibTableColumn
cfprPkiCertRevokeRn = _CfprPkiCertRevokeRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 3),
    _CfprPkiCertRevokeRn_Type()
)
cfprPkiCertRevokeRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeRn.setDescription("Cisco Firepower pki:CertRevoke:rn managed object property")
_CfprPkiCertRevokeCertRevokeMethod_Type = CfprPkiCertRevokeMethod
_CfprPkiCertRevokeCertRevokeMethod_Object = MibTableColumn
cfprPkiCertRevokeCertRevokeMethod = _CfprPkiCertRevokeCertRevokeMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 4),
    _CfprPkiCertRevokeCertRevokeMethod_Type()
)
cfprPkiCertRevokeCertRevokeMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCertRevokeMethod.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCertRevokeMethod.setDescription("Cisco Firepower pki:CertRevoke:certRevokeMethod managed object property")
_CfprPkiCertRevokeCertStatus_Type = CfprPkiCertStatus
_CfprPkiCertRevokeCertStatus_Object = MibTableColumn
cfprPkiCertRevokeCertStatus = _CfprPkiCertRevokeCertStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 5),
    _CfprPkiCertRevokeCertStatus_Type()
)
cfprPkiCertRevokeCertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCertStatus.setDescription("Cisco Firepower pki:CertRevoke:certStatus managed object property")
_CfprPkiCertRevokeCrl_Type = SnmpAdminString
_CfprPkiCertRevokeCrl_Object = MibTableColumn
cfprPkiCertRevokeCrl = _CfprPkiCertRevokeCrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 6),
    _CfprPkiCertRevokeCrl_Type()
)
cfprPkiCertRevokeCrl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrl.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrl.setDescription("Cisco Firepower pki:CertRevoke:crl managed object property")
_CfprPkiCertRevokeCrlPollCount_Type = Gauge32
_CfprPkiCertRevokeCrlPollCount_Object = MibTableColumn
cfprPkiCertRevokeCrlPollCount = _CfprPkiCertRevokeCrlPollCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 7),
    _CfprPkiCertRevokeCrlPollCount_Type()
)
cfprPkiCertRevokeCrlPollCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollCount.setDescription("Cisco Firepower pki:CertRevoke:crlPollCount managed object property")
_CfprPkiCertRevokeCrlPollFilename_Type = SnmpAdminString
_CfprPkiCertRevokeCrlPollFilename_Object = MibTableColumn
cfprPkiCertRevokeCrlPollFilename = _CfprPkiCertRevokeCrlPollFilename_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 8),
    _CfprPkiCertRevokeCrlPollFilename_Type()
)
cfprPkiCertRevokeCrlPollFilename.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollFilename.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollFilename.setDescription("Cisco Firepower pki:CertRevoke:crlPollFilename managed object property")
_CfprPkiCertRevokeCrlPollPeriod_Type = Gauge32
_CfprPkiCertRevokeCrlPollPeriod_Object = MibTableColumn
cfprPkiCertRevokeCrlPollPeriod = _CfprPkiCertRevokeCrlPollPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 9),
    _CfprPkiCertRevokeCrlPollPeriod_Type()
)
cfprPkiCertRevokeCrlPollPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollPeriod.setDescription("Cisco Firepower pki:CertRevoke:crlPollPeriod managed object property")
_CfprPkiCertRevokeCrlPollPort_Type = Gauge32
_CfprPkiCertRevokeCrlPollPort_Object = MibTableColumn
cfprPkiCertRevokeCrlPollPort = _CfprPkiCertRevokeCrlPollPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 10),
    _CfprPkiCertRevokeCrlPollPort_Type()
)
cfprPkiCertRevokeCrlPollPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollPort.setDescription("Cisco Firepower pki:CertRevoke:crlPollPort managed object property")
_CfprPkiCertRevokeCrlPollProtocol_Type = CfprPkiTransportNoLocal
_CfprPkiCertRevokeCrlPollProtocol_Object = MibTableColumn
cfprPkiCertRevokeCrlPollProtocol = _CfprPkiCertRevokeCrlPollProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 11),
    _CfprPkiCertRevokeCrlPollProtocol_Type()
)
cfprPkiCertRevokeCrlPollProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollProtocol.setDescription("Cisco Firepower pki:CertRevoke:crlPollProtocol managed object property")
_CfprPkiCertRevokeCrlPollPwd_Type = SnmpAdminString
_CfprPkiCertRevokeCrlPollPwd_Object = MibTableColumn
cfprPkiCertRevokeCrlPollPwd = _CfprPkiCertRevokeCrlPollPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 12),
    _CfprPkiCertRevokeCrlPollPwd_Type()
)
cfprPkiCertRevokeCrlPollPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollPwd.setDescription("Cisco Firepower pki:CertRevoke:crlPollPwd managed object property")
_CfprPkiCertRevokeCrlPollRemotePath_Type = SnmpAdminString
_CfprPkiCertRevokeCrlPollRemotePath_Object = MibTableColumn
cfprPkiCertRevokeCrlPollRemotePath = _CfprPkiCertRevokeCrlPollRemotePath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 13),
    _CfprPkiCertRevokeCrlPollRemotePath_Type()
)
cfprPkiCertRevokeCrlPollRemotePath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollRemotePath.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollRemotePath.setDescription("Cisco Firepower pki:CertRevoke:crlPollRemotePath managed object property")
_CfprPkiCertRevokeCrlPollServer_Type = SnmpAdminString
_CfprPkiCertRevokeCrlPollServer_Object = MibTableColumn
cfprPkiCertRevokeCrlPollServer = _CfprPkiCertRevokeCrlPollServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 14),
    _CfprPkiCertRevokeCrlPollServer_Type()
)
cfprPkiCertRevokeCrlPollServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollServer.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollServer.setDescription("Cisco Firepower pki:CertRevoke:crlPollServer managed object property")
_CfprPkiCertRevokeCrlPollUser_Type = SnmpAdminString
_CfprPkiCertRevokeCrlPollUser_Object = MibTableColumn
cfprPkiCertRevokeCrlPollUser = _CfprPkiCertRevokeCrlPollUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 15),
    _CfprPkiCertRevokeCrlPollUser_Type()
)
cfprPkiCertRevokeCrlPollUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeCrlPollUser.setDescription("Cisco Firepower pki:CertRevoke:crlPollUser managed object property")
_CfprPkiCertRevokeDescr_Type = SnmpAdminString
_CfprPkiCertRevokeDescr_Object = MibTableColumn
cfprPkiCertRevokeDescr = _CfprPkiCertRevokeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 16),
    _CfprPkiCertRevokeDescr_Type()
)
cfprPkiCertRevokeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeDescr.setDescription("Cisco Firepower pki:CertRevoke:descr managed object property")
_CfprPkiCertRevokeIntId_Type = SnmpAdminString
_CfprPkiCertRevokeIntId_Object = MibTableColumn
cfprPkiCertRevokeIntId = _CfprPkiCertRevokeIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 17),
    _CfprPkiCertRevokeIntId_Type()
)
cfprPkiCertRevokeIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeIntId.setDescription("Cisco Firepower pki:CertRevoke:intId managed object property")
_CfprPkiCertRevokeName_Type = SnmpAdminString
_CfprPkiCertRevokeName_Object = MibTableColumn
cfprPkiCertRevokeName = _CfprPkiCertRevokeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 18),
    _CfprPkiCertRevokeName_Type()
)
cfprPkiCertRevokeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokeName.setDescription("Cisco Firepower pki:CertRevoke:name managed object property")
_CfprPkiCertRevokePolicyLevel_Type = Gauge32
_CfprPkiCertRevokePolicyLevel_Object = MibTableColumn
cfprPkiCertRevokePolicyLevel = _CfprPkiCertRevokePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 19),
    _CfprPkiCertRevokePolicyLevel_Type()
)
cfprPkiCertRevokePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokePolicyLevel.setDescription("Cisco Firepower pki:CertRevoke:policyLevel managed object property")
_CfprPkiCertRevokePolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPkiCertRevokePolicyOwner_Object = MibTableColumn
cfprPkiCertRevokePolicyOwner = _CfprPkiCertRevokePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 8, 1, 20),
    _CfprPkiCertRevokePolicyOwner_Type()
)
cfprPkiCertRevokePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiCertRevokePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiCertRevokePolicyOwner.setDescription("Cisco Firepower pki:CertRevoke:policyOwner managed object property")
_CfprPkiImporterTable_Object = MibTable
cfprPkiImporterTable = _CfprPkiImporterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9)
)
if mibBuilder.loadTexts:
    cfprPkiImporterTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterTable.setDescription("Cisco Firepower pki:Importer managed object table")
_CfprPkiImporterEntry_Object = MibTableRow
cfprPkiImporterEntry = _CfprPkiImporterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1)
)
cfprPkiImporterEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiImporterInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiImporterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterEntry.setDescription("Entry for the cfprPkiImporterTable table.")
_CfprPkiImporterInstanceId_Type = CfprManagedObjectId
_CfprPkiImporterInstanceId_Object = MibTableColumn
cfprPkiImporterInstanceId = _CfprPkiImporterInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 1),
    _CfprPkiImporterInstanceId_Type()
)
cfprPkiImporterInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiImporterInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiImporterDn_Type = CfprManagedObjectDn
_CfprPkiImporterDn_Object = MibTableColumn
cfprPkiImporterDn = _CfprPkiImporterDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 2),
    _CfprPkiImporterDn_Type()
)
cfprPkiImporterDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterDn.setDescription("Cisco Firepower pki:Importer:dn managed object property")
_CfprPkiImporterRn_Type = SnmpAdminString
_CfprPkiImporterRn_Object = MibTableColumn
cfprPkiImporterRn = _CfprPkiImporterRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 3),
    _CfprPkiImporterRn_Type()
)
cfprPkiImporterRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterRn.setDescription("Cisco Firepower pki:Importer:rn managed object property")
_CfprPkiImporterAdminState_Type = CfprPkiImportActivity
_CfprPkiImporterAdminState_Object = MibTableColumn
cfprPkiImporterAdminState = _CfprPkiImporterAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 4),
    _CfprPkiImporterAdminState_Type()
)
cfprPkiImporterAdminState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterAdminState.setDescription("Cisco Firepower pki:Importer:adminState managed object property")
_CfprPkiImporterCertStatus_Type = CfprPkiCertStatus
_CfprPkiImporterCertStatus_Object = MibTableColumn
cfprPkiImporterCertStatus = _CfprPkiImporterCertStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 5),
    _CfprPkiImporterCertStatus_Type()
)
cfprPkiImporterCertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterCertStatus.setDescription("Cisco Firepower pki:Importer:certStatus managed object property")
_CfprPkiImporterCrlSize_Type = Gauge32
_CfprPkiImporterCrlSize_Object = MibTableColumn
cfprPkiImporterCrlSize = _CfprPkiImporterCrlSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 6),
    _CfprPkiImporterCrlSize_Type()
)
cfprPkiImporterCrlSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterCrlSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterCrlSize.setDescription("Cisco Firepower pki:Importer:crlSize managed object property")
_CfprPkiImporterDescr_Type = SnmpAdminString
_CfprPkiImporterDescr_Object = MibTableColumn
cfprPkiImporterDescr = _CfprPkiImporterDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 7),
    _CfprPkiImporterDescr_Type()
)
cfprPkiImporterDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterDescr.setDescription("Cisco Firepower pki:Importer:descr managed object property")
_CfprPkiImporterFileName_Type = SnmpAdminString
_CfprPkiImporterFileName_Object = MibTableColumn
cfprPkiImporterFileName = _CfprPkiImporterFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 8),
    _CfprPkiImporterFileName_Type()
)
cfprPkiImporterFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterFileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterFileName.setDescription("Cisco Firepower pki:Importer:fileName managed object property")
_CfprPkiImporterIntId_Type = SnmpAdminString
_CfprPkiImporterIntId_Object = MibTableColumn
cfprPkiImporterIntId = _CfprPkiImporterIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 9),
    _CfprPkiImporterIntId_Type()
)
cfprPkiImporterIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterIntId.setDescription("Cisco Firepower pki:Importer:intId managed object property")
_CfprPkiImporterName_Type = SnmpAdminString
_CfprPkiImporterName_Object = MibTableColumn
cfprPkiImporterName = _CfprPkiImporterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 10),
    _CfprPkiImporterName_Type()
)
cfprPkiImporterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterName.setDescription("Cisco Firepower pki:Importer:name managed object property")
_CfprPkiImporterPolicyLevel_Type = Gauge32
_CfprPkiImporterPolicyLevel_Object = MibTableColumn
cfprPkiImporterPolicyLevel = _CfprPkiImporterPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 11),
    _CfprPkiImporterPolicyLevel_Type()
)
cfprPkiImporterPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterPolicyLevel.setDescription("Cisco Firepower pki:Importer:policyLevel managed object property")
_CfprPkiImporterPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPkiImporterPolicyOwner_Object = MibTableColumn
cfprPkiImporterPolicyOwner = _CfprPkiImporterPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 12),
    _CfprPkiImporterPolicyOwner_Type()
)
cfprPkiImporterPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterPolicyOwner.setDescription("Cisco Firepower pki:Importer:policyOwner managed object property")
_CfprPkiImporterPort_Type = Gauge32
_CfprPkiImporterPort_Object = MibTableColumn
cfprPkiImporterPort = _CfprPkiImporterPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 13),
    _CfprPkiImporterPort_Type()
)
cfprPkiImporterPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterPort.setDescription("Cisco Firepower pki:Importer:port managed object property")
_CfprPkiImporterProtocol_Type = CfprPkiTransport
_CfprPkiImporterProtocol_Object = MibTableColumn
cfprPkiImporterProtocol = _CfprPkiImporterProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 14),
    _CfprPkiImporterProtocol_Type()
)
cfprPkiImporterProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterProtocol.setDescription("Cisco Firepower pki:Importer:protocol managed object property")
_CfprPkiImporterPwd_Type = SnmpAdminString
_CfprPkiImporterPwd_Object = MibTableColumn
cfprPkiImporterPwd = _CfprPkiImporterPwd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 15),
    _CfprPkiImporterPwd_Type()
)
cfprPkiImporterPwd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterPwd.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterPwd.setDescription("Cisco Firepower pki:Importer:pwd managed object property")
_CfprPkiImporterRemotePath_Type = SnmpAdminString
_CfprPkiImporterRemotePath_Object = MibTableColumn
cfprPkiImporterRemotePath = _CfprPkiImporterRemotePath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 16),
    _CfprPkiImporterRemotePath_Type()
)
cfprPkiImporterRemotePath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterRemotePath.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterRemotePath.setDescription("Cisco Firepower pki:Importer:remotePath managed object property")
_CfprPkiImporterServer_Type = SnmpAdminString
_CfprPkiImporterServer_Object = MibTableColumn
cfprPkiImporterServer = _CfprPkiImporterServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 17),
    _CfprPkiImporterServer_Type()
)
cfprPkiImporterServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterServer.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterServer.setDescription("Cisco Firepower pki:Importer:server managed object property")
_CfprPkiImporterTimeStamp_Type = DateAndTime
_CfprPkiImporterTimeStamp_Object = MibTableColumn
cfprPkiImporterTimeStamp = _CfprPkiImporterTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 18),
    _CfprPkiImporterTimeStamp_Type()
)
cfprPkiImporterTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterTimeStamp.setDescription("Cisco Firepower pki:Importer:timeStamp managed object property")
_CfprPkiImporterTransferRate_Type = Integer32
_CfprPkiImporterTransferRate_Object = MibTableColumn
cfprPkiImporterTransferRate = _CfprPkiImporterTransferRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 19),
    _CfprPkiImporterTransferRate_Type()
)
cfprPkiImporterTransferRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterTransferRate.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterTransferRate.setDescription("Cisco Firepower pki:Importer:transferRate managed object property")
_CfprPkiImporterTransferState_Type = CfprPkiTransferState
_CfprPkiImporterTransferState_Object = MibTableColumn
cfprPkiImporterTransferState = _CfprPkiImporterTransferState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 20),
    _CfprPkiImporterTransferState_Type()
)
cfprPkiImporterTransferState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterTransferState.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterTransferState.setDescription("Cisco Firepower pki:Importer:transferState managed object property")
_CfprPkiImporterUser_Type = SnmpAdminString
_CfprPkiImporterUser_Object = MibTableColumn
cfprPkiImporterUser = _CfprPkiImporterUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 9, 1, 21),
    _CfprPkiImporterUser_Type()
)
cfprPkiImporterUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiImporterUser.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiImporterUser.setDescription("Cisco Firepower pki:Importer:user managed object property")
_CfprPkiTpAutoImportTable_Object = MibTable
cfprPkiTpAutoImportTable = _CfprPkiTpAutoImportTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10)
)
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportTable.setDescription("Cisco Firepower pki:TpAutoImport managed object table")
_CfprPkiTpAutoImportEntry_Object = MibTableRow
cfprPkiTpAutoImportEntry = _CfprPkiTpAutoImportEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1)
)
cfprPkiTpAutoImportEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-PKI-MIB", "cfprPkiTpAutoImportInstanceId"),
)
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportEntry.setDescription("Entry for the cfprPkiTpAutoImportTable table.")
_CfprPkiTpAutoImportInstanceId_Type = CfprManagedObjectId
_CfprPkiTpAutoImportInstanceId_Object = MibTableColumn
cfprPkiTpAutoImportInstanceId = _CfprPkiTpAutoImportInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 1),
    _CfprPkiTpAutoImportInstanceId_Type()
)
cfprPkiTpAutoImportInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportInstanceId.setDescription("Instance identifier of the managed object.")
_CfprPkiTpAutoImportDn_Type = CfprManagedObjectDn
_CfprPkiTpAutoImportDn_Object = MibTableColumn
cfprPkiTpAutoImportDn = _CfprPkiTpAutoImportDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 2),
    _CfprPkiTpAutoImportDn_Type()
)
cfprPkiTpAutoImportDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportDn.setDescription("Cisco Firepower pki:TpAutoImport:dn managed object property")
_CfprPkiTpAutoImportRn_Type = SnmpAdminString
_CfprPkiTpAutoImportRn_Object = MibTableColumn
cfprPkiTpAutoImportRn = _CfprPkiTpAutoImportRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 3),
    _CfprPkiTpAutoImportRn_Type()
)
cfprPkiTpAutoImportRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportRn.setDescription("Cisco Firepower pki:TpAutoImport:rn managed object property")
_CfprPkiTpAutoImportCertStatus_Type = CfprPkiCertStatus
_CfprPkiTpAutoImportCertStatus_Object = MibTableColumn
cfprPkiTpAutoImportCertStatus = _CfprPkiTpAutoImportCertStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 4),
    _CfprPkiTpAutoImportCertStatus_Type()
)
cfprPkiTpAutoImportCertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportCertStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportCertStatus.setDescription("Cisco Firepower pki:TpAutoImport:certStatus managed object property")
_CfprPkiTpAutoImportDayRun_Type = TruthValue
_CfprPkiTpAutoImportDayRun_Object = MibTableColumn
cfprPkiTpAutoImportDayRun = _CfprPkiTpAutoImportDayRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 5),
    _CfprPkiTpAutoImportDayRun_Type()
)
cfprPkiTpAutoImportDayRun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportDayRun.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportDayRun.setDescription("Cisco Firepower pki:TpAutoImport:dayRun managed object property")
_CfprPkiTpAutoImportDescr_Type = SnmpAdminString
_CfprPkiTpAutoImportDescr_Object = MibTableColumn
cfprPkiTpAutoImportDescr = _CfprPkiTpAutoImportDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 6),
    _CfprPkiTpAutoImportDescr_Type()
)
cfprPkiTpAutoImportDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportDescr.setDescription("Cisco Firepower pki:TpAutoImport:descr managed object property")
_CfprPkiTpAutoImportImportControlStatus_Type = CfprPkiTpAutoImportImportControlStatus
_CfprPkiTpAutoImportImportControlStatus_Object = MibTableColumn
cfprPkiTpAutoImportImportControlStatus = _CfprPkiTpAutoImportImportControlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 7),
    _CfprPkiTpAutoImportImportControlStatus_Type()
)
cfprPkiTpAutoImportImportControlStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportControlStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportControlStatus.setDescription("Cisco Firepower pki:TpAutoImport:importControlStatus managed object property")
_CfprPkiTpAutoImportImportStatus_Type = TruthValue
_CfprPkiTpAutoImportImportStatus_Object = MibTableColumn
cfprPkiTpAutoImportImportStatus = _CfprPkiTpAutoImportImportStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 8),
    _CfprPkiTpAutoImportImportStatus_Type()
)
cfprPkiTpAutoImportImportStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportStatus.setDescription("Cisco Firepower pki:TpAutoImport:importStatus managed object property")
_CfprPkiTpAutoImportImportTimeHour_Type = Gauge32
_CfprPkiTpAutoImportImportTimeHour_Object = MibTableColumn
cfprPkiTpAutoImportImportTimeHour = _CfprPkiTpAutoImportImportTimeHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 9),
    _CfprPkiTpAutoImportImportTimeHour_Type()
)
cfprPkiTpAutoImportImportTimeHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportTimeHour.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportTimeHour.setDescription("Cisco Firepower pki:TpAutoImport:importTimeHour managed object property")
_CfprPkiTpAutoImportImportTimeMin_Type = Gauge32
_CfprPkiTpAutoImportImportTimeMin_Object = MibTableColumn
cfprPkiTpAutoImportImportTimeMin = _CfprPkiTpAutoImportImportTimeMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 10),
    _CfprPkiTpAutoImportImportTimeMin_Type()
)
cfprPkiTpAutoImportImportTimeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportTimeMin.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportTimeMin.setDescription("Cisco Firepower pki:TpAutoImport:importTimeMin managed object property")
_CfprPkiTpAutoImportImportUrl_Type = SnmpAdminString
_CfprPkiTpAutoImportImportUrl_Object = MibTableColumn
cfprPkiTpAutoImportImportUrl = _CfprPkiTpAutoImportImportUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 11),
    _CfprPkiTpAutoImportImportUrl_Type()
)
cfprPkiTpAutoImportImportUrl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportUrl.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportImportUrl.setDescription("Cisco Firepower pki:TpAutoImport:importUrl managed object property")
_CfprPkiTpAutoImportIntId_Type = SnmpAdminString
_CfprPkiTpAutoImportIntId_Object = MibTableColumn
cfprPkiTpAutoImportIntId = _CfprPkiTpAutoImportIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 12),
    _CfprPkiTpAutoImportIntId_Type()
)
cfprPkiTpAutoImportIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportIntId.setDescription("Cisco Firepower pki:TpAutoImport:intId managed object property")
_CfprPkiTpAutoImportName_Type = SnmpAdminString
_CfprPkiTpAutoImportName_Object = MibTableColumn
cfprPkiTpAutoImportName = _CfprPkiTpAutoImportName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 13),
    _CfprPkiTpAutoImportName_Type()
)
cfprPkiTpAutoImportName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportName.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportName.setDescription("Cisco Firepower pki:TpAutoImport:name managed object property")
_CfprPkiTpAutoImportNumExtractedTpAutoImport_Type = Gauge32
_CfprPkiTpAutoImportNumExtractedTpAutoImport_Object = MibTableColumn
cfprPkiTpAutoImportNumExtractedTpAutoImport = _CfprPkiTpAutoImportNumExtractedTpAutoImport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 14),
    _CfprPkiTpAutoImportNumExtractedTpAutoImport_Type()
)
cfprPkiTpAutoImportNumExtractedTpAutoImport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportNumExtractedTpAutoImport.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportNumExtractedTpAutoImport.setDescription("Cisco Firepower pki:TpAutoImport:numExtractedTpAutoImport managed object property")
_CfprPkiTpAutoImportNumTpAutoImport_Type = Gauge32
_CfprPkiTpAutoImportNumTpAutoImport_Object = MibTableColumn
cfprPkiTpAutoImportNumTpAutoImport = _CfprPkiTpAutoImportNumTpAutoImport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 15),
    _CfprPkiTpAutoImportNumTpAutoImport_Type()
)
cfprPkiTpAutoImportNumTpAutoImport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportNumTpAutoImport.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportNumTpAutoImport.setDescription("Cisco Firepower pki:TpAutoImport:numTpAutoImport managed object property")
_CfprPkiTpAutoImportPolicyLevel_Type = Gauge32
_CfprPkiTpAutoImportPolicyLevel_Object = MibTableColumn
cfprPkiTpAutoImportPolicyLevel = _CfprPkiTpAutoImportPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 16),
    _CfprPkiTpAutoImportPolicyLevel_Type()
)
cfprPkiTpAutoImportPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportPolicyLevel.setDescription("Cisco Firepower pki:TpAutoImport:policyLevel managed object property")
_CfprPkiTpAutoImportPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprPkiTpAutoImportPolicyOwner_Object = MibTableColumn
cfprPkiTpAutoImportPolicyOwner = _CfprPkiTpAutoImportPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 17),
    _CfprPkiTpAutoImportPolicyOwner_Type()
)
cfprPkiTpAutoImportPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportPolicyOwner.setDescription("Cisco Firepower pki:TpAutoImport:policyOwner managed object property")
_CfprPkiTpAutoImportRetryCount_Type = Gauge32
_CfprPkiTpAutoImportRetryCount_Object = MibTableColumn
cfprPkiTpAutoImportRetryCount = _CfprPkiTpAutoImportRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 18),
    _CfprPkiTpAutoImportRetryCount_Type()
)
cfprPkiTpAutoImportRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportRetryCount.setDescription("Cisco Firepower pki:TpAutoImport:retryCount managed object property")
_CfprPkiTpAutoImportRetryDelay_Type = Gauge32
_CfprPkiTpAutoImportRetryDelay_Object = MibTableColumn
cfprPkiTpAutoImportRetryDelay = _CfprPkiTpAutoImportRetryDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 19),
    _CfprPkiTpAutoImportRetryDelay_Type()
)
cfprPkiTpAutoImportRetryDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportRetryDelay.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportRetryDelay.setDescription("Cisco Firepower pki:TpAutoImport:retryDelay managed object property")
_CfprPkiTpAutoImportTriggerRun_Type = TruthValue
_CfprPkiTpAutoImportTriggerRun_Object = MibTableColumn
cfprPkiTpAutoImportTriggerRun = _CfprPkiTpAutoImportTriggerRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 61, 10, 1, 20),
    _CfprPkiTpAutoImportTriggerRun_Type()
)
cfprPkiTpAutoImportTriggerRun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportTriggerRun.setStatus("current")
if mibBuilder.loadTexts:
    cfprPkiTpAutoImportTriggerRun.setDescription("Cisco Firepower pki:TpAutoImport:triggerRun managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-PKI-MIB",
    **{"cfprPkiObjects": cfprPkiObjects,
       "cfprPkiCertReqTable": cfprPkiCertReqTable,
       "cfprPkiCertReqEntry": cfprPkiCertReqEntry,
       "cfprPkiCertReqInstanceId": cfprPkiCertReqInstanceId,
       "cfprPkiCertReqDn": cfprPkiCertReqDn,
       "cfprPkiCertReqRn": cfprPkiCertReqRn,
       "cfprPkiCertReqCountry": cfprPkiCertReqCountry,
       "cfprPkiCertReqDns": cfprPkiCertReqDns,
       "cfprPkiCertReqEmail": cfprPkiCertReqEmail,
       "cfprPkiCertReqIp": cfprPkiCertReqIp,
       "cfprPkiCertReqIpA": cfprPkiCertReqIpA,
       "cfprPkiCertReqIpB": cfprPkiCertReqIpB,
       "cfprPkiCertReqIpv6": cfprPkiCertReqIpv6,
       "cfprPkiCertReqIpv6A": cfprPkiCertReqIpv6A,
       "cfprPkiCertReqIpv6B": cfprPkiCertReqIpv6B,
       "cfprPkiCertReqLocality": cfprPkiCertReqLocality,
       "cfprPkiCertReqOrgName": cfprPkiCertReqOrgName,
       "cfprPkiCertReqOrgUnitName": cfprPkiCertReqOrgUnitName,
       "cfprPkiCertReqPwd": cfprPkiCertReqPwd,
       "cfprPkiCertReqReq": cfprPkiCertReqReq,
       "cfprPkiCertReqState": cfprPkiCertReqState,
       "cfprPkiCertReqSubjName": cfprPkiCertReqSubjName,
       "cfprPkiEpTable": cfprPkiEpTable,
       "cfprPkiEpEntry": cfprPkiEpEntry,
       "cfprPkiEpInstanceId": cfprPkiEpInstanceId,
       "cfprPkiEpDn": cfprPkiEpDn,
       "cfprPkiEpRn": cfprPkiEpRn,
       "cfprPkiEpDescr": cfprPkiEpDescr,
       "cfprPkiEpFsmDescr": cfprPkiEpFsmDescr,
       "cfprPkiEpFsmPrev": cfprPkiEpFsmPrev,
       "cfprPkiEpFsmProgr": cfprPkiEpFsmProgr,
       "cfprPkiEpFsmRmtInvErrCode": cfprPkiEpFsmRmtInvErrCode,
       "cfprPkiEpFsmRmtInvErrDescr": cfprPkiEpFsmRmtInvErrDescr,
       "cfprPkiEpFsmRmtInvRslt": cfprPkiEpFsmRmtInvRslt,
       "cfprPkiEpFsmStageDescr": cfprPkiEpFsmStageDescr,
       "cfprPkiEpFsmStamp": cfprPkiEpFsmStamp,
       "cfprPkiEpFsmStatus": cfprPkiEpFsmStatus,
       "cfprPkiEpFsmTry": cfprPkiEpFsmTry,
       "cfprPkiEpIntId": cfprPkiEpIntId,
       "cfprPkiEpName": cfprPkiEpName,
       "cfprPkiEpPolicyLevel": cfprPkiEpPolicyLevel,
       "cfprPkiEpPolicyOwner": cfprPkiEpPolicyOwner,
       "cfprPkiEpFsmTable": cfprPkiEpFsmTable,
       "cfprPkiEpFsmEntry": cfprPkiEpFsmEntry,
       "cfprPkiEpFsmInstanceId": cfprPkiEpFsmInstanceId,
       "cfprPkiEpFsmDn": cfprPkiEpFsmDn,
       "cfprPkiEpFsmRn": cfprPkiEpFsmRn,
       "cfprPkiEpFsmCompletionTime": cfprPkiEpFsmCompletionTime,
       "cfprPkiEpFsmCurrentFsm": cfprPkiEpFsmCurrentFsm,
       "cfprPkiEpFsmDescrData": cfprPkiEpFsmDescrData,
       "cfprPkiEpFsmFsmStatus": cfprPkiEpFsmFsmStatus,
       "cfprPkiEpFsmProgress": cfprPkiEpFsmProgress,
       "cfprPkiEpFsmRmtErrCode": cfprPkiEpFsmRmtErrCode,
       "cfprPkiEpFsmRmtErrDescr": cfprPkiEpFsmRmtErrDescr,
       "cfprPkiEpFsmRmtRslt": cfprPkiEpFsmRmtRslt,
       "cfprPkiEpFsmStageTable": cfprPkiEpFsmStageTable,
       "cfprPkiEpFsmStageEntry": cfprPkiEpFsmStageEntry,
       "cfprPkiEpFsmStageInstanceId": cfprPkiEpFsmStageInstanceId,
       "cfprPkiEpFsmStageDn": cfprPkiEpFsmStageDn,
       "cfprPkiEpFsmStageRn": cfprPkiEpFsmStageRn,
       "cfprPkiEpFsmStageDescrData": cfprPkiEpFsmStageDescrData,
       "cfprPkiEpFsmStageLastUpdateTime": cfprPkiEpFsmStageLastUpdateTime,
       "cfprPkiEpFsmStageName": cfprPkiEpFsmStageName,
       "cfprPkiEpFsmStageOrder": cfprPkiEpFsmStageOrder,
       "cfprPkiEpFsmStageRetry": cfprPkiEpFsmStageRetry,
       "cfprPkiEpFsmStageStageStatus": cfprPkiEpFsmStageStageStatus,
       "cfprPkiEpFsmTaskTable": cfprPkiEpFsmTaskTable,
       "cfprPkiEpFsmTaskEntry": cfprPkiEpFsmTaskEntry,
       "cfprPkiEpFsmTaskInstanceId": cfprPkiEpFsmTaskInstanceId,
       "cfprPkiEpFsmTaskDn": cfprPkiEpFsmTaskDn,
       "cfprPkiEpFsmTaskRn": cfprPkiEpFsmTaskRn,
       "cfprPkiEpFsmTaskCompletion": cfprPkiEpFsmTaskCompletion,
       "cfprPkiEpFsmTaskFlags": cfprPkiEpFsmTaskFlags,
       "cfprPkiEpFsmTaskItem": cfprPkiEpFsmTaskItem,
       "cfprPkiEpFsmTaskSeqId": cfprPkiEpFsmTaskSeqId,
       "cfprPkiKeyRingTable": cfprPkiKeyRingTable,
       "cfprPkiKeyRingEntry": cfprPkiKeyRingEntry,
       "cfprPkiKeyRingInstanceId": cfprPkiKeyRingInstanceId,
       "cfprPkiKeyRingDn": cfprPkiKeyRingDn,
       "cfprPkiKeyRingRn": cfprPkiKeyRingRn,
       "cfprPkiKeyRingAdminState": cfprPkiKeyRingAdminState,
       "cfprPkiKeyRingCert": cfprPkiKeyRingCert,
       "cfprPkiKeyRingCertStatus": cfprPkiKeyRingCertStatus,
       "cfprPkiKeyRingConfigState": cfprPkiKeyRingConfigState,
       "cfprPkiKeyRingConfigStatusMessage": cfprPkiKeyRingConfigStatusMessage,
       "cfprPkiKeyRingDescr": cfprPkiKeyRingDescr,
       "cfprPkiKeyRingIntId": cfprPkiKeyRingIntId,
       "cfprPkiKeyRingKey": cfprPkiKeyRingKey,
       "cfprPkiKeyRingModulus": cfprPkiKeyRingModulus,
       "cfprPkiKeyRingName": cfprPkiKeyRingName,
       "cfprPkiKeyRingPolicyLevel": cfprPkiKeyRingPolicyLevel,
       "cfprPkiKeyRingPolicyOwner": cfprPkiKeyRingPolicyOwner,
       "cfprPkiKeyRingRegen": cfprPkiKeyRingRegen,
       "cfprPkiKeyRingTp": cfprPkiKeyRingTp,
       "cfprPkiKeyRingZeroized": cfprPkiKeyRingZeroized,
       "cfprPkiKeyRingEc": cfprPkiKeyRingEc,
       "cfprPkiKeyRingFqdnEnforce": cfprPkiKeyRingFqdnEnforce,
       "cfprPkiKeyRingType": cfprPkiKeyRingType,
       "cfprPkiTPTable": cfprPkiTPTable,
       "cfprPkiTPEntry": cfprPkiTPEntry,
       "cfprPkiTPInstanceId": cfprPkiTPInstanceId,
       "cfprPkiTPDn": cfprPkiTPDn,
       "cfprPkiTPRn": cfprPkiTPRn,
       "cfprPkiTPCertChain": cfprPkiTPCertChain,
       "cfprPkiTPCertStatus": cfprPkiTPCertStatus,
       "cfprPkiTPDescr": cfprPkiTPDescr,
       "cfprPkiTPFp": cfprPkiTPFp,
       "cfprPkiTPIntId": cfprPkiTPIntId,
       "cfprPkiTPName": cfprPkiTPName,
       "cfprPkiTPNumCerts": cfprPkiTPNumCerts,
       "cfprPkiTPPolicyLevel": cfprPkiTPPolicyLevel,
       "cfprPkiTPPolicyOwner": cfprPkiTPPolicyOwner,
       "cfprPkiTPCertChainDecode": cfprPkiTPCertChainDecode,
       "cfprPkiCertRevokeTable": cfprPkiCertRevokeTable,
       "cfprPkiCertRevokeEntry": cfprPkiCertRevokeEntry,
       "cfprPkiCertRevokeInstanceId": cfprPkiCertRevokeInstanceId,
       "cfprPkiCertRevokeDn": cfprPkiCertRevokeDn,
       "cfprPkiCertRevokeRn": cfprPkiCertRevokeRn,
       "cfprPkiCertRevokeCertRevokeMethod": cfprPkiCertRevokeCertRevokeMethod,
       "cfprPkiCertRevokeCertStatus": cfprPkiCertRevokeCertStatus,
       "cfprPkiCertRevokeCrl": cfprPkiCertRevokeCrl,
       "cfprPkiCertRevokeCrlPollCount": cfprPkiCertRevokeCrlPollCount,
       "cfprPkiCertRevokeCrlPollFilename": cfprPkiCertRevokeCrlPollFilename,
       "cfprPkiCertRevokeCrlPollPeriod": cfprPkiCertRevokeCrlPollPeriod,
       "cfprPkiCertRevokeCrlPollPort": cfprPkiCertRevokeCrlPollPort,
       "cfprPkiCertRevokeCrlPollProtocol": cfprPkiCertRevokeCrlPollProtocol,
       "cfprPkiCertRevokeCrlPollPwd": cfprPkiCertRevokeCrlPollPwd,
       "cfprPkiCertRevokeCrlPollRemotePath": cfprPkiCertRevokeCrlPollRemotePath,
       "cfprPkiCertRevokeCrlPollServer": cfprPkiCertRevokeCrlPollServer,
       "cfprPkiCertRevokeCrlPollUser": cfprPkiCertRevokeCrlPollUser,
       "cfprPkiCertRevokeDescr": cfprPkiCertRevokeDescr,
       "cfprPkiCertRevokeIntId": cfprPkiCertRevokeIntId,
       "cfprPkiCertRevokeName": cfprPkiCertRevokeName,
       "cfprPkiCertRevokePolicyLevel": cfprPkiCertRevokePolicyLevel,
       "cfprPkiCertRevokePolicyOwner": cfprPkiCertRevokePolicyOwner,
       "cfprPkiImporterTable": cfprPkiImporterTable,
       "cfprPkiImporterEntry": cfprPkiImporterEntry,
       "cfprPkiImporterInstanceId": cfprPkiImporterInstanceId,
       "cfprPkiImporterDn": cfprPkiImporterDn,
       "cfprPkiImporterRn": cfprPkiImporterRn,
       "cfprPkiImporterAdminState": cfprPkiImporterAdminState,
       "cfprPkiImporterCertStatus": cfprPkiImporterCertStatus,
       "cfprPkiImporterCrlSize": cfprPkiImporterCrlSize,
       "cfprPkiImporterDescr": cfprPkiImporterDescr,
       "cfprPkiImporterFileName": cfprPkiImporterFileName,
       "cfprPkiImporterIntId": cfprPkiImporterIntId,
       "cfprPkiImporterName": cfprPkiImporterName,
       "cfprPkiImporterPolicyLevel": cfprPkiImporterPolicyLevel,
       "cfprPkiImporterPolicyOwner": cfprPkiImporterPolicyOwner,
       "cfprPkiImporterPort": cfprPkiImporterPort,
       "cfprPkiImporterProtocol": cfprPkiImporterProtocol,
       "cfprPkiImporterPwd": cfprPkiImporterPwd,
       "cfprPkiImporterRemotePath": cfprPkiImporterRemotePath,
       "cfprPkiImporterServer": cfprPkiImporterServer,
       "cfprPkiImporterTimeStamp": cfprPkiImporterTimeStamp,
       "cfprPkiImporterTransferRate": cfprPkiImporterTransferRate,
       "cfprPkiImporterTransferState": cfprPkiImporterTransferState,
       "cfprPkiImporterUser": cfprPkiImporterUser,
       "cfprPkiTpAutoImportTable": cfprPkiTpAutoImportTable,
       "cfprPkiTpAutoImportEntry": cfprPkiTpAutoImportEntry,
       "cfprPkiTpAutoImportInstanceId": cfprPkiTpAutoImportInstanceId,
       "cfprPkiTpAutoImportDn": cfprPkiTpAutoImportDn,
       "cfprPkiTpAutoImportRn": cfprPkiTpAutoImportRn,
       "cfprPkiTpAutoImportCertStatus": cfprPkiTpAutoImportCertStatus,
       "cfprPkiTpAutoImportDayRun": cfprPkiTpAutoImportDayRun,
       "cfprPkiTpAutoImportDescr": cfprPkiTpAutoImportDescr,
       "cfprPkiTpAutoImportImportControlStatus": cfprPkiTpAutoImportImportControlStatus,
       "cfprPkiTpAutoImportImportStatus": cfprPkiTpAutoImportImportStatus,
       "cfprPkiTpAutoImportImportTimeHour": cfprPkiTpAutoImportImportTimeHour,
       "cfprPkiTpAutoImportImportTimeMin": cfprPkiTpAutoImportImportTimeMin,
       "cfprPkiTpAutoImportImportUrl": cfprPkiTpAutoImportImportUrl,
       "cfprPkiTpAutoImportIntId": cfprPkiTpAutoImportIntId,
       "cfprPkiTpAutoImportName": cfprPkiTpAutoImportName,
       "cfprPkiTpAutoImportNumExtractedTpAutoImport": cfprPkiTpAutoImportNumExtractedTpAutoImport,
       "cfprPkiTpAutoImportNumTpAutoImport": cfprPkiTpAutoImportNumTpAutoImport,
       "cfprPkiTpAutoImportPolicyLevel": cfprPkiTpAutoImportPolicyLevel,
       "cfprPkiTpAutoImportPolicyOwner": cfprPkiTpAutoImportPolicyOwner,
       "cfprPkiTpAutoImportRetryCount": cfprPkiTpAutoImportRetryCount,
       "cfprPkiTpAutoImportRetryDelay": cfprPkiTpAutoImportRetryDelay,
       "cfprPkiTpAutoImportTriggerRun": cfprPkiTpAutoImportTriggerRun}
)
