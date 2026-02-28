# SNMP MIB module (CISCO-FIREPOWER-AP-SYSFILE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-SYSFILE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:22:52 2026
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

(CfprApConditionRemoteInvRslt,
 CfprApFsmCompletion,
 CfprApFsmFlags,
 CfprApFsmFsmStageStatus,
 CfprApNetworkSwitchId,
 CfprApSysfileMutationAction,
 CfprApSysfileMutationFsmCurrentFsm,
 CfprApSysfileMutationFsmStageName,
 CfprApSysfileMutationFsmTaskItem) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApConditionRemoteInvRslt",
    "CfprApFsmCompletion",
    "CfprApFsmFlags",
    "CfprApFsmFsmStageStatus",
    "CfprApNetworkSwitchId",
    "CfprApSysfileMutationAction",
    "CfprApSysfileMutationFsmCurrentFsm",
    "CfprApSysfileMutationFsmStageName",
    "CfprApSysfileMutationFsmTaskItem")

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

cfprApSysfileObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77)
)
if mibBuilder.loadTexts:
    cfprApSysfileObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApSysfileObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApSysfileObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApSysfileObjects.setDescription("MIB representation of the Cisco Firepower SYSFILE management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApSysfileDigestTable_Object = MibTable
cfprApSysfileDigestTable = _CfprApSysfileDigestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1)
)
if mibBuilder.loadTexts:
    cfprApSysfileDigestTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestTable.setDescription("Cisco Firepower sysfile:Digest managed object table")
_CfprApSysfileDigestEntry_Object = MibTableRow
cfprApSysfileDigestEntry = _CfprApSysfileDigestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1)
)
cfprApSysfileDigestEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-SYSFILE-MIB", "cfprApSysfileDigestInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApSysfileDigestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestEntry.setDescription("Entry for the cfprApSysfileDigestTable table.")
_CfprApSysfileDigestInstanceId_Type = CfprApManagedObjectId
_CfprApSysfileDigestInstanceId_Object = MibTableColumn
cfprApSysfileDigestInstanceId = _CfprApSysfileDigestInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 1),
    _CfprApSysfileDigestInstanceId_Type()
)
cfprApSysfileDigestInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApSysfileDigestInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApSysfileDigestDn_Type = CfprApManagedObjectDn
_CfprApSysfileDigestDn_Object = MibTableColumn
cfprApSysfileDigestDn = _CfprApSysfileDigestDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 2),
    _CfprApSysfileDigestDn_Type()
)
cfprApSysfileDigestDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestDn.setDescription("Cisco Firepower sysfile:Digest:dn managed object property")
_CfprApSysfileDigestRn_Type = SnmpAdminString
_CfprApSysfileDigestRn_Object = MibTableColumn
cfprApSysfileDigestRn = _CfprApSysfileDigestRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 3),
    _CfprApSysfileDigestRn_Type()
)
cfprApSysfileDigestRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestRn.setDescription("Cisco Firepower sysfile:Digest:rn managed object property")
_CfprApSysfileDigestCreationTS_Type = Unsigned64
_CfprApSysfileDigestCreationTS_Object = MibTableColumn
cfprApSysfileDigestCreationTS = _CfprApSysfileDigestCreationTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 4),
    _CfprApSysfileDigestCreationTS_Type()
)
cfprApSysfileDigestCreationTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestCreationTS.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestCreationTS.setDescription("Cisco Firepower sysfile:Digest:creationTS managed object property")
_CfprApSysfileDigestDescr_Type = SnmpAdminString
_CfprApSysfileDigestDescr_Object = MibTableColumn
cfprApSysfileDigestDescr = _CfprApSysfileDigestDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 5),
    _CfprApSysfileDigestDescr_Type()
)
cfprApSysfileDigestDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestDescr.setDescription("Cisco Firepower sysfile:Digest:descr managed object property")
_CfprApSysfileDigestName_Type = SnmpAdminString
_CfprApSysfileDigestName_Object = MibTableColumn
cfprApSysfileDigestName = _CfprApSysfileDigestName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 6),
    _CfprApSysfileDigestName_Type()
)
cfprApSysfileDigestName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestName.setDescription("Cisco Firepower sysfile:Digest:name managed object property")
_CfprApSysfileDigestSize_Type = Gauge32
_CfprApSysfileDigestSize_Object = MibTableColumn
cfprApSysfileDigestSize = _CfprApSysfileDigestSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 7),
    _CfprApSysfileDigestSize_Type()
)
cfprApSysfileDigestSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestSize.setDescription("Cisco Firepower sysfile:Digest:size managed object property")
_CfprApSysfileDigestSource_Type = SnmpAdminString
_CfprApSysfileDigestSource_Object = MibTableColumn
cfprApSysfileDigestSource = _CfprApSysfileDigestSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 8),
    _CfprApSysfileDigestSource_Type()
)
cfprApSysfileDigestSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestSource.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestSource.setDescription("Cisco Firepower sysfile:Digest:source managed object property")
_CfprApSysfileDigestSwitchId_Type = CfprApNetworkSwitchId
_CfprApSysfileDigestSwitchId_Object = MibTableColumn
cfprApSysfileDigestSwitchId = _CfprApSysfileDigestSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 9),
    _CfprApSysfileDigestSwitchId_Type()
)
cfprApSysfileDigestSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestSwitchId.setDescription("Cisco Firepower sysfile:Digest:switchId managed object property")
_CfprApSysfileDigestTs_Type = DateAndTime
_CfprApSysfileDigestTs_Object = MibTableColumn
cfprApSysfileDigestTs = _CfprApSysfileDigestTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 10),
    _CfprApSysfileDigestTs_Type()
)
cfprApSysfileDigestTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestTs.setDescription("Cisco Firepower sysfile:Digest:ts managed object property")
_CfprApSysfileDigestUri_Type = SnmpAdminString
_CfprApSysfileDigestUri_Object = MibTableColumn
cfprApSysfileDigestUri = _CfprApSysfileDigestUri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 1, 1, 11),
    _CfprApSysfileDigestUri_Type()
)
cfprApSysfileDigestUri.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileDigestUri.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileDigestUri.setDescription("Cisco Firepower sysfile:Digest:uri managed object property")
_CfprApSysfileMutationTable_Object = MibTable
cfprApSysfileMutationTable = _CfprApSysfileMutationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2)
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationTable.setDescription("Cisco Firepower sysfile:Mutation managed object table")
_CfprApSysfileMutationEntry_Object = MibTableRow
cfprApSysfileMutationEntry = _CfprApSysfileMutationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1)
)
cfprApSysfileMutationEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-SYSFILE-MIB", "cfprApSysfileMutationInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationEntry.setDescription("Entry for the cfprApSysfileMutationTable table.")
_CfprApSysfileMutationInstanceId_Type = CfprApManagedObjectId
_CfprApSysfileMutationInstanceId_Object = MibTableColumn
cfprApSysfileMutationInstanceId = _CfprApSysfileMutationInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 1),
    _CfprApSysfileMutationInstanceId_Type()
)
cfprApSysfileMutationInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApSysfileMutationInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApSysfileMutationDn_Type = CfprApManagedObjectDn
_CfprApSysfileMutationDn_Object = MibTableColumn
cfprApSysfileMutationDn = _CfprApSysfileMutationDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 2),
    _CfprApSysfileMutationDn_Type()
)
cfprApSysfileMutationDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationDn.setDescription("Cisco Firepower sysfile:Mutation:dn managed object property")
_CfprApSysfileMutationRn_Type = SnmpAdminString
_CfprApSysfileMutationRn_Object = MibTableColumn
cfprApSysfileMutationRn = _CfprApSysfileMutationRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 3),
    _CfprApSysfileMutationRn_Type()
)
cfprApSysfileMutationRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationRn.setDescription("Cisco Firepower sysfile:Mutation:rn managed object property")
_CfprApSysfileMutationAction_Type = CfprApSysfileMutationAction
_CfprApSysfileMutationAction_Object = MibTableColumn
cfprApSysfileMutationAction = _CfprApSysfileMutationAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 4),
    _CfprApSysfileMutationAction_Type()
)
cfprApSysfileMutationAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationAction.setDescription("Cisco Firepower sysfile:Mutation:action managed object property")
_CfprApSysfileMutationDescr_Type = SnmpAdminString
_CfprApSysfileMutationDescr_Object = MibTableColumn
cfprApSysfileMutationDescr = _CfprApSysfileMutationDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 5),
    _CfprApSysfileMutationDescr_Type()
)
cfprApSysfileMutationDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationDescr.setDescription("Cisco Firepower sysfile:Mutation:descr managed object property")
_CfprApSysfileMutationFsmDescr_Type = SnmpAdminString
_CfprApSysfileMutationFsmDescr_Object = MibTableColumn
cfprApSysfileMutationFsmDescr = _CfprApSysfileMutationFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 6),
    _CfprApSysfileMutationFsmDescr_Type()
)
cfprApSysfileMutationFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmDescr.setDescription("Cisco Firepower sysfile:Mutation:fsmDescr managed object property")
_CfprApSysfileMutationFsmPrev_Type = SnmpAdminString
_CfprApSysfileMutationFsmPrev_Object = MibTableColumn
cfprApSysfileMutationFsmPrev = _CfprApSysfileMutationFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 7),
    _CfprApSysfileMutationFsmPrev_Type()
)
cfprApSysfileMutationFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmPrev.setDescription("Cisco Firepower sysfile:Mutation:fsmPrev managed object property")
_CfprApSysfileMutationFsmProgr_Type = Gauge32
_CfprApSysfileMutationFsmProgr_Object = MibTableColumn
cfprApSysfileMutationFsmProgr = _CfprApSysfileMutationFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 8),
    _CfprApSysfileMutationFsmProgr_Type()
)
cfprApSysfileMutationFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmProgr.setDescription("Cisco Firepower sysfile:Mutation:fsmProgr managed object property")
_CfprApSysfileMutationFsmRmtInvErrCode_Type = Gauge32
_CfprApSysfileMutationFsmRmtInvErrCode_Object = MibTableColumn
cfprApSysfileMutationFsmRmtInvErrCode = _CfprApSysfileMutationFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 9),
    _CfprApSysfileMutationFsmRmtInvErrCode_Type()
)
cfprApSysfileMutationFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtInvErrCode.setDescription("Cisco Firepower sysfile:Mutation:fsmRmtInvErrCode managed object property")
_CfprApSysfileMutationFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprApSysfileMutationFsmRmtInvErrDescr_Object = MibTableColumn
cfprApSysfileMutationFsmRmtInvErrDescr = _CfprApSysfileMutationFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 10),
    _CfprApSysfileMutationFsmRmtInvErrDescr_Type()
)
cfprApSysfileMutationFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtInvErrDescr.setDescription("Cisco Firepower sysfile:Mutation:fsmRmtInvErrDescr managed object property")
_CfprApSysfileMutationFsmRmtInvRslt_Type = CfprApConditionRemoteInvRslt
_CfprApSysfileMutationFsmRmtInvRslt_Object = MibTableColumn
cfprApSysfileMutationFsmRmtInvRslt = _CfprApSysfileMutationFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 11),
    _CfprApSysfileMutationFsmRmtInvRslt_Type()
)
cfprApSysfileMutationFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtInvRslt.setDescription("Cisco Firepower sysfile:Mutation:fsmRmtInvRslt managed object property")
_CfprApSysfileMutationFsmStageDescr_Type = SnmpAdminString
_CfprApSysfileMutationFsmStageDescr_Object = MibTableColumn
cfprApSysfileMutationFsmStageDescr = _CfprApSysfileMutationFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 12),
    _CfprApSysfileMutationFsmStageDescr_Type()
)
cfprApSysfileMutationFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageDescr.setDescription("Cisco Firepower sysfile:Mutation:fsmStageDescr managed object property")
_CfprApSysfileMutationFsmStamp_Type = DateAndTime
_CfprApSysfileMutationFsmStamp_Object = MibTableColumn
cfprApSysfileMutationFsmStamp = _CfprApSysfileMutationFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 13),
    _CfprApSysfileMutationFsmStamp_Type()
)
cfprApSysfileMutationFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStamp.setDescription("Cisco Firepower sysfile:Mutation:fsmStamp managed object property")
_CfprApSysfileMutationFsmStatus_Type = SnmpAdminString
_CfprApSysfileMutationFsmStatus_Object = MibTableColumn
cfprApSysfileMutationFsmStatus = _CfprApSysfileMutationFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 14),
    _CfprApSysfileMutationFsmStatus_Type()
)
cfprApSysfileMutationFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStatus.setDescription("Cisco Firepower sysfile:Mutation:fsmStatus managed object property")
_CfprApSysfileMutationFsmTry_Type = Gauge32
_CfprApSysfileMutationFsmTry_Object = MibTableColumn
cfprApSysfileMutationFsmTry = _CfprApSysfileMutationFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 2, 1, 15),
    _CfprApSysfileMutationFsmTry_Type()
)
cfprApSysfileMutationFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTry.setDescription("Cisco Firepower sysfile:Mutation:fsmTry managed object property")
_CfprApSysfileMutationFsmTable_Object = MibTable
cfprApSysfileMutationFsmTable = _CfprApSysfileMutationFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3)
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTable.setDescription("Cisco Firepower sysfile:MutationFsm managed object table")
_CfprApSysfileMutationFsmEntry_Object = MibTableRow
cfprApSysfileMutationFsmEntry = _CfprApSysfileMutationFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1)
)
cfprApSysfileMutationFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-SYSFILE-MIB", "cfprApSysfileMutationFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmEntry.setDescription("Entry for the cfprApSysfileMutationFsmTable table.")
_CfprApSysfileMutationFsmInstanceId_Type = CfprApManagedObjectId
_CfprApSysfileMutationFsmInstanceId_Object = MibTableColumn
cfprApSysfileMutationFsmInstanceId = _CfprApSysfileMutationFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 1),
    _CfprApSysfileMutationFsmInstanceId_Type()
)
cfprApSysfileMutationFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApSysfileMutationFsmDn_Type = CfprApManagedObjectDn
_CfprApSysfileMutationFsmDn_Object = MibTableColumn
cfprApSysfileMutationFsmDn = _CfprApSysfileMutationFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 2),
    _CfprApSysfileMutationFsmDn_Type()
)
cfprApSysfileMutationFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmDn.setDescription("Cisco Firepower sysfile:MutationFsm:dn managed object property")
_CfprApSysfileMutationFsmRn_Type = SnmpAdminString
_CfprApSysfileMutationFsmRn_Object = MibTableColumn
cfprApSysfileMutationFsmRn = _CfprApSysfileMutationFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 3),
    _CfprApSysfileMutationFsmRn_Type()
)
cfprApSysfileMutationFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRn.setDescription("Cisco Firepower sysfile:MutationFsm:rn managed object property")
_CfprApSysfileMutationFsmCompletionTime_Type = DateAndTime
_CfprApSysfileMutationFsmCompletionTime_Object = MibTableColumn
cfprApSysfileMutationFsmCompletionTime = _CfprApSysfileMutationFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 4),
    _CfprApSysfileMutationFsmCompletionTime_Type()
)
cfprApSysfileMutationFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmCompletionTime.setDescription("Cisco Firepower sysfile:MutationFsm:completionTime managed object property")
_CfprApSysfileMutationFsmCurrentFsm_Type = CfprApSysfileMutationFsmCurrentFsm
_CfprApSysfileMutationFsmCurrentFsm_Object = MibTableColumn
cfprApSysfileMutationFsmCurrentFsm = _CfprApSysfileMutationFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 5),
    _CfprApSysfileMutationFsmCurrentFsm_Type()
)
cfprApSysfileMutationFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmCurrentFsm.setDescription("Cisco Firepower sysfile:MutationFsm:currentFsm managed object property")
_CfprApSysfileMutationFsmDescrData_Type = SnmpAdminString
_CfprApSysfileMutationFsmDescrData_Object = MibTableColumn
cfprApSysfileMutationFsmDescrData = _CfprApSysfileMutationFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 6),
    _CfprApSysfileMutationFsmDescrData_Type()
)
cfprApSysfileMutationFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmDescrData.setDescription("Cisco Firepower sysfile:MutationFsm:descr managed object property")
_CfprApSysfileMutationFsmFsmStatus_Type = CfprApFsmFsmStageStatus
_CfprApSysfileMutationFsmFsmStatus_Object = MibTableColumn
cfprApSysfileMutationFsmFsmStatus = _CfprApSysfileMutationFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 7),
    _CfprApSysfileMutationFsmFsmStatus_Type()
)
cfprApSysfileMutationFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmFsmStatus.setDescription("Cisco Firepower sysfile:MutationFsm:fsmStatus managed object property")
_CfprApSysfileMutationFsmProgress_Type = Gauge32
_CfprApSysfileMutationFsmProgress_Object = MibTableColumn
cfprApSysfileMutationFsmProgress = _CfprApSysfileMutationFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 8),
    _CfprApSysfileMutationFsmProgress_Type()
)
cfprApSysfileMutationFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmProgress.setDescription("Cisco Firepower sysfile:MutationFsm:progress managed object property")
_CfprApSysfileMutationFsmRmtErrCode_Type = Gauge32
_CfprApSysfileMutationFsmRmtErrCode_Object = MibTableColumn
cfprApSysfileMutationFsmRmtErrCode = _CfprApSysfileMutationFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 9),
    _CfprApSysfileMutationFsmRmtErrCode_Type()
)
cfprApSysfileMutationFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtErrCode.setDescription("Cisco Firepower sysfile:MutationFsm:rmtErrCode managed object property")
_CfprApSysfileMutationFsmRmtErrDescr_Type = SnmpAdminString
_CfprApSysfileMutationFsmRmtErrDescr_Object = MibTableColumn
cfprApSysfileMutationFsmRmtErrDescr = _CfprApSysfileMutationFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 10),
    _CfprApSysfileMutationFsmRmtErrDescr_Type()
)
cfprApSysfileMutationFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtErrDescr.setDescription("Cisco Firepower sysfile:MutationFsm:rmtErrDescr managed object property")
_CfprApSysfileMutationFsmRmtRslt_Type = CfprApConditionRemoteInvRslt
_CfprApSysfileMutationFsmRmtRslt_Object = MibTableColumn
cfprApSysfileMutationFsmRmtRslt = _CfprApSysfileMutationFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 3, 1, 11),
    _CfprApSysfileMutationFsmRmtRslt_Type()
)
cfprApSysfileMutationFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmRmtRslt.setDescription("Cisco Firepower sysfile:MutationFsm:rmtRslt managed object property")
_CfprApSysfileMutationFsmStageTable_Object = MibTable
cfprApSysfileMutationFsmStageTable = _CfprApSysfileMutationFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4)
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageTable.setDescription("Cisco Firepower sysfile:MutationFsmStage managed object table")
_CfprApSysfileMutationFsmStageEntry_Object = MibTableRow
cfprApSysfileMutationFsmStageEntry = _CfprApSysfileMutationFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1)
)
cfprApSysfileMutationFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-SYSFILE-MIB", "cfprApSysfileMutationFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageEntry.setDescription("Entry for the cfprApSysfileMutationFsmStageTable table.")
_CfprApSysfileMutationFsmStageInstanceId_Type = CfprApManagedObjectId
_CfprApSysfileMutationFsmStageInstanceId_Object = MibTableColumn
cfprApSysfileMutationFsmStageInstanceId = _CfprApSysfileMutationFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 1),
    _CfprApSysfileMutationFsmStageInstanceId_Type()
)
cfprApSysfileMutationFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApSysfileMutationFsmStageDn_Type = CfprApManagedObjectDn
_CfprApSysfileMutationFsmStageDn_Object = MibTableColumn
cfprApSysfileMutationFsmStageDn = _CfprApSysfileMutationFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 2),
    _CfprApSysfileMutationFsmStageDn_Type()
)
cfprApSysfileMutationFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageDn.setDescription("Cisco Firepower sysfile:MutationFsmStage:dn managed object property")
_CfprApSysfileMutationFsmStageRn_Type = SnmpAdminString
_CfprApSysfileMutationFsmStageRn_Object = MibTableColumn
cfprApSysfileMutationFsmStageRn = _CfprApSysfileMutationFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 3),
    _CfprApSysfileMutationFsmStageRn_Type()
)
cfprApSysfileMutationFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageRn.setDescription("Cisco Firepower sysfile:MutationFsmStage:rn managed object property")
_CfprApSysfileMutationFsmStageDescrData_Type = SnmpAdminString
_CfprApSysfileMutationFsmStageDescrData_Object = MibTableColumn
cfprApSysfileMutationFsmStageDescrData = _CfprApSysfileMutationFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 4),
    _CfprApSysfileMutationFsmStageDescrData_Type()
)
cfprApSysfileMutationFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageDescrData.setDescription("Cisco Firepower sysfile:MutationFsmStage:descr managed object property")
_CfprApSysfileMutationFsmStageLastUpdateTime_Type = DateAndTime
_CfprApSysfileMutationFsmStageLastUpdateTime_Object = MibTableColumn
cfprApSysfileMutationFsmStageLastUpdateTime = _CfprApSysfileMutationFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 5),
    _CfprApSysfileMutationFsmStageLastUpdateTime_Type()
)
cfprApSysfileMutationFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageLastUpdateTime.setDescription("Cisco Firepower sysfile:MutationFsmStage:lastUpdateTime managed object property")
_CfprApSysfileMutationFsmStageName_Type = CfprApSysfileMutationFsmStageName
_CfprApSysfileMutationFsmStageName_Object = MibTableColumn
cfprApSysfileMutationFsmStageName = _CfprApSysfileMutationFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 6),
    _CfprApSysfileMutationFsmStageName_Type()
)
cfprApSysfileMutationFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageName.setDescription("Cisco Firepower sysfile:MutationFsmStage:name managed object property")
_CfprApSysfileMutationFsmStageOrder_Type = Gauge32
_CfprApSysfileMutationFsmStageOrder_Object = MibTableColumn
cfprApSysfileMutationFsmStageOrder = _CfprApSysfileMutationFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 7),
    _CfprApSysfileMutationFsmStageOrder_Type()
)
cfprApSysfileMutationFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageOrder.setDescription("Cisco Firepower sysfile:MutationFsmStage:order managed object property")
_CfprApSysfileMutationFsmStageRetry_Type = Gauge32
_CfprApSysfileMutationFsmStageRetry_Object = MibTableColumn
cfprApSysfileMutationFsmStageRetry = _CfprApSysfileMutationFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 8),
    _CfprApSysfileMutationFsmStageRetry_Type()
)
cfprApSysfileMutationFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageRetry.setDescription("Cisco Firepower sysfile:MutationFsmStage:retry managed object property")
_CfprApSysfileMutationFsmStageStageStatus_Type = CfprApFsmFsmStageStatus
_CfprApSysfileMutationFsmStageStageStatus_Object = MibTableColumn
cfprApSysfileMutationFsmStageStageStatus = _CfprApSysfileMutationFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 4, 1, 9),
    _CfprApSysfileMutationFsmStageStageStatus_Type()
)
cfprApSysfileMutationFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmStageStageStatus.setDescription("Cisco Firepower sysfile:MutationFsmStage:stageStatus managed object property")
_CfprApSysfileMutationFsmTaskTable_Object = MibTable
cfprApSysfileMutationFsmTaskTable = _CfprApSysfileMutationFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5)
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskTable.setDescription("Cisco Firepower sysfile:MutationFsmTask managed object table")
_CfprApSysfileMutationFsmTaskEntry_Object = MibTableRow
cfprApSysfileMutationFsmTaskEntry = _CfprApSysfileMutationFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1)
)
cfprApSysfileMutationFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-SYSFILE-MIB", "cfprApSysfileMutationFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskEntry.setDescription("Entry for the cfprApSysfileMutationFsmTaskTable table.")
_CfprApSysfileMutationFsmTaskInstanceId_Type = CfprApManagedObjectId
_CfprApSysfileMutationFsmTaskInstanceId_Object = MibTableColumn
cfprApSysfileMutationFsmTaskInstanceId = _CfprApSysfileMutationFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1, 1),
    _CfprApSysfileMutationFsmTaskInstanceId_Type()
)
cfprApSysfileMutationFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApSysfileMutationFsmTaskDn_Type = CfprApManagedObjectDn
_CfprApSysfileMutationFsmTaskDn_Object = MibTableColumn
cfprApSysfileMutationFsmTaskDn = _CfprApSysfileMutationFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1, 2),
    _CfprApSysfileMutationFsmTaskDn_Type()
)
cfprApSysfileMutationFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskDn.setDescription("Cisco Firepower sysfile:MutationFsmTask:dn managed object property")
_CfprApSysfileMutationFsmTaskRn_Type = SnmpAdminString
_CfprApSysfileMutationFsmTaskRn_Object = MibTableColumn
cfprApSysfileMutationFsmTaskRn = _CfprApSysfileMutationFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1, 3),
    _CfprApSysfileMutationFsmTaskRn_Type()
)
cfprApSysfileMutationFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskRn.setDescription("Cisco Firepower sysfile:MutationFsmTask:rn managed object property")
_CfprApSysfileMutationFsmTaskCompletion_Type = CfprApFsmCompletion
_CfprApSysfileMutationFsmTaskCompletion_Object = MibTableColumn
cfprApSysfileMutationFsmTaskCompletion = _CfprApSysfileMutationFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1, 4),
    _CfprApSysfileMutationFsmTaskCompletion_Type()
)
cfprApSysfileMutationFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskCompletion.setDescription("Cisco Firepower sysfile:MutationFsmTask:completion managed object property")
_CfprApSysfileMutationFsmTaskFlags_Type = CfprApFsmFlags
_CfprApSysfileMutationFsmTaskFlags_Object = MibTableColumn
cfprApSysfileMutationFsmTaskFlags = _CfprApSysfileMutationFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1, 5),
    _CfprApSysfileMutationFsmTaskFlags_Type()
)
cfprApSysfileMutationFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskFlags.setDescription("Cisco Firepower sysfile:MutationFsmTask:flags managed object property")
_CfprApSysfileMutationFsmTaskItem_Type = CfprApSysfileMutationFsmTaskItem
_CfprApSysfileMutationFsmTaskItem_Object = MibTableColumn
cfprApSysfileMutationFsmTaskItem = _CfprApSysfileMutationFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1, 6),
    _CfprApSysfileMutationFsmTaskItem_Type()
)
cfprApSysfileMutationFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskItem.setDescription("Cisco Firepower sysfile:MutationFsmTask:item managed object property")
_CfprApSysfileMutationFsmTaskSeqId_Type = Gauge32
_CfprApSysfileMutationFsmTaskSeqId_Object = MibTableColumn
cfprApSysfileMutationFsmTaskSeqId = _CfprApSysfileMutationFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 77, 5, 1, 7),
    _CfprApSysfileMutationFsmTaskSeqId_Type()
)
cfprApSysfileMutationFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApSysfileMutationFsmTaskSeqId.setDescription("Cisco Firepower sysfile:MutationFsmTask:seqId managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-SYSFILE-MIB",
    **{"cfprApSysfileObjects": cfprApSysfileObjects,
       "cfprApSysfileDigestTable": cfprApSysfileDigestTable,
       "cfprApSysfileDigestEntry": cfprApSysfileDigestEntry,
       "cfprApSysfileDigestInstanceId": cfprApSysfileDigestInstanceId,
       "cfprApSysfileDigestDn": cfprApSysfileDigestDn,
       "cfprApSysfileDigestRn": cfprApSysfileDigestRn,
       "cfprApSysfileDigestCreationTS": cfprApSysfileDigestCreationTS,
       "cfprApSysfileDigestDescr": cfprApSysfileDigestDescr,
       "cfprApSysfileDigestName": cfprApSysfileDigestName,
       "cfprApSysfileDigestSize": cfprApSysfileDigestSize,
       "cfprApSysfileDigestSource": cfprApSysfileDigestSource,
       "cfprApSysfileDigestSwitchId": cfprApSysfileDigestSwitchId,
       "cfprApSysfileDigestTs": cfprApSysfileDigestTs,
       "cfprApSysfileDigestUri": cfprApSysfileDigestUri,
       "cfprApSysfileMutationTable": cfprApSysfileMutationTable,
       "cfprApSysfileMutationEntry": cfprApSysfileMutationEntry,
       "cfprApSysfileMutationInstanceId": cfprApSysfileMutationInstanceId,
       "cfprApSysfileMutationDn": cfprApSysfileMutationDn,
       "cfprApSysfileMutationRn": cfprApSysfileMutationRn,
       "cfprApSysfileMutationAction": cfprApSysfileMutationAction,
       "cfprApSysfileMutationDescr": cfprApSysfileMutationDescr,
       "cfprApSysfileMutationFsmDescr": cfprApSysfileMutationFsmDescr,
       "cfprApSysfileMutationFsmPrev": cfprApSysfileMutationFsmPrev,
       "cfprApSysfileMutationFsmProgr": cfprApSysfileMutationFsmProgr,
       "cfprApSysfileMutationFsmRmtInvErrCode": cfprApSysfileMutationFsmRmtInvErrCode,
       "cfprApSysfileMutationFsmRmtInvErrDescr": cfprApSysfileMutationFsmRmtInvErrDescr,
       "cfprApSysfileMutationFsmRmtInvRslt": cfprApSysfileMutationFsmRmtInvRslt,
       "cfprApSysfileMutationFsmStageDescr": cfprApSysfileMutationFsmStageDescr,
       "cfprApSysfileMutationFsmStamp": cfprApSysfileMutationFsmStamp,
       "cfprApSysfileMutationFsmStatus": cfprApSysfileMutationFsmStatus,
       "cfprApSysfileMutationFsmTry": cfprApSysfileMutationFsmTry,
       "cfprApSysfileMutationFsmTable": cfprApSysfileMutationFsmTable,
       "cfprApSysfileMutationFsmEntry": cfprApSysfileMutationFsmEntry,
       "cfprApSysfileMutationFsmInstanceId": cfprApSysfileMutationFsmInstanceId,
       "cfprApSysfileMutationFsmDn": cfprApSysfileMutationFsmDn,
       "cfprApSysfileMutationFsmRn": cfprApSysfileMutationFsmRn,
       "cfprApSysfileMutationFsmCompletionTime": cfprApSysfileMutationFsmCompletionTime,
       "cfprApSysfileMutationFsmCurrentFsm": cfprApSysfileMutationFsmCurrentFsm,
       "cfprApSysfileMutationFsmDescrData": cfprApSysfileMutationFsmDescrData,
       "cfprApSysfileMutationFsmFsmStatus": cfprApSysfileMutationFsmFsmStatus,
       "cfprApSysfileMutationFsmProgress": cfprApSysfileMutationFsmProgress,
       "cfprApSysfileMutationFsmRmtErrCode": cfprApSysfileMutationFsmRmtErrCode,
       "cfprApSysfileMutationFsmRmtErrDescr": cfprApSysfileMutationFsmRmtErrDescr,
       "cfprApSysfileMutationFsmRmtRslt": cfprApSysfileMutationFsmRmtRslt,
       "cfprApSysfileMutationFsmStageTable": cfprApSysfileMutationFsmStageTable,
       "cfprApSysfileMutationFsmStageEntry": cfprApSysfileMutationFsmStageEntry,
       "cfprApSysfileMutationFsmStageInstanceId": cfprApSysfileMutationFsmStageInstanceId,
       "cfprApSysfileMutationFsmStageDn": cfprApSysfileMutationFsmStageDn,
       "cfprApSysfileMutationFsmStageRn": cfprApSysfileMutationFsmStageRn,
       "cfprApSysfileMutationFsmStageDescrData": cfprApSysfileMutationFsmStageDescrData,
       "cfprApSysfileMutationFsmStageLastUpdateTime": cfprApSysfileMutationFsmStageLastUpdateTime,
       "cfprApSysfileMutationFsmStageName": cfprApSysfileMutationFsmStageName,
       "cfprApSysfileMutationFsmStageOrder": cfprApSysfileMutationFsmStageOrder,
       "cfprApSysfileMutationFsmStageRetry": cfprApSysfileMutationFsmStageRetry,
       "cfprApSysfileMutationFsmStageStageStatus": cfprApSysfileMutationFsmStageStageStatus,
       "cfprApSysfileMutationFsmTaskTable": cfprApSysfileMutationFsmTaskTable,
       "cfprApSysfileMutationFsmTaskEntry": cfprApSysfileMutationFsmTaskEntry,
       "cfprApSysfileMutationFsmTaskInstanceId": cfprApSysfileMutationFsmTaskInstanceId,
       "cfprApSysfileMutationFsmTaskDn": cfprApSysfileMutationFsmTaskDn,
       "cfprApSysfileMutationFsmTaskRn": cfprApSysfileMutationFsmTaskRn,
       "cfprApSysfileMutationFsmTaskCompletion": cfprApSysfileMutationFsmTaskCompletion,
       "cfprApSysfileMutationFsmTaskFlags": cfprApSysfileMutationFsmTaskFlags,
       "cfprApSysfileMutationFsmTaskItem": cfprApSysfileMutationFsmTaskItem,
       "cfprApSysfileMutationFsmTaskSeqId": cfprApSysfileMutationFsmTaskSeqId}
)
