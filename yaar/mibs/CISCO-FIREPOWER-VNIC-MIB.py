# SNMP MIB module (CISCO-FIREPOWER-VNIC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-VNIC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:28:37 2026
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

(CfprConditionRemoteInvRslt,
 CfprDpsecForgedTransmit,
 CfprFabricHostPortId,
 CfprFabricSSAPortType,
 CfprFabricVlanSharingType,
 CfprFsmCompletion,
 CfprFsmFlags,
 CfprFsmFsmStageStatus,
 CfprLsConfigState,
 CfprNetworkSwitchId,
 CfprNwctrlAdminState,
 CfprNwctrlLinkFailAction,
 CfprNwctrlRegistrationMode,
 CfprPolicyPolicyOwner,
 CfprVmMgmtPlane,
 CfprVnicAEtherIfType,
 CfprVnicAFcIfType,
 CfprVnicAIpcIfType,
 CfprVnicAScsiIfType,
 CfprVnicAppRole,
 CfprVnicConfigIssues,
 CfprVnicConnectionOwner,
 CfprVnicConnectionType,
 CfprVnicDefBehType,
 CfprVnicDefaultAction,
 CfprVnicDynamicConReqProtection,
 CfprVnicEtherBaseSwitchId,
 CfprVnicEtherType,
 CfprVnicExternalMgmtIPMode,
 CfprVnicFcBasePersBind,
 CfprVnicFcBaseType,
 CfprVnicFcNodeOwner,
 CfprVnicHostNwIOPerfPref,
 CfprVnicIPv4DnsPref,
 CfprVnicIScsiIfDefType,
 CfprVnicIScsiNodeOwner,
 CfprVnicIfOperState,
 CfprVnicInstantiation,
 CfprVnicIpcType,
 CfprVnicL2IfSwitchId,
 CfprVnicLanConnTemplSwitchId,
 CfprVnicLunId,
 CfprVnicPortProfileType,
 CfprVnicProfileConfigQualifier,
 CfprVnicProfileSetFsmCurrentFsm,
 CfprVnicProfileSetFsmStageName,
 CfprVnicProfileSetFsmTaskItem,
 CfprVnicSanConnTemplTarget,
 CfprVnicScsiType,
 CfprVnicTemplateTarget,
 CfprVnicTemplateType,
 CfprVnicVhbaBehPolicyType,
 CfprVnicVirtualizationPreferenceType,
 CfprVnicVnicBehPolicyType,
 CfprVnicVnicBootDev,
 CfprVnicVnicOperHostPort) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-TC-MIB",
    "CfprConditionRemoteInvRslt",
    "CfprDpsecForgedTransmit",
    "CfprFabricHostPortId",
    "CfprFabricSSAPortType",
    "CfprFabricVlanSharingType",
    "CfprFsmCompletion",
    "CfprFsmFlags",
    "CfprFsmFsmStageStatus",
    "CfprLsConfigState",
    "CfprNetworkSwitchId",
    "CfprNwctrlAdminState",
    "CfprNwctrlLinkFailAction",
    "CfprNwctrlRegistrationMode",
    "CfprPolicyPolicyOwner",
    "CfprVmMgmtPlane",
    "CfprVnicAEtherIfType",
    "CfprVnicAFcIfType",
    "CfprVnicAIpcIfType",
    "CfprVnicAScsiIfType",
    "CfprVnicAppRole",
    "CfprVnicConfigIssues",
    "CfprVnicConnectionOwner",
    "CfprVnicConnectionType",
    "CfprVnicDefBehType",
    "CfprVnicDefaultAction",
    "CfprVnicDynamicConReqProtection",
    "CfprVnicEtherBaseSwitchId",
    "CfprVnicEtherType",
    "CfprVnicExternalMgmtIPMode",
    "CfprVnicFcBasePersBind",
    "CfprVnicFcBaseType",
    "CfprVnicFcNodeOwner",
    "CfprVnicHostNwIOPerfPref",
    "CfprVnicIPv4DnsPref",
    "CfprVnicIScsiIfDefType",
    "CfprVnicIScsiNodeOwner",
    "CfprVnicIfOperState",
    "CfprVnicInstantiation",
    "CfprVnicIpcType",
    "CfprVnicL2IfSwitchId",
    "CfprVnicLanConnTemplSwitchId",
    "CfprVnicLunId",
    "CfprVnicPortProfileType",
    "CfprVnicProfileConfigQualifier",
    "CfprVnicProfileSetFsmCurrentFsm",
    "CfprVnicProfileSetFsmStageName",
    "CfprVnicProfileSetFsmTaskItem",
    "CfprVnicSanConnTemplTarget",
    "CfprVnicScsiType",
    "CfprVnicTemplateTarget",
    "CfprVnicTemplateType",
    "CfprVnicVhbaBehPolicyType",
    "CfprVnicVirtualizationPreferenceType",
    "CfprVnicVnicBehPolicyType",
    "CfprVnicVnicBootDev",
    "CfprVnicVnicOperHostPort")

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

cfprVnicObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83)
)
if mibBuilder.loadTexts:
    cfprVnicObjects.setLastUpdated("202405160000Z")
if mibBuilder.loadTexts:
    cfprVnicObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprVnicObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprVnicObjects.setDescription("MIB representation of the Cisco Firepower VNIC management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprVnicBootIpPolicyTable_Object = MibTable
cfprVnicBootIpPolicyTable = _CfprVnicBootIpPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1)
)
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyTable.setDescription("Cisco Firepower vnic:BootIpPolicy managed object table")
_CfprVnicBootIpPolicyEntry_Object = MibTableRow
cfprVnicBootIpPolicyEntry = _CfprVnicBootIpPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1)
)
cfprVnicBootIpPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicBootIpPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyEntry.setDescription("Entry for the cfprVnicBootIpPolicyTable table.")
_CfprVnicBootIpPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicBootIpPolicyInstanceId_Object = MibTableColumn
cfprVnicBootIpPolicyInstanceId = _CfprVnicBootIpPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 1),
    _CfprVnicBootIpPolicyInstanceId_Type()
)
cfprVnicBootIpPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicBootIpPolicyDn_Type = CfprManagedObjectDn
_CfprVnicBootIpPolicyDn_Object = MibTableColumn
cfprVnicBootIpPolicyDn = _CfprVnicBootIpPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 2),
    _CfprVnicBootIpPolicyDn_Type()
)
cfprVnicBootIpPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyDn.setDescription("Cisco Firepower vnic:BootIpPolicy:dn managed object property")
_CfprVnicBootIpPolicyRn_Type = SnmpAdminString
_CfprVnicBootIpPolicyRn_Object = MibTableColumn
cfprVnicBootIpPolicyRn = _CfprVnicBootIpPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 3),
    _CfprVnicBootIpPolicyRn_Type()
)
cfprVnicBootIpPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyRn.setDescription("Cisco Firepower vnic:BootIpPolicy:rn managed object property")
_CfprVnicBootIpPolicyDescr_Type = SnmpAdminString
_CfprVnicBootIpPolicyDescr_Object = MibTableColumn
cfprVnicBootIpPolicyDescr = _CfprVnicBootIpPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 4),
    _CfprVnicBootIpPolicyDescr_Type()
)
cfprVnicBootIpPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyDescr.setDescription("Cisco Firepower vnic:BootIpPolicy:descr managed object property")
_CfprVnicBootIpPolicyIntId_Type = SnmpAdminString
_CfprVnicBootIpPolicyIntId_Object = MibTableColumn
cfprVnicBootIpPolicyIntId = _CfprVnicBootIpPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 5),
    _CfprVnicBootIpPolicyIntId_Type()
)
cfprVnicBootIpPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyIntId.setDescription("Cisco Firepower vnic:BootIpPolicy:intId managed object property")
_CfprVnicBootIpPolicyName_Type = SnmpAdminString
_CfprVnicBootIpPolicyName_Object = MibTableColumn
cfprVnicBootIpPolicyName = _CfprVnicBootIpPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 6),
    _CfprVnicBootIpPolicyName_Type()
)
cfprVnicBootIpPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyName.setDescription("Cisco Firepower vnic:BootIpPolicy:name managed object property")
_CfprVnicBootIpPolicyPolicyLevel_Type = Gauge32
_CfprVnicBootIpPolicyPolicyLevel_Object = MibTableColumn
cfprVnicBootIpPolicyPolicyLevel = _CfprVnicBootIpPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 7),
    _CfprVnicBootIpPolicyPolicyLevel_Type()
)
cfprVnicBootIpPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyPolicyLevel.setDescription("Cisco Firepower vnic:BootIpPolicy:policyLevel managed object property")
_CfprVnicBootIpPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicBootIpPolicyPolicyOwner_Object = MibTableColumn
cfprVnicBootIpPolicyPolicyOwner = _CfprVnicBootIpPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 8),
    _CfprVnicBootIpPolicyPolicyOwner_Type()
)
cfprVnicBootIpPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyPolicyOwner.setDescription("Cisco Firepower vnic:BootIpPolicy:policyOwner managed object property")
_CfprVnicBootIpPolicyPoolName_Type = SnmpAdminString
_CfprVnicBootIpPolicyPoolName_Object = MibTableColumn
cfprVnicBootIpPolicyPoolName = _CfprVnicBootIpPolicyPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 1, 1, 9),
    _CfprVnicBootIpPolicyPoolName_Type()
)
cfprVnicBootIpPolicyPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootIpPolicyPoolName.setDescription("Cisco Firepower vnic:BootIpPolicy:poolName managed object property")
_CfprVnicBootTargetTable_Object = MibTable
cfprVnicBootTargetTable = _CfprVnicBootTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 2)
)
if mibBuilder.loadTexts:
    cfprVnicBootTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootTargetTable.setDescription("Cisco Firepower vnic:BootTarget managed object table")
_CfprVnicBootTargetEntry_Object = MibTableRow
cfprVnicBootTargetEntry = _CfprVnicBootTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 2, 1)
)
cfprVnicBootTargetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicBootTargetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicBootTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootTargetEntry.setDescription("Entry for the cfprVnicBootTargetTable table.")
_CfprVnicBootTargetInstanceId_Type = CfprManagedObjectId
_CfprVnicBootTargetInstanceId_Object = MibTableColumn
cfprVnicBootTargetInstanceId = _CfprVnicBootTargetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 2, 1, 1),
    _CfprVnicBootTargetInstanceId_Type()
)
cfprVnicBootTargetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicBootTargetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootTargetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicBootTargetDn_Type = CfprManagedObjectDn
_CfprVnicBootTargetDn_Object = MibTableColumn
cfprVnicBootTargetDn = _CfprVnicBootTargetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 2, 1, 2),
    _CfprVnicBootTargetDn_Type()
)
cfprVnicBootTargetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootTargetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootTargetDn.setDescription("Cisco Firepower vnic:BootTarget:dn managed object property")
_CfprVnicBootTargetRn_Type = SnmpAdminString
_CfprVnicBootTargetRn_Object = MibTableColumn
cfprVnicBootTargetRn = _CfprVnicBootTargetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 2, 1, 3),
    _CfprVnicBootTargetRn_Type()
)
cfprVnicBootTargetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootTargetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootTargetRn.setDescription("Cisco Firepower vnic:BootTarget:rn managed object property")
_CfprVnicBootTargetLun_Type = SnmpAdminString
_CfprVnicBootTargetLun_Object = MibTableColumn
cfprVnicBootTargetLun = _CfprVnicBootTargetLun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 2, 1, 4),
    _CfprVnicBootTargetLun_Type()
)
cfprVnicBootTargetLun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootTargetLun.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootTargetLun.setDescription("Cisco Firepower vnic:BootTarget:lun managed object property")
_CfprVnicBootTargetWwn_Type = Unsigned64
_CfprVnicBootTargetWwn_Object = MibTableColumn
cfprVnicBootTargetWwn = _CfprVnicBootTargetWwn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 2, 1, 5),
    _CfprVnicBootTargetWwn_Type()
)
cfprVnicBootTargetWwn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicBootTargetWwn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicBootTargetWwn.setDescription("Cisco Firepower vnic:BootTarget:wwn managed object property")
_CfprVnicConnDefTable_Object = MibTable
cfprVnicConnDefTable = _CfprVnicConnDefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3)
)
if mibBuilder.loadTexts:
    cfprVnicConnDefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefTable.setDescription("Cisco Firepower vnic:ConnDef managed object table")
_CfprVnicConnDefEntry_Object = MibTableRow
cfprVnicConnDefEntry = _CfprVnicConnDefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1)
)
cfprVnicConnDefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicConnDefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicConnDefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefEntry.setDescription("Entry for the cfprVnicConnDefTable table.")
_CfprVnicConnDefInstanceId_Type = CfprManagedObjectId
_CfprVnicConnDefInstanceId_Object = MibTableColumn
cfprVnicConnDefInstanceId = _CfprVnicConnDefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 1),
    _CfprVnicConnDefInstanceId_Type()
)
cfprVnicConnDefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicConnDefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicConnDefDn_Type = CfprManagedObjectDn
_CfprVnicConnDefDn_Object = MibTableColumn
cfprVnicConnDefDn = _CfprVnicConnDefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 2),
    _CfprVnicConnDefDn_Type()
)
cfprVnicConnDefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicConnDefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefDn.setDescription("Cisco Firepower vnic:ConnDef:dn managed object property")
_CfprVnicConnDefRn_Type = SnmpAdminString
_CfprVnicConnDefRn_Object = MibTableColumn
cfprVnicConnDefRn = _CfprVnicConnDefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 3),
    _CfprVnicConnDefRn_Type()
)
cfprVnicConnDefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicConnDefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefRn.setDescription("Cisco Firepower vnic:ConnDef:rn managed object property")
_CfprVnicConnDefFltAggr_Type = Unsigned64
_CfprVnicConnDefFltAggr_Object = MibTableColumn
cfprVnicConnDefFltAggr = _CfprVnicConnDefFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 4),
    _CfprVnicConnDefFltAggr_Type()
)
cfprVnicConnDefFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicConnDefFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefFltAggr.setDescription("Cisco Firepower vnic:ConnDef:fltAggr managed object property")
_CfprVnicConnDefLanConnPolicyName_Type = SnmpAdminString
_CfprVnicConnDefLanConnPolicyName_Object = MibTableColumn
cfprVnicConnDefLanConnPolicyName = _CfprVnicConnDefLanConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 5),
    _CfprVnicConnDefLanConnPolicyName_Type()
)
cfprVnicConnDefLanConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicConnDefLanConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefLanConnPolicyName.setDescription("Cisco Firepower vnic:ConnDef:lanConnPolicyName managed object property")
_CfprVnicConnDefOperLanConnPolicyName_Type = SnmpAdminString
_CfprVnicConnDefOperLanConnPolicyName_Object = MibTableColumn
cfprVnicConnDefOperLanConnPolicyName = _CfprVnicConnDefOperLanConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 6),
    _CfprVnicConnDefOperLanConnPolicyName_Type()
)
cfprVnicConnDefOperLanConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicConnDefOperLanConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefOperLanConnPolicyName.setDescription("Cisco Firepower vnic:ConnDef:operLanConnPolicyName managed object property")
_CfprVnicConnDefOperSanConnPolicyName_Type = SnmpAdminString
_CfprVnicConnDefOperSanConnPolicyName_Object = MibTableColumn
cfprVnicConnDefOperSanConnPolicyName = _CfprVnicConnDefOperSanConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 7),
    _CfprVnicConnDefOperSanConnPolicyName_Type()
)
cfprVnicConnDefOperSanConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicConnDefOperSanConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefOperSanConnPolicyName.setDescription("Cisco Firepower vnic:ConnDef:operSanConnPolicyName managed object property")
_CfprVnicConnDefSanConnPolicyName_Type = SnmpAdminString
_CfprVnicConnDefSanConnPolicyName_Object = MibTableColumn
cfprVnicConnDefSanConnPolicyName = _CfprVnicConnDefSanConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 3, 1, 8),
    _CfprVnicConnDefSanConnPolicyName_Type()
)
cfprVnicConnDefSanConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicConnDefSanConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicConnDefSanConnPolicyName.setDescription("Cisco Firepower vnic:ConnDef:sanConnPolicyName managed object property")
_CfprVnicDefBehTable_Object = MibTable
cfprVnicDefBehTable = _CfprVnicDefBehTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4)
)
if mibBuilder.loadTexts:
    cfprVnicDefBehTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehTable.setDescription("Cisco Firepower vnic:DefBeh managed object table")
_CfprVnicDefBehEntry_Object = MibTableRow
cfprVnicDefBehEntry = _CfprVnicDefBehEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1)
)
cfprVnicDefBehEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicDefBehInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicDefBehEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehEntry.setDescription("Entry for the cfprVnicDefBehTable table.")
_CfprVnicDefBehInstanceId_Type = CfprManagedObjectId
_CfprVnicDefBehInstanceId_Object = MibTableColumn
cfprVnicDefBehInstanceId = _CfprVnicDefBehInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 1),
    _CfprVnicDefBehInstanceId_Type()
)
cfprVnicDefBehInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicDefBehInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicDefBehDn_Type = CfprManagedObjectDn
_CfprVnicDefBehDn_Object = MibTableColumn
cfprVnicDefBehDn = _CfprVnicDefBehDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 2),
    _CfprVnicDefBehDn_Type()
)
cfprVnicDefBehDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehDn.setDescription("Cisco Firepower vnic:DefBeh:dn managed object property")
_CfprVnicDefBehRn_Type = SnmpAdminString
_CfprVnicDefBehRn_Object = MibTableColumn
cfprVnicDefBehRn = _CfprVnicDefBehRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 3),
    _CfprVnicDefBehRn_Type()
)
cfprVnicDefBehRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehRn.setDescription("Cisco Firepower vnic:DefBeh:rn managed object property")
_CfprVnicDefBehAction_Type = CfprVnicDefaultAction
_CfprVnicDefBehAction_Object = MibTableColumn
cfprVnicDefBehAction = _CfprVnicDefBehAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 4),
    _CfprVnicDefBehAction_Type()
)
cfprVnicDefBehAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehAction.setDescription("Cisco Firepower vnic:DefBeh:action managed object property")
_CfprVnicDefBehDescr_Type = SnmpAdminString
_CfprVnicDefBehDescr_Object = MibTableColumn
cfprVnicDefBehDescr = _CfprVnicDefBehDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 5),
    _CfprVnicDefBehDescr_Type()
)
cfprVnicDefBehDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehDescr.setDescription("Cisco Firepower vnic:DefBeh:descr managed object property")
_CfprVnicDefBehIntId_Type = SnmpAdminString
_CfprVnicDefBehIntId_Object = MibTableColumn
cfprVnicDefBehIntId = _CfprVnicDefBehIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 6),
    _CfprVnicDefBehIntId_Type()
)
cfprVnicDefBehIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehIntId.setDescription("Cisco Firepower vnic:DefBeh:intId managed object property")
_CfprVnicDefBehName_Type = SnmpAdminString
_CfprVnicDefBehName_Object = MibTableColumn
cfprVnicDefBehName = _CfprVnicDefBehName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 7),
    _CfprVnicDefBehName_Type()
)
cfprVnicDefBehName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehName.setDescription("Cisco Firepower vnic:DefBeh:name managed object property")
_CfprVnicDefBehNwTemplName_Type = SnmpAdminString
_CfprVnicDefBehNwTemplName_Object = MibTableColumn
cfprVnicDefBehNwTemplName = _CfprVnicDefBehNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 8),
    _CfprVnicDefBehNwTemplName_Type()
)
cfprVnicDefBehNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehNwTemplName.setDescription("Cisco Firepower vnic:DefBeh:nwTemplName managed object property")
_CfprVnicDefBehPolicyLevel_Type = Gauge32
_CfprVnicDefBehPolicyLevel_Object = MibTableColumn
cfprVnicDefBehPolicyLevel = _CfprVnicDefBehPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 9),
    _CfprVnicDefBehPolicyLevel_Type()
)
cfprVnicDefBehPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehPolicyLevel.setDescription("Cisco Firepower vnic:DefBeh:policyLevel managed object property")
_CfprVnicDefBehPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicDefBehPolicyOwner_Object = MibTableColumn
cfprVnicDefBehPolicyOwner = _CfprVnicDefBehPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 10),
    _CfprVnicDefBehPolicyOwner_Type()
)
cfprVnicDefBehPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehPolicyOwner.setDescription("Cisco Firepower vnic:DefBeh:policyOwner managed object property")
_CfprVnicDefBehType_Type = CfprVnicDefBehType
_CfprVnicDefBehType_Object = MibTableColumn
cfprVnicDefBehType = _CfprVnicDefBehType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 4, 1, 11),
    _CfprVnicDefBehType_Type()
)
cfprVnicDefBehType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDefBehType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDefBehType.setDescription("Cisco Firepower vnic:DefBeh:type managed object property")
_CfprVnicDynamicConTable_Object = MibTable
cfprVnicDynamicConTable = _CfprVnicDynamicConTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5)
)
if mibBuilder.loadTexts:
    cfprVnicDynamicConTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConTable.setDescription("Cisco Firepower vnic:DynamicCon managed object table")
_CfprVnicDynamicConEntry_Object = MibTableRow
cfprVnicDynamicConEntry = _CfprVnicDynamicConEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1)
)
cfprVnicDynamicConEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicDynamicConInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicDynamicConEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConEntry.setDescription("Entry for the cfprVnicDynamicConTable table.")
_CfprVnicDynamicConInstanceId_Type = CfprManagedObjectId
_CfprVnicDynamicConInstanceId_Object = MibTableColumn
cfprVnicDynamicConInstanceId = _CfprVnicDynamicConInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 1),
    _CfprVnicDynamicConInstanceId_Type()
)
cfprVnicDynamicConInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicDynamicConInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicDynamicConDn_Type = CfprManagedObjectDn
_CfprVnicDynamicConDn_Object = MibTableColumn
cfprVnicDynamicConDn = _CfprVnicDynamicConDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 2),
    _CfprVnicDynamicConDn_Type()
)
cfprVnicDynamicConDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConDn.setDescription("Cisco Firepower vnic:DynamicCon:dn managed object property")
_CfprVnicDynamicConRn_Type = SnmpAdminString
_CfprVnicDynamicConRn_Object = MibTableColumn
cfprVnicDynamicConRn = _CfprVnicDynamicConRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 3),
    _CfprVnicDynamicConRn_Type()
)
cfprVnicDynamicConRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConRn.setDescription("Cisco Firepower vnic:DynamicCon:rn managed object property")
_CfprVnicDynamicConAdaptorProfileName_Type = SnmpAdminString
_CfprVnicDynamicConAdaptorProfileName_Object = MibTableColumn
cfprVnicDynamicConAdaptorProfileName = _CfprVnicDynamicConAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 4),
    _CfprVnicDynamicConAdaptorProfileName_Type()
)
cfprVnicDynamicConAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConAdaptorProfileName.setDescription("Cisco Firepower vnic:DynamicCon:adaptorProfileName managed object property")
_CfprVnicDynamicConDescr_Type = SnmpAdminString
_CfprVnicDynamicConDescr_Object = MibTableColumn
cfprVnicDynamicConDescr = _CfprVnicDynamicConDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 5),
    _CfprVnicDynamicConDescr_Type()
)
cfprVnicDynamicConDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConDescr.setDescription("Cisco Firepower vnic:DynamicCon:descr managed object property")
_CfprVnicDynamicConDynamicEth_Type = Gauge32
_CfprVnicDynamicConDynamicEth_Object = MibTableColumn
cfprVnicDynamicConDynamicEth = _CfprVnicDynamicConDynamicEth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 6),
    _CfprVnicDynamicConDynamicEth_Type()
)
cfprVnicDynamicConDynamicEth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConDynamicEth.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConDynamicEth.setDescription("Cisco Firepower vnic:DynamicCon:dynamicEth managed object property")
_CfprVnicDynamicConIntId_Type = SnmpAdminString
_CfprVnicDynamicConIntId_Object = MibTableColumn
cfprVnicDynamicConIntId = _CfprVnicDynamicConIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 7),
    _CfprVnicDynamicConIntId_Type()
)
cfprVnicDynamicConIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConIntId.setDescription("Cisco Firepower vnic:DynamicCon:intId managed object property")
_CfprVnicDynamicConMtu_Type = Gauge32
_CfprVnicDynamicConMtu_Object = MibTableColumn
cfprVnicDynamicConMtu = _CfprVnicDynamicConMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 8),
    _CfprVnicDynamicConMtu_Type()
)
cfprVnicDynamicConMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConMtu.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConMtu.setDescription("Cisco Firepower vnic:DynamicCon:mtu managed object property")
_CfprVnicDynamicConName_Type = SnmpAdminString
_CfprVnicDynamicConName_Object = MibTableColumn
cfprVnicDynamicConName = _CfprVnicDynamicConName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 9),
    _CfprVnicDynamicConName_Type()
)
cfprVnicDynamicConName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConName.setDescription("Cisco Firepower vnic:DynamicCon:name managed object property")
_CfprVnicDynamicConNamingPrefix_Type = SnmpAdminString
_CfprVnicDynamicConNamingPrefix_Object = MibTableColumn
cfprVnicDynamicConNamingPrefix = _CfprVnicDynamicConNamingPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 10),
    _CfprVnicDynamicConNamingPrefix_Type()
)
cfprVnicDynamicConNamingPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConNamingPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConNamingPrefix.setDescription("Cisco Firepower vnic:DynamicCon:namingPrefix managed object property")
_CfprVnicDynamicConPolicyLevel_Type = Gauge32
_CfprVnicDynamicConPolicyLevel_Object = MibTableColumn
cfprVnicDynamicConPolicyLevel = _CfprVnicDynamicConPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 11),
    _CfprVnicDynamicConPolicyLevel_Type()
)
cfprVnicDynamicConPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyLevel.setDescription("Cisco Firepower vnic:DynamicCon:policyLevel managed object property")
_CfprVnicDynamicConPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicDynamicConPolicyOwner_Object = MibTableColumn
cfprVnicDynamicConPolicyOwner = _CfprVnicDynamicConPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 12),
    _CfprVnicDynamicConPolicyOwner_Type()
)
cfprVnicDynamicConPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyOwner.setDescription("Cisco Firepower vnic:DynamicCon:policyOwner managed object property")
_CfprVnicDynamicConProtection_Type = CfprVnicDynamicConReqProtection
_CfprVnicDynamicConProtection_Object = MibTableColumn
cfprVnicDynamicConProtection = _CfprVnicDynamicConProtection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 5, 1, 13),
    _CfprVnicDynamicConProtection_Type()
)
cfprVnicDynamicConProtection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConProtection.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConProtection.setDescription("Cisco Firepower vnic:DynamicCon:protection managed object property")
_CfprVnicDynamicConPolicyTable_Object = MibTable
cfprVnicDynamicConPolicyTable = _CfprVnicDynamicConPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6)
)
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyTable.setDescription("Cisco Firepower vnic:DynamicConPolicy managed object table")
_CfprVnicDynamicConPolicyEntry_Object = MibTableRow
cfprVnicDynamicConPolicyEntry = _CfprVnicDynamicConPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1)
)
cfprVnicDynamicConPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicDynamicConPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyEntry.setDescription("Entry for the cfprVnicDynamicConPolicyTable table.")
_CfprVnicDynamicConPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicDynamicConPolicyInstanceId_Object = MibTableColumn
cfprVnicDynamicConPolicyInstanceId = _CfprVnicDynamicConPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 1),
    _CfprVnicDynamicConPolicyInstanceId_Type()
)
cfprVnicDynamicConPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicDynamicConPolicyDn_Type = CfprManagedObjectDn
_CfprVnicDynamicConPolicyDn_Object = MibTableColumn
cfprVnicDynamicConPolicyDn = _CfprVnicDynamicConPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 2),
    _CfprVnicDynamicConPolicyDn_Type()
)
cfprVnicDynamicConPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyDn.setDescription("Cisco Firepower vnic:DynamicConPolicy:dn managed object property")
_CfprVnicDynamicConPolicyRn_Type = SnmpAdminString
_CfprVnicDynamicConPolicyRn_Object = MibTableColumn
cfprVnicDynamicConPolicyRn = _CfprVnicDynamicConPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 3),
    _CfprVnicDynamicConPolicyRn_Type()
)
cfprVnicDynamicConPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRn.setDescription("Cisco Firepower vnic:DynamicConPolicy:rn managed object property")
_CfprVnicDynamicConPolicyAdaptorProfileName_Type = SnmpAdminString
_CfprVnicDynamicConPolicyAdaptorProfileName_Object = MibTableColumn
cfprVnicDynamicConPolicyAdaptorProfileName = _CfprVnicDynamicConPolicyAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 4),
    _CfprVnicDynamicConPolicyAdaptorProfileName_Type()
)
cfprVnicDynamicConPolicyAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyAdaptorProfileName.setDescription("Cisco Firepower vnic:DynamicConPolicy:adaptorProfileName managed object property")
_CfprVnicDynamicConPolicyDescr_Type = SnmpAdminString
_CfprVnicDynamicConPolicyDescr_Object = MibTableColumn
cfprVnicDynamicConPolicyDescr = _CfprVnicDynamicConPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 5),
    _CfprVnicDynamicConPolicyDescr_Type()
)
cfprVnicDynamicConPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyDescr.setDescription("Cisco Firepower vnic:DynamicConPolicy:descr managed object property")
_CfprVnicDynamicConPolicyDynamicEth_Type = Gauge32
_CfprVnicDynamicConPolicyDynamicEth_Object = MibTableColumn
cfprVnicDynamicConPolicyDynamicEth = _CfprVnicDynamicConPolicyDynamicEth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 6),
    _CfprVnicDynamicConPolicyDynamicEth_Type()
)
cfprVnicDynamicConPolicyDynamicEth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyDynamicEth.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyDynamicEth.setDescription("Cisco Firepower vnic:DynamicConPolicy:dynamicEth managed object property")
_CfprVnicDynamicConPolicyIntId_Type = SnmpAdminString
_CfprVnicDynamicConPolicyIntId_Object = MibTableColumn
cfprVnicDynamicConPolicyIntId = _CfprVnicDynamicConPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 7),
    _CfprVnicDynamicConPolicyIntId_Type()
)
cfprVnicDynamicConPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyIntId.setDescription("Cisco Firepower vnic:DynamicConPolicy:intId managed object property")
_CfprVnicDynamicConPolicyMtu_Type = Gauge32
_CfprVnicDynamicConPolicyMtu_Object = MibTableColumn
cfprVnicDynamicConPolicyMtu = _CfprVnicDynamicConPolicyMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 8),
    _CfprVnicDynamicConPolicyMtu_Type()
)
cfprVnicDynamicConPolicyMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyMtu.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyMtu.setDescription("Cisco Firepower vnic:DynamicConPolicy:mtu managed object property")
_CfprVnicDynamicConPolicyName_Type = SnmpAdminString
_CfprVnicDynamicConPolicyName_Object = MibTableColumn
cfprVnicDynamicConPolicyName = _CfprVnicDynamicConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 9),
    _CfprVnicDynamicConPolicyName_Type()
)
cfprVnicDynamicConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyName.setDescription("Cisco Firepower vnic:DynamicConPolicy:name managed object property")
_CfprVnicDynamicConPolicyNamingPrefix_Type = SnmpAdminString
_CfprVnicDynamicConPolicyNamingPrefix_Object = MibTableColumn
cfprVnicDynamicConPolicyNamingPrefix = _CfprVnicDynamicConPolicyNamingPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 10),
    _CfprVnicDynamicConPolicyNamingPrefix_Type()
)
cfprVnicDynamicConPolicyNamingPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyNamingPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyNamingPrefix.setDescription("Cisco Firepower vnic:DynamicConPolicy:namingPrefix managed object property")
_CfprVnicDynamicConPolicyPolicyLevel_Type = Gauge32
_CfprVnicDynamicConPolicyPolicyLevel_Object = MibTableColumn
cfprVnicDynamicConPolicyPolicyLevel = _CfprVnicDynamicConPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 11),
    _CfprVnicDynamicConPolicyPolicyLevel_Type()
)
cfprVnicDynamicConPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyPolicyLevel.setDescription("Cisco Firepower vnic:DynamicConPolicy:policyLevel managed object property")
_CfprVnicDynamicConPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicDynamicConPolicyPolicyOwner_Object = MibTableColumn
cfprVnicDynamicConPolicyPolicyOwner = _CfprVnicDynamicConPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 12),
    _CfprVnicDynamicConPolicyPolicyOwner_Type()
)
cfprVnicDynamicConPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyPolicyOwner.setDescription("Cisco Firepower vnic:DynamicConPolicy:policyOwner managed object property")
_CfprVnicDynamicConPolicyProtection_Type = CfprVnicDynamicConReqProtection
_CfprVnicDynamicConPolicyProtection_Object = MibTableColumn
cfprVnicDynamicConPolicyProtection = _CfprVnicDynamicConPolicyProtection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 6, 1, 13),
    _CfprVnicDynamicConPolicyProtection_Type()
)
cfprVnicDynamicConPolicyProtection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyProtection.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyProtection.setDescription("Cisco Firepower vnic:DynamicConPolicy:protection managed object property")
_CfprVnicDynamicConPolicyRefTable_Object = MibTable
cfprVnicDynamicConPolicyRefTable = _CfprVnicDynamicConPolicyRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 7)
)
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefTable.setDescription("Cisco Firepower vnic:DynamicConPolicyRef managed object table")
_CfprVnicDynamicConPolicyRefEntry_Object = MibTableRow
cfprVnicDynamicConPolicyRefEntry = _CfprVnicDynamicConPolicyRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 7, 1)
)
cfprVnicDynamicConPolicyRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicDynamicConPolicyRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefEntry.setDescription("Entry for the cfprVnicDynamicConPolicyRefTable table.")
_CfprVnicDynamicConPolicyRefInstanceId_Type = CfprManagedObjectId
_CfprVnicDynamicConPolicyRefInstanceId_Object = MibTableColumn
cfprVnicDynamicConPolicyRefInstanceId = _CfprVnicDynamicConPolicyRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 7, 1, 1),
    _CfprVnicDynamicConPolicyRefInstanceId_Type()
)
cfprVnicDynamicConPolicyRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicDynamicConPolicyRefDn_Type = CfprManagedObjectDn
_CfprVnicDynamicConPolicyRefDn_Object = MibTableColumn
cfprVnicDynamicConPolicyRefDn = _CfprVnicDynamicConPolicyRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 7, 1, 2),
    _CfprVnicDynamicConPolicyRefDn_Type()
)
cfprVnicDynamicConPolicyRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefDn.setDescription("Cisco Firepower vnic:DynamicConPolicyRef:dn managed object property")
_CfprVnicDynamicConPolicyRefRn_Type = SnmpAdminString
_CfprVnicDynamicConPolicyRefRn_Object = MibTableColumn
cfprVnicDynamicConPolicyRefRn = _CfprVnicDynamicConPolicyRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 7, 1, 3),
    _CfprVnicDynamicConPolicyRefRn_Type()
)
cfprVnicDynamicConPolicyRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefRn.setDescription("Cisco Firepower vnic:DynamicConPolicyRef:rn managed object property")
_CfprVnicDynamicConPolicyRefConPolicyName_Type = SnmpAdminString
_CfprVnicDynamicConPolicyRefConPolicyName_Object = MibTableColumn
cfprVnicDynamicConPolicyRefConPolicyName = _CfprVnicDynamicConPolicyRefConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 7, 1, 4),
    _CfprVnicDynamicConPolicyRefConPolicyName_Type()
)
cfprVnicDynamicConPolicyRefConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefConPolicyName.setDescription("Cisco Firepower vnic:DynamicConPolicyRef:conPolicyName managed object property")
_CfprVnicDynamicConPolicyRefOperConPolicyName_Type = SnmpAdminString
_CfprVnicDynamicConPolicyRefOperConPolicyName_Object = MibTableColumn
cfprVnicDynamicConPolicyRefOperConPolicyName = _CfprVnicDynamicConPolicyRefOperConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 7, 1, 5),
    _CfprVnicDynamicConPolicyRefOperConPolicyName_Type()
)
cfprVnicDynamicConPolicyRefOperConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefOperConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicConPolicyRefOperConPolicyName.setDescription("Cisco Firepower vnic:DynamicConPolicyRef:operConPolicyName managed object property")
_CfprVnicDynamicIdUniverseTable_Object = MibTable
cfprVnicDynamicIdUniverseTable = _CfprVnicDynamicIdUniverseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8)
)
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseTable.setDescription("Cisco Firepower vnic:DynamicIdUniverse managed object table")
_CfprVnicDynamicIdUniverseEntry_Object = MibTableRow
cfprVnicDynamicIdUniverseEntry = _CfprVnicDynamicIdUniverseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1)
)
cfprVnicDynamicIdUniverseEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicDynamicIdUniverseInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseEntry.setDescription("Entry for the cfprVnicDynamicIdUniverseTable table.")
_CfprVnicDynamicIdUniverseInstanceId_Type = CfprManagedObjectId
_CfprVnicDynamicIdUniverseInstanceId_Object = MibTableColumn
cfprVnicDynamicIdUniverseInstanceId = _CfprVnicDynamicIdUniverseInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 1),
    _CfprVnicDynamicIdUniverseInstanceId_Type()
)
cfprVnicDynamicIdUniverseInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicDynamicIdUniverseDn_Type = CfprManagedObjectDn
_CfprVnicDynamicIdUniverseDn_Object = MibTableColumn
cfprVnicDynamicIdUniverseDn = _CfprVnicDynamicIdUniverseDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 2),
    _CfprVnicDynamicIdUniverseDn_Type()
)
cfprVnicDynamicIdUniverseDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseDn.setDescription("Cisco Firepower vnic:DynamicIdUniverse:dn managed object property")
_CfprVnicDynamicIdUniverseRn_Type = SnmpAdminString
_CfprVnicDynamicIdUniverseRn_Object = MibTableColumn
cfprVnicDynamicIdUniverseRn = _CfprVnicDynamicIdUniverseRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 3),
    _CfprVnicDynamicIdUniverseRn_Type()
)
cfprVnicDynamicIdUniverseRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseRn.setDescription("Cisco Firepower vnic:DynamicIdUniverse:rn managed object property")
_CfprVnicDynamicIdUniverseDescr_Type = SnmpAdminString
_CfprVnicDynamicIdUniverseDescr_Object = MibTableColumn
cfprVnicDynamicIdUniverseDescr = _CfprVnicDynamicIdUniverseDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 4),
    _CfprVnicDynamicIdUniverseDescr_Type()
)
cfprVnicDynamicIdUniverseDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseDescr.setDescription("Cisco Firepower vnic:DynamicIdUniverse:descr managed object property")
_CfprVnicDynamicIdUniverseIntId_Type = SnmpAdminString
_CfprVnicDynamicIdUniverseIntId_Object = MibTableColumn
cfprVnicDynamicIdUniverseIntId = _CfprVnicDynamicIdUniverseIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 5),
    _CfprVnicDynamicIdUniverseIntId_Type()
)
cfprVnicDynamicIdUniverseIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseIntId.setDescription("Cisco Firepower vnic:DynamicIdUniverse:intId managed object property")
_CfprVnicDynamicIdUniverseName_Type = SnmpAdminString
_CfprVnicDynamicIdUniverseName_Object = MibTableColumn
cfprVnicDynamicIdUniverseName = _CfprVnicDynamicIdUniverseName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 6),
    _CfprVnicDynamicIdUniverseName_Type()
)
cfprVnicDynamicIdUniverseName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniverseName.setDescription("Cisco Firepower vnic:DynamicIdUniverse:name managed object property")
_CfprVnicDynamicIdUniversePolicyLevel_Type = Gauge32
_CfprVnicDynamicIdUniversePolicyLevel_Object = MibTableColumn
cfprVnicDynamicIdUniversePolicyLevel = _CfprVnicDynamicIdUniversePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 7),
    _CfprVnicDynamicIdUniversePolicyLevel_Type()
)
cfprVnicDynamicIdUniversePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniversePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniversePolicyLevel.setDescription("Cisco Firepower vnic:DynamicIdUniverse:policyLevel managed object property")
_CfprVnicDynamicIdUniversePolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicDynamicIdUniversePolicyOwner_Object = MibTableColumn
cfprVnicDynamicIdUniversePolicyOwner = _CfprVnicDynamicIdUniversePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 8, 1, 8),
    _CfprVnicDynamicIdUniversePolicyOwner_Type()
)
cfprVnicDynamicIdUniversePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniversePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicIdUniversePolicyOwner.setDescription("Cisco Firepower vnic:DynamicIdUniverse:policyOwner managed object property")
_CfprVnicDynamicProviderTable_Object = MibTable
cfprVnicDynamicProviderTable = _CfprVnicDynamicProviderTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 9)
)
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderTable.setDescription("Cisco Firepower vnic:DynamicProvider managed object table")
_CfprVnicDynamicProviderEntry_Object = MibTableRow
cfprVnicDynamicProviderEntry = _CfprVnicDynamicProviderEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 9, 1)
)
cfprVnicDynamicProviderEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicDynamicProviderInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEntry.setDescription("Entry for the cfprVnicDynamicProviderTable table.")
_CfprVnicDynamicProviderInstanceId_Type = CfprManagedObjectId
_CfprVnicDynamicProviderInstanceId_Object = MibTableColumn
cfprVnicDynamicProviderInstanceId = _CfprVnicDynamicProviderInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 9, 1, 1),
    _CfprVnicDynamicProviderInstanceId_Type()
)
cfprVnicDynamicProviderInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicDynamicProviderDn_Type = CfprManagedObjectDn
_CfprVnicDynamicProviderDn_Object = MibTableColumn
cfprVnicDynamicProviderDn = _CfprVnicDynamicProviderDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 9, 1, 2),
    _CfprVnicDynamicProviderDn_Type()
)
cfprVnicDynamicProviderDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderDn.setDescription("Cisco Firepower vnic:DynamicProvider:dn managed object property")
_CfprVnicDynamicProviderRn_Type = SnmpAdminString
_CfprVnicDynamicProviderRn_Object = MibTableColumn
cfprVnicDynamicProviderRn = _CfprVnicDynamicProviderRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 9, 1, 3),
    _CfprVnicDynamicProviderRn_Type()
)
cfprVnicDynamicProviderRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderRn.setDescription("Cisco Firepower vnic:DynamicProvider:rn managed object property")
_CfprVnicDynamicProviderName_Type = SnmpAdminString
_CfprVnicDynamicProviderName_Object = MibTableColumn
cfprVnicDynamicProviderName = _CfprVnicDynamicProviderName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 9, 1, 4),
    _CfprVnicDynamicProviderName_Type()
)
cfprVnicDynamicProviderName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderName.setDescription("Cisco Firepower vnic:DynamicProvider:name managed object property")
_CfprVnicDynamicProviderEpTable_Object = MibTable
cfprVnicDynamicProviderEpTable = _CfprVnicDynamicProviderEpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10)
)
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpTable.setDescription("Cisco Firepower vnic:DynamicProviderEp managed object table")
_CfprVnicDynamicProviderEpEntry_Object = MibTableRow
cfprVnicDynamicProviderEpEntry = _CfprVnicDynamicProviderEpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1)
)
cfprVnicDynamicProviderEpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicDynamicProviderEpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpEntry.setDescription("Entry for the cfprVnicDynamicProviderEpTable table.")
_CfprVnicDynamicProviderEpInstanceId_Type = CfprManagedObjectId
_CfprVnicDynamicProviderEpInstanceId_Object = MibTableColumn
cfprVnicDynamicProviderEpInstanceId = _CfprVnicDynamicProviderEpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1, 1),
    _CfprVnicDynamicProviderEpInstanceId_Type()
)
cfprVnicDynamicProviderEpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicDynamicProviderEpDn_Type = CfprManagedObjectDn
_CfprVnicDynamicProviderEpDn_Object = MibTableColumn
cfprVnicDynamicProviderEpDn = _CfprVnicDynamicProviderEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1, 2),
    _CfprVnicDynamicProviderEpDn_Type()
)
cfprVnicDynamicProviderEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpDn.setDescription("Cisco Firepower vnic:DynamicProviderEp:dn managed object property")
_CfprVnicDynamicProviderEpRn_Type = SnmpAdminString
_CfprVnicDynamicProviderEpRn_Object = MibTableColumn
cfprVnicDynamicProviderEpRn = _CfprVnicDynamicProviderEpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1, 3),
    _CfprVnicDynamicProviderEpRn_Type()
)
cfprVnicDynamicProviderEpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpRn.setDescription("Cisco Firepower vnic:DynamicProviderEp:rn managed object property")
_CfprVnicDynamicProviderEpChassisId_Type = Gauge32
_CfprVnicDynamicProviderEpChassisId_Object = MibTableColumn
cfprVnicDynamicProviderEpChassisId = _CfprVnicDynamicProviderEpChassisId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1, 4),
    _CfprVnicDynamicProviderEpChassisId_Type()
)
cfprVnicDynamicProviderEpChassisId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpChassisId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpChassisId.setDescription("Cisco Firepower vnic:DynamicProviderEp:chassisId managed object property")
_CfprVnicDynamicProviderEpPortId_Type = Gauge32
_CfprVnicDynamicProviderEpPortId_Object = MibTableColumn
cfprVnicDynamicProviderEpPortId = _CfprVnicDynamicProviderEpPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1, 5),
    _CfprVnicDynamicProviderEpPortId_Type()
)
cfprVnicDynamicProviderEpPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpPortId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpPortId.setDescription("Cisco Firepower vnic:DynamicProviderEp:portId managed object property")
_CfprVnicDynamicProviderEpSlotId_Type = Gauge32
_CfprVnicDynamicProviderEpSlotId_Object = MibTableColumn
cfprVnicDynamicProviderEpSlotId = _CfprVnicDynamicProviderEpSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1, 6),
    _CfprVnicDynamicProviderEpSlotId_Type()
)
cfprVnicDynamicProviderEpSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpSlotId.setDescription("Cisco Firepower vnic:DynamicProviderEp:slotId managed object property")
_CfprVnicDynamicProviderEpSwitchId_Type = CfprNetworkSwitchId
_CfprVnicDynamicProviderEpSwitchId_Object = MibTableColumn
cfprVnicDynamicProviderEpSwitchId = _CfprVnicDynamicProviderEpSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 10, 1, 7),
    _CfprVnicDynamicProviderEpSwitchId_Type()
)
cfprVnicDynamicProviderEpSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicDynamicProviderEpSwitchId.setDescription("Cisco Firepower vnic:DynamicProviderEp:switchId managed object property")
_CfprVnicEthLifTable_Object = MibTable
cfprVnicEthLifTable = _CfprVnicEthLifTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11)
)
if mibBuilder.loadTexts:
    cfprVnicEthLifTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifTable.setDescription("Cisco Firepower vnic:EthLif managed object table")
_CfprVnicEthLifEntry_Object = MibTableRow
cfprVnicEthLifEntry = _CfprVnicEthLifEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1)
)
cfprVnicEthLifEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicEthLifInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicEthLifEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifEntry.setDescription("Entry for the cfprVnicEthLifTable table.")
_CfprVnicEthLifInstanceId_Type = CfprManagedObjectId
_CfprVnicEthLifInstanceId_Object = MibTableColumn
cfprVnicEthLifInstanceId = _CfprVnicEthLifInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 1),
    _CfprVnicEthLifInstanceId_Type()
)
cfprVnicEthLifInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicEthLifInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicEthLifDn_Type = CfprManagedObjectDn
_CfprVnicEthLifDn_Object = MibTableColumn
cfprVnicEthLifDn = _CfprVnicEthLifDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 2),
    _CfprVnicEthLifDn_Type()
)
cfprVnicEthLifDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifDn.setDescription("Cisco Firepower vnic:EthLif:dn managed object property")
_CfprVnicEthLifRn_Type = SnmpAdminString
_CfprVnicEthLifRn_Object = MibTableColumn
cfprVnicEthLifRn = _CfprVnicEthLifRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 3),
    _CfprVnicEthLifRn_Type()
)
cfprVnicEthLifRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifRn.setDescription("Cisco Firepower vnic:EthLif:rn managed object property")
_CfprVnicEthLifAddr_Type = MacAddress
_CfprVnicEthLifAddr_Object = MibTableColumn
cfprVnicEthLifAddr = _CfprVnicEthLifAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 4),
    _CfprVnicEthLifAddr_Type()
)
cfprVnicEthLifAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifAddr.setDescription("Cisco Firepower vnic:EthLif:addr managed object property")
_CfprVnicEthLifName_Type = SnmpAdminString
_CfprVnicEthLifName_Object = MibTableColumn
cfprVnicEthLifName = _CfprVnicEthLifName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 5),
    _CfprVnicEthLifName_Type()
)
cfprVnicEthLifName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifName.setDescription("Cisco Firepower vnic:EthLif:name managed object property")
_CfprVnicEthLifNicDn_Type = SnmpAdminString
_CfprVnicEthLifNicDn_Object = MibTableColumn
cfprVnicEthLifNicDn = _CfprVnicEthLifNicDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 6),
    _CfprVnicEthLifNicDn_Type()
)
cfprVnicEthLifNicDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifNicDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifNicDn.setDescription("Cisco Firepower vnic:EthLif:nicDn managed object property")
_CfprVnicEthLifOwner_Type = CfprVnicConnectionOwner
_CfprVnicEthLifOwner_Object = MibTableColumn
cfprVnicEthLifOwner = _CfprVnicEthLifOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 7),
    _CfprVnicEthLifOwner_Type()
)
cfprVnicEthLifOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifOwner.setDescription("Cisco Firepower vnic:EthLif:owner managed object property")
_CfprVnicEthLifSwitchId_Type = CfprNetworkSwitchId
_CfprVnicEthLifSwitchId_Object = MibTableColumn
cfprVnicEthLifSwitchId = _CfprVnicEthLifSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 8),
    _CfprVnicEthLifSwitchId_Type()
)
cfprVnicEthLifSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifSwitchId.setDescription("Cisco Firepower vnic:EthLif:switchId managed object property")
_CfprVnicEthLifType_Type = CfprVnicConnectionType
_CfprVnicEthLifType_Object = MibTableColumn
cfprVnicEthLifType = _CfprVnicEthLifType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 9),
    _CfprVnicEthLifType_Type()
)
cfprVnicEthLifType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifType.setDescription("Cisco Firepower vnic:EthLif:type managed object property")
_CfprVnicEthLifVnicDn_Type = SnmpAdminString
_CfprVnicEthLifVnicDn_Object = MibTableColumn
cfprVnicEthLifVnicDn = _CfprVnicEthLifVnicDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 11, 1, 10),
    _CfprVnicEthLifVnicDn_Type()
)
cfprVnicEthLifVnicDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEthLifVnicDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEthLifVnicDn.setDescription("Cisco Firepower vnic:EthLif:vnicDn managed object property")
_CfprVnicEtherTable_Object = MibTable
cfprVnicEtherTable = _CfprVnicEtherTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12)
)
if mibBuilder.loadTexts:
    cfprVnicEtherTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherTable.setDescription("Cisco Firepower vnic:Ether managed object table")
_CfprVnicEtherEntry_Object = MibTableRow
cfprVnicEtherEntry = _CfprVnicEtherEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1)
)
cfprVnicEtherEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicEtherInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicEtherEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherEntry.setDescription("Entry for the cfprVnicEtherTable table.")
_CfprVnicEtherInstanceId_Type = CfprManagedObjectId
_CfprVnicEtherInstanceId_Object = MibTableColumn
cfprVnicEtherInstanceId = _CfprVnicEtherInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 1),
    _CfprVnicEtherInstanceId_Type()
)
cfprVnicEtherInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicEtherInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicEtherDn_Type = CfprManagedObjectDn
_CfprVnicEtherDn_Object = MibTableColumn
cfprVnicEtherDn = _CfprVnicEtherDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 2),
    _CfprVnicEtherDn_Type()
)
cfprVnicEtherDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherDn.setDescription("Cisco Firepower vnic:Ether:dn managed object property")
_CfprVnicEtherRn_Type = SnmpAdminString
_CfprVnicEtherRn_Object = MibTableColumn
cfprVnicEtherRn = _CfprVnicEtherRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 3),
    _CfprVnicEtherRn_Type()
)
cfprVnicEtherRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherRn.setDescription("Cisco Firepower vnic:Ether:rn managed object property")
_CfprVnicEtherAdaptorProfileName_Type = SnmpAdminString
_CfprVnicEtherAdaptorProfileName_Object = MibTableColumn
cfprVnicEtherAdaptorProfileName = _CfprVnicEtherAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 4),
    _CfprVnicEtherAdaptorProfileName_Type()
)
cfprVnicEtherAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherAdaptorProfileName.setDescription("Cisco Firepower vnic:Ether:adaptorProfileName managed object property")
_CfprVnicEtherAddr_Type = MacAddress
_CfprVnicEtherAddr_Object = MibTableColumn
cfprVnicEtherAddr = _CfprVnicEtherAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 5),
    _CfprVnicEtherAddr_Type()
)
cfprVnicEtherAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherAddr.setDescription("Cisco Firepower vnic:Ether:addr managed object property")
_CfprVnicEtherAdminHostPort_Type = CfprFabricHostPortId
_CfprVnicEtherAdminHostPort_Object = MibTableColumn
cfprVnicEtherAdminHostPort = _CfprVnicEtherAdminHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 6),
    _CfprVnicEtherAdminHostPort_Type()
)
cfprVnicEtherAdminHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherAdminHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherAdminHostPort.setDescription("Cisco Firepower vnic:Ether:adminHostPort managed object property")
_CfprVnicEtherAdminVcon_Type = SnmpAdminString
_CfprVnicEtherAdminVcon_Object = MibTableColumn
cfprVnicEtherAdminVcon = _CfprVnicEtherAdminVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 7),
    _CfprVnicEtherAdminVcon_Type()
)
cfprVnicEtherAdminVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherAdminVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherAdminVcon.setDescription("Cisco Firepower vnic:Ether:adminVcon managed object property")
_CfprVnicEtherAppInstId_Type = SnmpAdminString
_CfprVnicEtherAppInstId_Object = MibTableColumn
cfprVnicEtherAppInstId = _CfprVnicEtherAppInstId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 8),
    _CfprVnicEtherAppInstId_Type()
)
cfprVnicEtherAppInstId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherAppInstId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherAppInstId.setDescription("Cisco Firepower vnic:Ether:appInstId managed object property")
_CfprVnicEtherAppRole_Type = CfprVnicAppRole
_CfprVnicEtherAppRole_Object = MibTableColumn
cfprVnicEtherAppRole = _CfprVnicEtherAppRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 9),
    _CfprVnicEtherAppRole_Type()
)
cfprVnicEtherAppRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherAppRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherAppRole.setDescription("Cisco Firepower vnic:Ether:appRole managed object property")
_CfprVnicEtherBootDev_Type = CfprVnicVnicBootDev
_CfprVnicEtherBootDev_Object = MibTableColumn
cfprVnicEtherBootDev = _CfprVnicEtherBootDev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 10),
    _CfprVnicEtherBootDev_Type()
)
cfprVnicEtherBootDev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherBootDev.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherBootDev.setDescription("Cisco Firepower vnic:Ether:bootDev managed object property")
_CfprVnicEtherConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicEtherConfigQualifier_Object = MibTableColumn
cfprVnicEtherConfigQualifier = _CfprVnicEtherConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 11),
    _CfprVnicEtherConfigQualifier_Type()
)
cfprVnicEtherConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherConfigQualifier.setDescription("Cisco Firepower vnic:Ether:configQualifier managed object property")
_CfprVnicEtherConfigState_Type = CfprLsConfigState
_CfprVnicEtherConfigState_Object = MibTableColumn
cfprVnicEtherConfigState = _CfprVnicEtherConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 12),
    _CfprVnicEtherConfigState_Type()
)
cfprVnicEtherConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherConfigState.setDescription("Cisco Firepower vnic:Ether:configState managed object property")
_CfprVnicEtherDynamicId_Type = Gauge32
_CfprVnicEtherDynamicId_Object = MibTableColumn
cfprVnicEtherDynamicId = _CfprVnicEtherDynamicId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 13),
    _CfprVnicEtherDynamicId_Type()
)
cfprVnicEtherDynamicId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherDynamicId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherDynamicId.setDescription("Cisco Firepower vnic:Ether:dynamicId managed object property")
_CfprVnicEtherEquipmentDn_Type = SnmpAdminString
_CfprVnicEtherEquipmentDn_Object = MibTableColumn
cfprVnicEtherEquipmentDn = _CfprVnicEtherEquipmentDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 14),
    _CfprVnicEtherEquipmentDn_Type()
)
cfprVnicEtherEquipmentDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherEquipmentDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherEquipmentDn.setDescription("Cisco Firepower vnic:Ether:equipmentDn managed object property")
_CfprVnicEtherFltAggr_Type = Unsigned64
_CfprVnicEtherFltAggr_Object = MibTableColumn
cfprVnicEtherFltAggr = _CfprVnicEtherFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 15),
    _CfprVnicEtherFltAggr_Type()
)
cfprVnicEtherFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherFltAggr.setDescription("Cisco Firepower vnic:Ether:fltAggr managed object property")
_CfprVnicEtherIdentPoolName_Type = SnmpAdminString
_CfprVnicEtherIdentPoolName_Object = MibTableColumn
cfprVnicEtherIdentPoolName = _CfprVnicEtherIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 16),
    _CfprVnicEtherIdentPoolName_Type()
)
cfprVnicEtherIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIdentPoolName.setDescription("Cisco Firepower vnic:Ether:identPoolName managed object property")
_CfprVnicEtherInstType_Type = CfprVnicInstantiation
_CfprVnicEtherInstType_Object = MibTableColumn
cfprVnicEtherInstType = _CfprVnicEtherInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 17),
    _CfprVnicEtherInstType_Type()
)
cfprVnicEtherInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherInstType.setDescription("Cisco Firepower vnic:Ether:instType managed object property")
_CfprVnicEtherIsAllocated_Type = TruthValue
_CfprVnicEtherIsAllocated_Object = MibTableColumn
cfprVnicEtherIsAllocated = _CfprVnicEtherIsAllocated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 18),
    _CfprVnicEtherIsAllocated_Type()
)
cfprVnicEtherIsAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIsAllocated.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIsAllocated.setDescription("Cisco Firepower vnic:Ether:isAllocated managed object property")
_CfprVnicEtherMtu_Type = Gauge32
_CfprVnicEtherMtu_Object = MibTableColumn
cfprVnicEtherMtu = _CfprVnicEtherMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 19),
    _CfprVnicEtherMtu_Type()
)
cfprVnicEtherMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherMtu.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherMtu.setDescription("Cisco Firepower vnic:Ether:mtu managed object property")
_CfprVnicEtherName_Type = SnmpAdminString
_CfprVnicEtherName_Object = MibTableColumn
cfprVnicEtherName = _CfprVnicEtherName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 20),
    _CfprVnicEtherName_Type()
)
cfprVnicEtherName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherName.setDescription("Cisco Firepower vnic:Ether:name managed object property")
_CfprVnicEtherNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicEtherNwCtrlPolicyName_Object = MibTableColumn
cfprVnicEtherNwCtrlPolicyName = _CfprVnicEtherNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 21),
    _CfprVnicEtherNwCtrlPolicyName_Type()
)
cfprVnicEtherNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherNwCtrlPolicyName.setDescription("Cisco Firepower vnic:Ether:nwCtrlPolicyName managed object property")
_CfprVnicEtherNwTemplName_Type = SnmpAdminString
_CfprVnicEtherNwTemplName_Object = MibTableColumn
cfprVnicEtherNwTemplName = _CfprVnicEtherNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 22),
    _CfprVnicEtherNwTemplName_Type()
)
cfprVnicEtherNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherNwTemplName.setDescription("Cisco Firepower vnic:Ether:nwTemplName managed object property")
_CfprVnicEtherOperAdaptorProfileName_Type = SnmpAdminString
_CfprVnicEtherOperAdaptorProfileName_Object = MibTableColumn
cfprVnicEtherOperAdaptorProfileName = _CfprVnicEtherOperAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 23),
    _CfprVnicEtherOperAdaptorProfileName_Type()
)
cfprVnicEtherOperAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperAdaptorProfileName.setDescription("Cisco Firepower vnic:Ether:operAdaptorProfileName managed object property")
_CfprVnicEtherOperHostPort_Type = CfprVnicVnicOperHostPort
_CfprVnicEtherOperHostPort_Object = MibTableColumn
cfprVnicEtherOperHostPort = _CfprVnicEtherOperHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 24),
    _CfprVnicEtherOperHostPort_Type()
)
cfprVnicEtherOperHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperHostPort.setDescription("Cisco Firepower vnic:Ether:operHostPort managed object property")
_CfprVnicEtherOperIdentPoolName_Type = SnmpAdminString
_CfprVnicEtherOperIdentPoolName_Object = MibTableColumn
cfprVnicEtherOperIdentPoolName = _CfprVnicEtherOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 25),
    _CfprVnicEtherOperIdentPoolName_Type()
)
cfprVnicEtherOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperIdentPoolName.setDescription("Cisco Firepower vnic:Ether:operIdentPoolName managed object property")
_CfprVnicEtherOperNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicEtherOperNwCtrlPolicyName_Object = MibTableColumn
cfprVnicEtherOperNwCtrlPolicyName = _CfprVnicEtherOperNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 26),
    _CfprVnicEtherOperNwCtrlPolicyName_Type()
)
cfprVnicEtherOperNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperNwCtrlPolicyName.setDescription("Cisco Firepower vnic:Ether:operNwCtrlPolicyName managed object property")
_CfprVnicEtherOperNwTemplName_Type = SnmpAdminString
_CfprVnicEtherOperNwTemplName_Object = MibTableColumn
cfprVnicEtherOperNwTemplName = _CfprVnicEtherOperNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 27),
    _CfprVnicEtherOperNwTemplName_Type()
)
cfprVnicEtherOperNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperNwTemplName.setDescription("Cisco Firepower vnic:Ether:operNwTemplName managed object property")
_CfprVnicEtherOperOrder_Type = Gauge32
_CfprVnicEtherOperOrder_Object = MibTableColumn
cfprVnicEtherOperOrder = _CfprVnicEtherOperOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 28),
    _CfprVnicEtherOperOrder_Type()
)
cfprVnicEtherOperOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperOrder.setDescription("Cisco Firepower vnic:Ether:operOrder managed object property")
_CfprVnicEtherOperPinToGroupName_Type = SnmpAdminString
_CfprVnicEtherOperPinToGroupName_Object = MibTableColumn
cfprVnicEtherOperPinToGroupName = _CfprVnicEtherOperPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 29),
    _CfprVnicEtherOperPinToGroupName_Type()
)
cfprVnicEtherOperPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperPinToGroupName.setDescription("Cisco Firepower vnic:Ether:operPinToGroupName managed object property")
_CfprVnicEtherOperQosPolicyName_Type = SnmpAdminString
_CfprVnicEtherOperQosPolicyName_Object = MibTableColumn
cfprVnicEtherOperQosPolicyName = _CfprVnicEtherOperQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 30),
    _CfprVnicEtherOperQosPolicyName_Type()
)
cfprVnicEtherOperQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperQosPolicyName.setDescription("Cisco Firepower vnic:Ether:operQosPolicyName managed object property")
_CfprVnicEtherOperSpeed_Type = Gauge32
_CfprVnicEtherOperSpeed_Object = MibTableColumn
cfprVnicEtherOperSpeed = _CfprVnicEtherOperSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 31),
    _CfprVnicEtherOperSpeed_Type()
)
cfprVnicEtherOperSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperSpeed.setDescription("Cisco Firepower vnic:Ether:operSpeed managed object property")
_CfprVnicEtherOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicEtherOperStatsPolicyName_Object = MibTableColumn
cfprVnicEtherOperStatsPolicyName = _CfprVnicEtherOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 32),
    _CfprVnicEtherOperStatsPolicyName_Type()
)
cfprVnicEtherOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperStatsPolicyName.setDescription("Cisco Firepower vnic:Ether:operStatsPolicyName managed object property")
_CfprVnicEtherOperVcon_Type = SnmpAdminString
_CfprVnicEtherOperVcon_Object = MibTableColumn
cfprVnicEtherOperVcon = _CfprVnicEtherOperVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 33),
    _CfprVnicEtherOperVcon_Type()
)
cfprVnicEtherOperVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOperVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOperVcon.setDescription("Cisco Firepower vnic:Ether:operVcon managed object property")
_CfprVnicEtherOrder_Type = Gauge32
_CfprVnicEtherOrder_Object = MibTableColumn
cfprVnicEtherOrder = _CfprVnicEtherOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 34),
    _CfprVnicEtherOrder_Type()
)
cfprVnicEtherOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOrder.setDescription("Cisco Firepower vnic:Ether:order managed object property")
_CfprVnicEtherOwner_Type = CfprVnicConnectionOwner
_CfprVnicEtherOwner_Object = MibTableColumn
cfprVnicEtherOwner = _CfprVnicEtherOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 35),
    _CfprVnicEtherOwner_Type()
)
cfprVnicEtherOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherOwner.setDescription("Cisco Firepower vnic:Ether:owner managed object property")
_CfprVnicEtherPfDn_Type = SnmpAdminString
_CfprVnicEtherPfDn_Object = MibTableColumn
cfprVnicEtherPfDn = _CfprVnicEtherPfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 36),
    _CfprVnicEtherPfDn_Type()
)
cfprVnicEtherPfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherPfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherPfDn.setDescription("Cisco Firepower vnic:Ether:pfDn managed object property")
_CfprVnicEtherPinToGroupName_Type = SnmpAdminString
_CfprVnicEtherPinToGroupName_Object = MibTableColumn
cfprVnicEtherPinToGroupName = _CfprVnicEtherPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 37),
    _CfprVnicEtherPinToGroupName_Type()
)
cfprVnicEtherPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherPinToGroupName.setDescription("Cisco Firepower vnic:Ether:pinToGroupName managed object property")
_CfprVnicEtherQosPolicyName_Type = SnmpAdminString
_CfprVnicEtherQosPolicyName_Object = MibTableColumn
cfprVnicEtherQosPolicyName = _CfprVnicEtherQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 38),
    _CfprVnicEtherQosPolicyName_Type()
)
cfprVnicEtherQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherQosPolicyName.setDescription("Cisco Firepower vnic:Ether:qosPolicyName managed object property")
_CfprVnicEtherStatsPolicyName_Type = SnmpAdminString
_CfprVnicEtherStatsPolicyName_Object = MibTableColumn
cfprVnicEtherStatsPolicyName = _CfprVnicEtherStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 39),
    _CfprVnicEtherStatsPolicyName_Type()
)
cfprVnicEtherStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherStatsPolicyName.setDescription("Cisco Firepower vnic:Ether:statsPolicyName managed object property")
_CfprVnicEtherSwitchId_Type = CfprVnicEtherBaseSwitchId
_CfprVnicEtherSwitchId_Object = MibTableColumn
cfprVnicEtherSwitchId = _CfprVnicEtherSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 40),
    _CfprVnicEtherSwitchId_Type()
)
cfprVnicEtherSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherSwitchId.setDescription("Cisco Firepower vnic:Ether:switchId managed object property")
_CfprVnicEtherType_Type = CfprVnicEtherType
_CfprVnicEtherType_Object = MibTableColumn
cfprVnicEtherType = _CfprVnicEtherType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 41),
    _CfprVnicEtherType_Type()
)
cfprVnicEtherType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherType.setDescription("Cisco Firepower vnic:Ether:type managed object property")
_CfprVnicEtherVirtualizationPreference_Type = CfprVnicVirtualizationPreferenceType
_CfprVnicEtherVirtualizationPreference_Object = MibTableColumn
cfprVnicEtherVirtualizationPreference = _CfprVnicEtherVirtualizationPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 42),
    _CfprVnicEtherVirtualizationPreference_Type()
)
cfprVnicEtherVirtualizationPreference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherVirtualizationPreference.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherVirtualizationPreference.setDescription("Cisco Firepower vnic:Ether:virtualizationPreference managed object property")
_CfprVnicEtherPortType_Type = CfprFabricSSAPortType
_CfprVnicEtherPortType_Object = MibTableColumn
cfprVnicEtherPortType = _CfprVnicEtherPortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 12, 1, 43),
    _CfprVnicEtherPortType_Type()
)
cfprVnicEtherPortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherPortType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherPortType.setDescription("Cisco Firepower vnic:Ether:portType managed object property")
_CfprVnicEtherIfTable_Object = MibTable
cfprVnicEtherIfTable = _CfprVnicEtherIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13)
)
if mibBuilder.loadTexts:
    cfprVnicEtherIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfTable.setDescription("Cisco Firepower vnic:EtherIf managed object table")
_CfprVnicEtherIfEntry_Object = MibTableRow
cfprVnicEtherIfEntry = _CfprVnicEtherIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1)
)
cfprVnicEtherIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicEtherIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicEtherIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfEntry.setDescription("Entry for the cfprVnicEtherIfTable table.")
_CfprVnicEtherIfInstanceId_Type = CfprManagedObjectId
_CfprVnicEtherIfInstanceId_Object = MibTableColumn
cfprVnicEtherIfInstanceId = _CfprVnicEtherIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 1),
    _CfprVnicEtherIfInstanceId_Type()
)
cfprVnicEtherIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicEtherIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicEtherIfDn_Type = CfprManagedObjectDn
_CfprVnicEtherIfDn_Object = MibTableColumn
cfprVnicEtherIfDn = _CfprVnicEtherIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 2),
    _CfprVnicEtherIfDn_Type()
)
cfprVnicEtherIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfDn.setDescription("Cisco Firepower vnic:EtherIf:dn managed object property")
_CfprVnicEtherIfRn_Type = SnmpAdminString
_CfprVnicEtherIfRn_Object = MibTableColumn
cfprVnicEtherIfRn = _CfprVnicEtherIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 3),
    _CfprVnicEtherIfRn_Type()
)
cfprVnicEtherIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfRn.setDescription("Cisco Firepower vnic:EtherIf:rn managed object property")
_CfprVnicEtherIfAddr_Type = MacAddress
_CfprVnicEtherIfAddr_Object = MibTableColumn
cfprVnicEtherIfAddr = _CfprVnicEtherIfAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 4),
    _CfprVnicEtherIfAddr_Type()
)
cfprVnicEtherIfAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfAddr.setDescription("Cisco Firepower vnic:EtherIf:addr managed object property")
_CfprVnicEtherIfConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicEtherIfConfigQualifier_Object = MibTableColumn
cfprVnicEtherIfConfigQualifier = _CfprVnicEtherIfConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 5),
    _CfprVnicEtherIfConfigQualifier_Type()
)
cfprVnicEtherIfConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfConfigQualifier.setDescription("Cisco Firepower vnic:EtherIf:configQualifier managed object property")
_CfprVnicEtherIfDefaultNet_Type = TruthValue
_CfprVnicEtherIfDefaultNet_Object = MibTableColumn
cfprVnicEtherIfDefaultNet = _CfprVnicEtherIfDefaultNet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 6),
    _CfprVnicEtherIfDefaultNet_Type()
)
cfprVnicEtherIfDefaultNet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfDefaultNet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfDefaultNet.setDescription("Cisco Firepower vnic:EtherIf:defaultNet managed object property")
_CfprVnicEtherIfFltAggr_Type = Unsigned64
_CfprVnicEtherIfFltAggr_Object = MibTableColumn
cfprVnicEtherIfFltAggr = _CfprVnicEtherIfFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 7),
    _CfprVnicEtherIfFltAggr_Type()
)
cfprVnicEtherIfFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfFltAggr.setDescription("Cisco Firepower vnic:EtherIf:fltAggr managed object property")
_CfprVnicEtherIfName_Type = SnmpAdminString
_CfprVnicEtherIfName_Object = MibTableColumn
cfprVnicEtherIfName = _CfprVnicEtherIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 8),
    _CfprVnicEtherIfName_Type()
)
cfprVnicEtherIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfName.setDescription("Cisco Firepower vnic:EtherIf:name managed object property")
_CfprVnicEtherIfOperState_Type = CfprVnicIfOperState
_CfprVnicEtherIfOperState_Object = MibTableColumn
cfprVnicEtherIfOperState = _CfprVnicEtherIfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 9),
    _CfprVnicEtherIfOperState_Type()
)
cfprVnicEtherIfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOperState.setDescription("Cisco Firepower vnic:EtherIf:operState managed object property")
_CfprVnicEtherIfOperVnetDn_Type = SnmpAdminString
_CfprVnicEtherIfOperVnetDn_Object = MibTableColumn
cfprVnicEtherIfOperVnetDn = _CfprVnicEtherIfOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 10),
    _CfprVnicEtherIfOperVnetDn_Type()
)
cfprVnicEtherIfOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOperVnetDn.setDescription("Cisco Firepower vnic:EtherIf:operVnetDn managed object property")
_CfprVnicEtherIfOperVnetName_Type = SnmpAdminString
_CfprVnicEtherIfOperVnetName_Object = MibTableColumn
cfprVnicEtherIfOperVnetName = _CfprVnicEtherIfOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 11),
    _CfprVnicEtherIfOperVnetName_Type()
)
cfprVnicEtherIfOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOperVnetName.setDescription("Cisco Firepower vnic:EtherIf:operVnetName managed object property")
_CfprVnicEtherIfOwner_Type = CfprVnicConnectionOwner
_CfprVnicEtherIfOwner_Object = MibTableColumn
cfprVnicEtherIfOwner = _CfprVnicEtherIfOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 12),
    _CfprVnicEtherIfOwner_Type()
)
cfprVnicEtherIfOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfOwner.setDescription("Cisco Firepower vnic:EtherIf:owner managed object property")
_CfprVnicEtherIfPubNwId_Type = Gauge32
_CfprVnicEtherIfPubNwId_Object = MibTableColumn
cfprVnicEtherIfPubNwId = _CfprVnicEtherIfPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 13),
    _CfprVnicEtherIfPubNwId_Type()
)
cfprVnicEtherIfPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfPubNwId.setDescription("Cisco Firepower vnic:EtherIf:pubNwId managed object property")
_CfprVnicEtherIfSharing_Type = CfprFabricVlanSharingType
_CfprVnicEtherIfSharing_Object = MibTableColumn
cfprVnicEtherIfSharing = _CfprVnicEtherIfSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 14),
    _CfprVnicEtherIfSharing_Type()
)
cfprVnicEtherIfSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfSharing.setDescription("Cisco Firepower vnic:EtherIf:sharing managed object property")
_CfprVnicEtherIfSwitchId_Type = CfprVnicL2IfSwitchId
_CfprVnicEtherIfSwitchId_Object = MibTableColumn
cfprVnicEtherIfSwitchId = _CfprVnicEtherIfSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 15),
    _CfprVnicEtherIfSwitchId_Type()
)
cfprVnicEtherIfSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfSwitchId.setDescription("Cisco Firepower vnic:EtherIf:switchId managed object property")
_CfprVnicEtherIfType_Type = CfprVnicAEtherIfType
_CfprVnicEtherIfType_Object = MibTableColumn
cfprVnicEtherIfType = _CfprVnicEtherIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 16),
    _CfprVnicEtherIfType_Type()
)
cfprVnicEtherIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfType.setDescription("Cisco Firepower vnic:EtherIf:type managed object property")
_CfprVnicEtherIfVnet_Type = Gauge32
_CfprVnicEtherIfVnet_Object = MibTableColumn
cfprVnicEtherIfVnet = _CfprVnicEtherIfVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 13, 1, 17),
    _CfprVnicEtherIfVnet_Type()
)
cfprVnicEtherIfVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicEtherIfVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicEtherIfVnet.setDescription("Cisco Firepower vnic:EtherIf:vnet managed object property")
_CfprVnicFcTable_Object = MibTable
cfprVnicFcTable = _CfprVnicFcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14)
)
if mibBuilder.loadTexts:
    cfprVnicFcTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcTable.setDescription("Cisco Firepower vnic:Fc managed object table")
_CfprVnicFcEntry_Object = MibTableRow
cfprVnicFcEntry = _CfprVnicFcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1)
)
cfprVnicFcEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicFcInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicFcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcEntry.setDescription("Entry for the cfprVnicFcTable table.")
_CfprVnicFcInstanceId_Type = CfprManagedObjectId
_CfprVnicFcInstanceId_Object = MibTableColumn
cfprVnicFcInstanceId = _CfprVnicFcInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 1),
    _CfprVnicFcInstanceId_Type()
)
cfprVnicFcInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicFcInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicFcDn_Type = CfprManagedObjectDn
_CfprVnicFcDn_Object = MibTableColumn
cfprVnicFcDn = _CfprVnicFcDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 2),
    _CfprVnicFcDn_Type()
)
cfprVnicFcDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcDn.setDescription("Cisco Firepower vnic:Fc:dn managed object property")
_CfprVnicFcRn_Type = SnmpAdminString
_CfprVnicFcRn_Object = MibTableColumn
cfprVnicFcRn = _CfprVnicFcRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 3),
    _CfprVnicFcRn_Type()
)
cfprVnicFcRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcRn.setDescription("Cisco Firepower vnic:Fc:rn managed object property")
_CfprVnicFcAdaptorProfileName_Type = SnmpAdminString
_CfprVnicFcAdaptorProfileName_Object = MibTableColumn
cfprVnicFcAdaptorProfileName = _CfprVnicFcAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 4),
    _CfprVnicFcAdaptorProfileName_Type()
)
cfprVnicFcAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcAdaptorProfileName.setDescription("Cisco Firepower vnic:Fc:adaptorProfileName managed object property")
_CfprVnicFcAddr_Type = Unsigned64
_CfprVnicFcAddr_Object = MibTableColumn
cfprVnicFcAddr = _CfprVnicFcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 5),
    _CfprVnicFcAddr_Type()
)
cfprVnicFcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcAddr.setDescription("Cisco Firepower vnic:Fc:addr managed object property")
_CfprVnicFcAdminHostPort_Type = CfprFabricHostPortId
_CfprVnicFcAdminHostPort_Object = MibTableColumn
cfprVnicFcAdminHostPort = _CfprVnicFcAdminHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 6),
    _CfprVnicFcAdminHostPort_Type()
)
cfprVnicFcAdminHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcAdminHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcAdminHostPort.setDescription("Cisco Firepower vnic:Fc:adminHostPort managed object property")
_CfprVnicFcAdminVcon_Type = SnmpAdminString
_CfprVnicFcAdminVcon_Object = MibTableColumn
cfprVnicFcAdminVcon = _CfprVnicFcAdminVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 7),
    _CfprVnicFcAdminVcon_Type()
)
cfprVnicFcAdminVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcAdminVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcAdminVcon.setDescription("Cisco Firepower vnic:Fc:adminVcon managed object property")
_CfprVnicFcAppRole_Type = CfprVnicAppRole
_CfprVnicFcAppRole_Object = MibTableColumn
cfprVnicFcAppRole = _CfprVnicFcAppRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 8),
    _CfprVnicFcAppRole_Type()
)
cfprVnicFcAppRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcAppRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcAppRole.setDescription("Cisco Firepower vnic:Fc:appRole managed object property")
_CfprVnicFcBootDev_Type = CfprVnicVnicBootDev
_CfprVnicFcBootDev_Object = MibTableColumn
cfprVnicFcBootDev = _CfprVnicFcBootDev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 9),
    _CfprVnicFcBootDev_Type()
)
cfprVnicFcBootDev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcBootDev.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcBootDev.setDescription("Cisco Firepower vnic:Fc:bootDev managed object property")
_CfprVnicFcConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicFcConfigQualifier_Object = MibTableColumn
cfprVnicFcConfigQualifier = _CfprVnicFcConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 10),
    _CfprVnicFcConfigQualifier_Type()
)
cfprVnicFcConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcConfigQualifier.setDescription("Cisco Firepower vnic:Fc:configQualifier managed object property")
_CfprVnicFcConfigState_Type = CfprLsConfigState
_CfprVnicFcConfigState_Object = MibTableColumn
cfprVnicFcConfigState = _CfprVnicFcConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 11),
    _CfprVnicFcConfigState_Type()
)
cfprVnicFcConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcConfigState.setDescription("Cisco Firepower vnic:Fc:configState managed object property")
_CfprVnicFcEquipmentDn_Type = SnmpAdminString
_CfprVnicFcEquipmentDn_Object = MibTableColumn
cfprVnicFcEquipmentDn = _CfprVnicFcEquipmentDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 12),
    _CfprVnicFcEquipmentDn_Type()
)
cfprVnicFcEquipmentDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcEquipmentDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcEquipmentDn.setDescription("Cisco Firepower vnic:Fc:equipmentDn managed object property")
_CfprVnicFcFltAggr_Type = Unsigned64
_CfprVnicFcFltAggr_Object = MibTableColumn
cfprVnicFcFltAggr = _CfprVnicFcFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 13),
    _CfprVnicFcFltAggr_Type()
)
cfprVnicFcFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcFltAggr.setDescription("Cisco Firepower vnic:Fc:fltAggr managed object property")
_CfprVnicFcIdentPoolName_Type = SnmpAdminString
_CfprVnicFcIdentPoolName_Object = MibTableColumn
cfprVnicFcIdentPoolName = _CfprVnicFcIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 14),
    _CfprVnicFcIdentPoolName_Type()
)
cfprVnicFcIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIdentPoolName.setDescription("Cisco Firepower vnic:Fc:identPoolName managed object property")
_CfprVnicFcInstType_Type = CfprVnicInstantiation
_CfprVnicFcInstType_Object = MibTableColumn
cfprVnicFcInstType = _CfprVnicFcInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 15),
    _CfprVnicFcInstType_Type()
)
cfprVnicFcInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcInstType.setDescription("Cisco Firepower vnic:Fc:instType managed object property")
_CfprVnicFcMaxDataFieldSize_Type = Gauge32
_CfprVnicFcMaxDataFieldSize_Object = MibTableColumn
cfprVnicFcMaxDataFieldSize = _CfprVnicFcMaxDataFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 16),
    _CfprVnicFcMaxDataFieldSize_Type()
)
cfprVnicFcMaxDataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcMaxDataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcMaxDataFieldSize.setDescription("Cisco Firepower vnic:Fc:maxDataFieldSize managed object property")
_CfprVnicFcName_Type = SnmpAdminString
_CfprVnicFcName_Object = MibTableColumn
cfprVnicFcName = _CfprVnicFcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 17),
    _CfprVnicFcName_Type()
)
cfprVnicFcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcName.setDescription("Cisco Firepower vnic:Fc:name managed object property")
_CfprVnicFcNodeAddr_Type = Unsigned64
_CfprVnicFcNodeAddr_Object = MibTableColumn
cfprVnicFcNodeAddr = _CfprVnicFcNodeAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 18),
    _CfprVnicFcNodeAddr_Type()
)
cfprVnicFcNodeAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeAddr.setDescription("Cisco Firepower vnic:Fc:nodeAddr managed object property")
_CfprVnicFcNwTemplName_Type = SnmpAdminString
_CfprVnicFcNwTemplName_Object = MibTableColumn
cfprVnicFcNwTemplName = _CfprVnicFcNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 19),
    _CfprVnicFcNwTemplName_Type()
)
cfprVnicFcNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNwTemplName.setDescription("Cisco Firepower vnic:Fc:nwTemplName managed object property")
_CfprVnicFcOperAdaptorProfileName_Type = SnmpAdminString
_CfprVnicFcOperAdaptorProfileName_Object = MibTableColumn
cfprVnicFcOperAdaptorProfileName = _CfprVnicFcOperAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 20),
    _CfprVnicFcOperAdaptorProfileName_Type()
)
cfprVnicFcOperAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperAdaptorProfileName.setDescription("Cisco Firepower vnic:Fc:operAdaptorProfileName managed object property")
_CfprVnicFcOperHostPort_Type = CfprVnicVnicOperHostPort
_CfprVnicFcOperHostPort_Object = MibTableColumn
cfprVnicFcOperHostPort = _CfprVnicFcOperHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 21),
    _CfprVnicFcOperHostPort_Type()
)
cfprVnicFcOperHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperHostPort.setDescription("Cisco Firepower vnic:Fc:operHostPort managed object property")
_CfprVnicFcOperIdentPoolName_Type = SnmpAdminString
_CfprVnicFcOperIdentPoolName_Object = MibTableColumn
cfprVnicFcOperIdentPoolName = _CfprVnicFcOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 22),
    _CfprVnicFcOperIdentPoolName_Type()
)
cfprVnicFcOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperIdentPoolName.setDescription("Cisco Firepower vnic:Fc:operIdentPoolName managed object property")
_CfprVnicFcOperNwTemplName_Type = SnmpAdminString
_CfprVnicFcOperNwTemplName_Object = MibTableColumn
cfprVnicFcOperNwTemplName = _CfprVnicFcOperNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 23),
    _CfprVnicFcOperNwTemplName_Type()
)
cfprVnicFcOperNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperNwTemplName.setDescription("Cisco Firepower vnic:Fc:operNwTemplName managed object property")
_CfprVnicFcOperOrder_Type = Gauge32
_CfprVnicFcOperOrder_Object = MibTableColumn
cfprVnicFcOperOrder = _CfprVnicFcOperOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 24),
    _CfprVnicFcOperOrder_Type()
)
cfprVnicFcOperOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperOrder.setDescription("Cisco Firepower vnic:Fc:operOrder managed object property")
_CfprVnicFcOperPinToGroupName_Type = SnmpAdminString
_CfprVnicFcOperPinToGroupName_Object = MibTableColumn
cfprVnicFcOperPinToGroupName = _CfprVnicFcOperPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 25),
    _CfprVnicFcOperPinToGroupName_Type()
)
cfprVnicFcOperPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperPinToGroupName.setDescription("Cisco Firepower vnic:Fc:operPinToGroupName managed object property")
_CfprVnicFcOperQosPolicyName_Type = SnmpAdminString
_CfprVnicFcOperQosPolicyName_Object = MibTableColumn
cfprVnicFcOperQosPolicyName = _CfprVnicFcOperQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 26),
    _CfprVnicFcOperQosPolicyName_Type()
)
cfprVnicFcOperQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperQosPolicyName.setDescription("Cisco Firepower vnic:Fc:operQosPolicyName managed object property")
_CfprVnicFcOperSpeed_Type = Gauge32
_CfprVnicFcOperSpeed_Object = MibTableColumn
cfprVnicFcOperSpeed = _CfprVnicFcOperSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 27),
    _CfprVnicFcOperSpeed_Type()
)
cfprVnicFcOperSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperSpeed.setDescription("Cisco Firepower vnic:Fc:operSpeed managed object property")
_CfprVnicFcOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicFcOperStatsPolicyName_Object = MibTableColumn
cfprVnicFcOperStatsPolicyName = _CfprVnicFcOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 28),
    _CfprVnicFcOperStatsPolicyName_Type()
)
cfprVnicFcOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperStatsPolicyName.setDescription("Cisco Firepower vnic:Fc:operStatsPolicyName managed object property")
_CfprVnicFcOperVcon_Type = SnmpAdminString
_CfprVnicFcOperVcon_Object = MibTableColumn
cfprVnicFcOperVcon = _CfprVnicFcOperVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 29),
    _CfprVnicFcOperVcon_Type()
)
cfprVnicFcOperVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOperVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOperVcon.setDescription("Cisco Firepower vnic:Fc:operVcon managed object property")
_CfprVnicFcOrder_Type = Gauge32
_CfprVnicFcOrder_Object = MibTableColumn
cfprVnicFcOrder = _CfprVnicFcOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 30),
    _CfprVnicFcOrder_Type()
)
cfprVnicFcOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOrder.setDescription("Cisco Firepower vnic:Fc:order managed object property")
_CfprVnicFcOwner_Type = CfprVnicConnectionOwner
_CfprVnicFcOwner_Object = MibTableColumn
cfprVnicFcOwner = _CfprVnicFcOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 31),
    _CfprVnicFcOwner_Type()
)
cfprVnicFcOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOwner.setDescription("Cisco Firepower vnic:Fc:owner managed object property")
_CfprVnicFcPersBind_Type = CfprVnicFcBasePersBind
_CfprVnicFcPersBind_Object = MibTableColumn
cfprVnicFcPersBind = _CfprVnicFcPersBind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 32),
    _CfprVnicFcPersBind_Type()
)
cfprVnicFcPersBind.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcPersBind.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcPersBind.setDescription("Cisco Firepower vnic:Fc:persBind managed object property")
_CfprVnicFcPersBindClear_Type = TruthValue
_CfprVnicFcPersBindClear_Object = MibTableColumn
cfprVnicFcPersBindClear = _CfprVnicFcPersBindClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 33),
    _CfprVnicFcPersBindClear_Type()
)
cfprVnicFcPersBindClear.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcPersBindClear.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcPersBindClear.setDescription("Cisco Firepower vnic:Fc:persBindClear managed object property")
_CfprVnicFcPinToGroupName_Type = SnmpAdminString
_CfprVnicFcPinToGroupName_Object = MibTableColumn
cfprVnicFcPinToGroupName = _CfprVnicFcPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 34),
    _CfprVnicFcPinToGroupName_Type()
)
cfprVnicFcPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcPinToGroupName.setDescription("Cisco Firepower vnic:Fc:pinToGroupName managed object property")
_CfprVnicFcQosPolicyName_Type = SnmpAdminString
_CfprVnicFcQosPolicyName_Object = MibTableColumn
cfprVnicFcQosPolicyName = _CfprVnicFcQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 35),
    _CfprVnicFcQosPolicyName_Type()
)
cfprVnicFcQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcQosPolicyName.setDescription("Cisco Firepower vnic:Fc:qosPolicyName managed object property")
_CfprVnicFcStatsPolicyName_Type = SnmpAdminString
_CfprVnicFcStatsPolicyName_Object = MibTableColumn
cfprVnicFcStatsPolicyName = _CfprVnicFcStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 36),
    _CfprVnicFcStatsPolicyName_Type()
)
cfprVnicFcStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcStatsPolicyName.setDescription("Cisco Firepower vnic:Fc:statsPolicyName managed object property")
_CfprVnicFcSwitchId_Type = CfprNetworkSwitchId
_CfprVnicFcSwitchId_Object = MibTableColumn
cfprVnicFcSwitchId = _CfprVnicFcSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 37),
    _CfprVnicFcSwitchId_Type()
)
cfprVnicFcSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcSwitchId.setDescription("Cisco Firepower vnic:Fc:switchId managed object property")
_CfprVnicFcType_Type = CfprVnicFcBaseType
_CfprVnicFcType_Object = MibTableColumn
cfprVnicFcType = _CfprVnicFcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 14, 1, 38),
    _CfprVnicFcType_Type()
)
cfprVnicFcType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcType.setDescription("Cisco Firepower vnic:Fc:type managed object property")
_CfprVnicFcGroupDefTable_Object = MibTable
cfprVnicFcGroupDefTable = _CfprVnicFcGroupDefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15)
)
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefTable.setDescription("Cisco Firepower vnic:FcGroupDef managed object table")
_CfprVnicFcGroupDefEntry_Object = MibTableRow
cfprVnicFcGroupDefEntry = _CfprVnicFcGroupDefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1)
)
cfprVnicFcGroupDefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicFcGroupDefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefEntry.setDescription("Entry for the cfprVnicFcGroupDefTable table.")
_CfprVnicFcGroupDefInstanceId_Type = CfprManagedObjectId
_CfprVnicFcGroupDefInstanceId_Object = MibTableColumn
cfprVnicFcGroupDefInstanceId = _CfprVnicFcGroupDefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 1),
    _CfprVnicFcGroupDefInstanceId_Type()
)
cfprVnicFcGroupDefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicFcGroupDefDn_Type = CfprManagedObjectDn
_CfprVnicFcGroupDefDn_Object = MibTableColumn
cfprVnicFcGroupDefDn = _CfprVnicFcGroupDefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 2),
    _CfprVnicFcGroupDefDn_Type()
)
cfprVnicFcGroupDefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefDn.setDescription("Cisco Firepower vnic:FcGroupDef:dn managed object property")
_CfprVnicFcGroupDefRn_Type = SnmpAdminString
_CfprVnicFcGroupDefRn_Object = MibTableColumn
cfprVnicFcGroupDefRn = _CfprVnicFcGroupDefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 3),
    _CfprVnicFcGroupDefRn_Type()
)
cfprVnicFcGroupDefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefRn.setDescription("Cisco Firepower vnic:FcGroupDef:rn managed object property")
_CfprVnicFcGroupDefAdaptorProfileName_Type = SnmpAdminString
_CfprVnicFcGroupDefAdaptorProfileName_Object = MibTableColumn
cfprVnicFcGroupDefAdaptorProfileName = _CfprVnicFcGroupDefAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 4),
    _CfprVnicFcGroupDefAdaptorProfileName_Type()
)
cfprVnicFcGroupDefAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefAdaptorProfileName.setDescription("Cisco Firepower vnic:FcGroupDef:adaptorProfileName managed object property")
_CfprVnicFcGroupDefDescr_Type = SnmpAdminString
_CfprVnicFcGroupDefDescr_Object = MibTableColumn
cfprVnicFcGroupDefDescr = _CfprVnicFcGroupDefDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 5),
    _CfprVnicFcGroupDefDescr_Type()
)
cfprVnicFcGroupDefDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefDescr.setDescription("Cisco Firepower vnic:FcGroupDef:descr managed object property")
_CfprVnicFcGroupDefIdentPoolName_Type = SnmpAdminString
_CfprVnicFcGroupDefIdentPoolName_Object = MibTableColumn
cfprVnicFcGroupDefIdentPoolName = _CfprVnicFcGroupDefIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 6),
    _CfprVnicFcGroupDefIdentPoolName_Type()
)
cfprVnicFcGroupDefIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefIdentPoolName.setDescription("Cisco Firepower vnic:FcGroupDef:identPoolName managed object property")
_CfprVnicFcGroupDefIntId_Type = SnmpAdminString
_CfprVnicFcGroupDefIntId_Object = MibTableColumn
cfprVnicFcGroupDefIntId = _CfprVnicFcGroupDefIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 7),
    _CfprVnicFcGroupDefIntId_Type()
)
cfprVnicFcGroupDefIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefIntId.setDescription("Cisco Firepower vnic:FcGroupDef:intId managed object property")
_CfprVnicFcGroupDefMaxDataFieldSize_Type = Gauge32
_CfprVnicFcGroupDefMaxDataFieldSize_Object = MibTableColumn
cfprVnicFcGroupDefMaxDataFieldSize = _CfprVnicFcGroupDefMaxDataFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 8),
    _CfprVnicFcGroupDefMaxDataFieldSize_Type()
)
cfprVnicFcGroupDefMaxDataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefMaxDataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefMaxDataFieldSize.setDescription("Cisco Firepower vnic:FcGroupDef:maxDataFieldSize managed object property")
_CfprVnicFcGroupDefName_Type = SnmpAdminString
_CfprVnicFcGroupDefName_Object = MibTableColumn
cfprVnicFcGroupDefName = _CfprVnicFcGroupDefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 9),
    _CfprVnicFcGroupDefName_Type()
)
cfprVnicFcGroupDefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefName.setDescription("Cisco Firepower vnic:FcGroupDef:name managed object property")
_CfprVnicFcGroupDefNwTemplName_Type = SnmpAdminString
_CfprVnicFcGroupDefNwTemplName_Object = MibTableColumn
cfprVnicFcGroupDefNwTemplName = _CfprVnicFcGroupDefNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 10),
    _CfprVnicFcGroupDefNwTemplName_Type()
)
cfprVnicFcGroupDefNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefNwTemplName.setDescription("Cisco Firepower vnic:FcGroupDef:nwTemplName managed object property")
_CfprVnicFcGroupDefOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupDefOperStatsPolicyName_Object = MibTableColumn
cfprVnicFcGroupDefOperStatsPolicyName = _CfprVnicFcGroupDefOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 11),
    _CfprVnicFcGroupDefOperStatsPolicyName_Type()
)
cfprVnicFcGroupDefOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefOperStatsPolicyName.setDescription("Cisco Firepower vnic:FcGroupDef:operStatsPolicyName managed object property")
_CfprVnicFcGroupDefOperStorageConnPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupDefOperStorageConnPolicyName_Object = MibTableColumn
cfprVnicFcGroupDefOperStorageConnPolicyName = _CfprVnicFcGroupDefOperStorageConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 12),
    _CfprVnicFcGroupDefOperStorageConnPolicyName_Type()
)
cfprVnicFcGroupDefOperStorageConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefOperStorageConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefOperStorageConnPolicyName.setDescription("Cisco Firepower vnic:FcGroupDef:operStorageConnPolicyName managed object property")
_CfprVnicFcGroupDefPolicyLevel_Type = Gauge32
_CfprVnicFcGroupDefPolicyLevel_Object = MibTableColumn
cfprVnicFcGroupDefPolicyLevel = _CfprVnicFcGroupDefPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 13),
    _CfprVnicFcGroupDefPolicyLevel_Type()
)
cfprVnicFcGroupDefPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefPolicyLevel.setDescription("Cisco Firepower vnic:FcGroupDef:policyLevel managed object property")
_CfprVnicFcGroupDefPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicFcGroupDefPolicyOwner_Object = MibTableColumn
cfprVnicFcGroupDefPolicyOwner = _CfprVnicFcGroupDefPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 14),
    _CfprVnicFcGroupDefPolicyOwner_Type()
)
cfprVnicFcGroupDefPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefPolicyOwner.setDescription("Cisco Firepower vnic:FcGroupDef:policyOwner managed object property")
_CfprVnicFcGroupDefQosPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupDefQosPolicyName_Object = MibTableColumn
cfprVnicFcGroupDefQosPolicyName = _CfprVnicFcGroupDefQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 15),
    _CfprVnicFcGroupDefQosPolicyName_Type()
)
cfprVnicFcGroupDefQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefQosPolicyName.setDescription("Cisco Firepower vnic:FcGroupDef:qosPolicyName managed object property")
_CfprVnicFcGroupDefStatsPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupDefStatsPolicyName_Object = MibTableColumn
cfprVnicFcGroupDefStatsPolicyName = _CfprVnicFcGroupDefStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 16),
    _CfprVnicFcGroupDefStatsPolicyName_Type()
)
cfprVnicFcGroupDefStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefStatsPolicyName.setDescription("Cisco Firepower vnic:FcGroupDef:statsPolicyName managed object property")
_CfprVnicFcGroupDefStorageConnPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupDefStorageConnPolicyName_Object = MibTableColumn
cfprVnicFcGroupDefStorageConnPolicyName = _CfprVnicFcGroupDefStorageConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 15, 1, 17),
    _CfprVnicFcGroupDefStorageConnPolicyName_Type()
)
cfprVnicFcGroupDefStorageConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefStorageConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupDefStorageConnPolicyName.setDescription("Cisco Firepower vnic:FcGroupDef:storageConnPolicyName managed object property")
_CfprVnicFcGroupTemplTable_Object = MibTable
cfprVnicFcGroupTemplTable = _CfprVnicFcGroupTemplTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16)
)
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplTable.setDescription("Cisco Firepower vnic:FcGroupTempl managed object table")
_CfprVnicFcGroupTemplEntry_Object = MibTableRow
cfprVnicFcGroupTemplEntry = _CfprVnicFcGroupTemplEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1)
)
cfprVnicFcGroupTemplEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicFcGroupTemplInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplEntry.setDescription("Entry for the cfprVnicFcGroupTemplTable table.")
_CfprVnicFcGroupTemplInstanceId_Type = CfprManagedObjectId
_CfprVnicFcGroupTemplInstanceId_Object = MibTableColumn
cfprVnicFcGroupTemplInstanceId = _CfprVnicFcGroupTemplInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 1),
    _CfprVnicFcGroupTemplInstanceId_Type()
)
cfprVnicFcGroupTemplInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicFcGroupTemplDn_Type = CfprManagedObjectDn
_CfprVnicFcGroupTemplDn_Object = MibTableColumn
cfprVnicFcGroupTemplDn = _CfprVnicFcGroupTemplDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 2),
    _CfprVnicFcGroupTemplDn_Type()
)
cfprVnicFcGroupTemplDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplDn.setDescription("Cisco Firepower vnic:FcGroupTempl:dn managed object property")
_CfprVnicFcGroupTemplRn_Type = SnmpAdminString
_CfprVnicFcGroupTemplRn_Object = MibTableColumn
cfprVnicFcGroupTemplRn = _CfprVnicFcGroupTemplRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 3),
    _CfprVnicFcGroupTemplRn_Type()
)
cfprVnicFcGroupTemplRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplRn.setDescription("Cisco Firepower vnic:FcGroupTempl:rn managed object property")
_CfprVnicFcGroupTemplAdaptorProfileName_Type = SnmpAdminString
_CfprVnicFcGroupTemplAdaptorProfileName_Object = MibTableColumn
cfprVnicFcGroupTemplAdaptorProfileName = _CfprVnicFcGroupTemplAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 4),
    _CfprVnicFcGroupTemplAdaptorProfileName_Type()
)
cfprVnicFcGroupTemplAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplAdaptorProfileName.setDescription("Cisco Firepower vnic:FcGroupTempl:adaptorProfileName managed object property")
_CfprVnicFcGroupTemplDescr_Type = SnmpAdminString
_CfprVnicFcGroupTemplDescr_Object = MibTableColumn
cfprVnicFcGroupTemplDescr = _CfprVnicFcGroupTemplDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 5),
    _CfprVnicFcGroupTemplDescr_Type()
)
cfprVnicFcGroupTemplDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplDescr.setDescription("Cisco Firepower vnic:FcGroupTempl:descr managed object property")
_CfprVnicFcGroupTemplIdentPoolName_Type = SnmpAdminString
_CfprVnicFcGroupTemplIdentPoolName_Object = MibTableColumn
cfprVnicFcGroupTemplIdentPoolName = _CfprVnicFcGroupTemplIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 6),
    _CfprVnicFcGroupTemplIdentPoolName_Type()
)
cfprVnicFcGroupTemplIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplIdentPoolName.setDescription("Cisco Firepower vnic:FcGroupTempl:identPoolName managed object property")
_CfprVnicFcGroupTemplIntId_Type = SnmpAdminString
_CfprVnicFcGroupTemplIntId_Object = MibTableColumn
cfprVnicFcGroupTemplIntId = _CfprVnicFcGroupTemplIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 7),
    _CfprVnicFcGroupTemplIntId_Type()
)
cfprVnicFcGroupTemplIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplIntId.setDescription("Cisco Firepower vnic:FcGroupTempl:intId managed object property")
_CfprVnicFcGroupTemplMaxDataFieldSize_Type = Gauge32
_CfprVnicFcGroupTemplMaxDataFieldSize_Object = MibTableColumn
cfprVnicFcGroupTemplMaxDataFieldSize = _CfprVnicFcGroupTemplMaxDataFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 8),
    _CfprVnicFcGroupTemplMaxDataFieldSize_Type()
)
cfprVnicFcGroupTemplMaxDataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplMaxDataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplMaxDataFieldSize.setDescription("Cisco Firepower vnic:FcGroupTempl:maxDataFieldSize managed object property")
_CfprVnicFcGroupTemplName_Type = SnmpAdminString
_CfprVnicFcGroupTemplName_Object = MibTableColumn
cfprVnicFcGroupTemplName = _CfprVnicFcGroupTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 9),
    _CfprVnicFcGroupTemplName_Type()
)
cfprVnicFcGroupTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplName.setDescription("Cisco Firepower vnic:FcGroupTempl:name managed object property")
_CfprVnicFcGroupTemplNwTemplName_Type = SnmpAdminString
_CfprVnicFcGroupTemplNwTemplName_Object = MibTableColumn
cfprVnicFcGroupTemplNwTemplName = _CfprVnicFcGroupTemplNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 10),
    _CfprVnicFcGroupTemplNwTemplName_Type()
)
cfprVnicFcGroupTemplNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplNwTemplName.setDescription("Cisco Firepower vnic:FcGroupTempl:nwTemplName managed object property")
_CfprVnicFcGroupTemplOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupTemplOperStatsPolicyName_Object = MibTableColumn
cfprVnicFcGroupTemplOperStatsPolicyName = _CfprVnicFcGroupTemplOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 11),
    _CfprVnicFcGroupTemplOperStatsPolicyName_Type()
)
cfprVnicFcGroupTemplOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplOperStatsPolicyName.setDescription("Cisco Firepower vnic:FcGroupTempl:operStatsPolicyName managed object property")
_CfprVnicFcGroupTemplOperStorageConnPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupTemplOperStorageConnPolicyName_Object = MibTableColumn
cfprVnicFcGroupTemplOperStorageConnPolicyName = _CfprVnicFcGroupTemplOperStorageConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 12),
    _CfprVnicFcGroupTemplOperStorageConnPolicyName_Type()
)
cfprVnicFcGroupTemplOperStorageConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplOperStorageConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplOperStorageConnPolicyName.setDescription("Cisco Firepower vnic:FcGroupTempl:operStorageConnPolicyName managed object property")
_CfprVnicFcGroupTemplPolicyLevel_Type = Gauge32
_CfprVnicFcGroupTemplPolicyLevel_Object = MibTableColumn
cfprVnicFcGroupTemplPolicyLevel = _CfprVnicFcGroupTemplPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 13),
    _CfprVnicFcGroupTemplPolicyLevel_Type()
)
cfprVnicFcGroupTemplPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplPolicyLevel.setDescription("Cisco Firepower vnic:FcGroupTempl:policyLevel managed object property")
_CfprVnicFcGroupTemplPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicFcGroupTemplPolicyOwner_Object = MibTableColumn
cfprVnicFcGroupTemplPolicyOwner = _CfprVnicFcGroupTemplPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 14),
    _CfprVnicFcGroupTemplPolicyOwner_Type()
)
cfprVnicFcGroupTemplPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplPolicyOwner.setDescription("Cisco Firepower vnic:FcGroupTempl:policyOwner managed object property")
_CfprVnicFcGroupTemplQosPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupTemplQosPolicyName_Object = MibTableColumn
cfprVnicFcGroupTemplQosPolicyName = _CfprVnicFcGroupTemplQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 15),
    _CfprVnicFcGroupTemplQosPolicyName_Type()
)
cfprVnicFcGroupTemplQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplQosPolicyName.setDescription("Cisco Firepower vnic:FcGroupTempl:qosPolicyName managed object property")
_CfprVnicFcGroupTemplStatsPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupTemplStatsPolicyName_Object = MibTableColumn
cfprVnicFcGroupTemplStatsPolicyName = _CfprVnicFcGroupTemplStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 16),
    _CfprVnicFcGroupTemplStatsPolicyName_Type()
)
cfprVnicFcGroupTemplStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplStatsPolicyName.setDescription("Cisco Firepower vnic:FcGroupTempl:statsPolicyName managed object property")
_CfprVnicFcGroupTemplStorageConnPolicyName_Type = SnmpAdminString
_CfprVnicFcGroupTemplStorageConnPolicyName_Object = MibTableColumn
cfprVnicFcGroupTemplStorageConnPolicyName = _CfprVnicFcGroupTemplStorageConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 17),
    _CfprVnicFcGroupTemplStorageConnPolicyName_Type()
)
cfprVnicFcGroupTemplStorageConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplStorageConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplStorageConnPolicyName.setDescription("Cisco Firepower vnic:FcGroupTempl:storageConnPolicyName managed object property")
_CfprVnicFcGroupTemplTemplType_Type = CfprVnicTemplateType
_CfprVnicFcGroupTemplTemplType_Object = MibTableColumn
cfprVnicFcGroupTemplTemplType = _CfprVnicFcGroupTemplTemplType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 16, 1, 18),
    _CfprVnicFcGroupTemplTemplType_Type()
)
cfprVnicFcGroupTemplTemplType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplTemplType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcGroupTemplTemplType.setDescription("Cisco Firepower vnic:FcGroupTempl:templType managed object property")
_CfprVnicFcIfTable_Object = MibTable
cfprVnicFcIfTable = _CfprVnicFcIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17)
)
if mibBuilder.loadTexts:
    cfprVnicFcIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfTable.setDescription("Cisco Firepower vnic:FcIf managed object table")
_CfprVnicFcIfEntry_Object = MibTableRow
cfprVnicFcIfEntry = _CfprVnicFcIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1)
)
cfprVnicFcIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicFcIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicFcIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfEntry.setDescription("Entry for the cfprVnicFcIfTable table.")
_CfprVnicFcIfInstanceId_Type = CfprManagedObjectId
_CfprVnicFcIfInstanceId_Object = MibTableColumn
cfprVnicFcIfInstanceId = _CfprVnicFcIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 1),
    _CfprVnicFcIfInstanceId_Type()
)
cfprVnicFcIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicFcIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicFcIfDn_Type = CfprManagedObjectDn
_CfprVnicFcIfDn_Object = MibTableColumn
cfprVnicFcIfDn = _CfprVnicFcIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 2),
    _CfprVnicFcIfDn_Type()
)
cfprVnicFcIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfDn.setDescription("Cisco Firepower vnic:FcIf:dn managed object property")
_CfprVnicFcIfRn_Type = SnmpAdminString
_CfprVnicFcIfRn_Object = MibTableColumn
cfprVnicFcIfRn = _CfprVnicFcIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 3),
    _CfprVnicFcIfRn_Type()
)
cfprVnicFcIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfRn.setDescription("Cisco Firepower vnic:FcIf:rn managed object property")
_CfprVnicFcIfConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicFcIfConfigQualifier_Object = MibTableColumn
cfprVnicFcIfConfigQualifier = _CfprVnicFcIfConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 4),
    _CfprVnicFcIfConfigQualifier_Type()
)
cfprVnicFcIfConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfConfigQualifier.setDescription("Cisco Firepower vnic:FcIf:configQualifier managed object property")
_CfprVnicFcIfInitiator_Type = Unsigned64
_CfprVnicFcIfInitiator_Object = MibTableColumn
cfprVnicFcIfInitiator = _CfprVnicFcIfInitiator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 5),
    _CfprVnicFcIfInitiator_Type()
)
cfprVnicFcIfInitiator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfInitiator.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfInitiator.setDescription("Cisco Firepower vnic:FcIf:initiator managed object property")
_CfprVnicFcIfName_Type = SnmpAdminString
_CfprVnicFcIfName_Object = MibTableColumn
cfprVnicFcIfName = _CfprVnicFcIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 6),
    _CfprVnicFcIfName_Type()
)
cfprVnicFcIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfName.setDescription("Cisco Firepower vnic:FcIf:name managed object property")
_CfprVnicFcIfOperState_Type = CfprVnicIfOperState
_CfprVnicFcIfOperState_Object = MibTableColumn
cfprVnicFcIfOperState = _CfprVnicFcIfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 7),
    _CfprVnicFcIfOperState_Type()
)
cfprVnicFcIfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfOperState.setDescription("Cisco Firepower vnic:FcIf:operState managed object property")
_CfprVnicFcIfOperVnetDn_Type = SnmpAdminString
_CfprVnicFcIfOperVnetDn_Object = MibTableColumn
cfprVnicFcIfOperVnetDn = _CfprVnicFcIfOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 8),
    _CfprVnicFcIfOperVnetDn_Type()
)
cfprVnicFcIfOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfOperVnetDn.setDescription("Cisco Firepower vnic:FcIf:operVnetDn managed object property")
_CfprVnicFcIfOperVnetName_Type = SnmpAdminString
_CfprVnicFcIfOperVnetName_Object = MibTableColumn
cfprVnicFcIfOperVnetName = _CfprVnicFcIfOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 9),
    _CfprVnicFcIfOperVnetName_Type()
)
cfprVnicFcIfOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfOperVnetName.setDescription("Cisco Firepower vnic:FcIf:operVnetName managed object property")
_CfprVnicFcIfOwner_Type = CfprVnicConnectionOwner
_CfprVnicFcIfOwner_Object = MibTableColumn
cfprVnicFcIfOwner = _CfprVnicFcIfOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 10),
    _CfprVnicFcIfOwner_Type()
)
cfprVnicFcIfOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfOwner.setDescription("Cisco Firepower vnic:FcIf:owner managed object property")
_CfprVnicFcIfPubNwId_Type = Gauge32
_CfprVnicFcIfPubNwId_Object = MibTableColumn
cfprVnicFcIfPubNwId = _CfprVnicFcIfPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 11),
    _CfprVnicFcIfPubNwId_Type()
)
cfprVnicFcIfPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfPubNwId.setDescription("Cisco Firepower vnic:FcIf:pubNwId managed object property")
_CfprVnicFcIfSharing_Type = CfprFabricVlanSharingType
_CfprVnicFcIfSharing_Object = MibTableColumn
cfprVnicFcIfSharing = _CfprVnicFcIfSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 12),
    _CfprVnicFcIfSharing_Type()
)
cfprVnicFcIfSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfSharing.setDescription("Cisco Firepower vnic:FcIf:sharing managed object property")
_CfprVnicFcIfSwitchId_Type = CfprVnicL2IfSwitchId
_CfprVnicFcIfSwitchId_Object = MibTableColumn
cfprVnicFcIfSwitchId = _CfprVnicFcIfSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 13),
    _CfprVnicFcIfSwitchId_Type()
)
cfprVnicFcIfSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfSwitchId.setDescription("Cisco Firepower vnic:FcIf:switchId managed object property")
_CfprVnicFcIfType_Type = CfprVnicAFcIfType
_CfprVnicFcIfType_Object = MibTableColumn
cfprVnicFcIfType = _CfprVnicFcIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 14),
    _CfprVnicFcIfType_Type()
)
cfprVnicFcIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfType.setDescription("Cisco Firepower vnic:FcIf:type managed object property")
_CfprVnicFcIfVnet_Type = Gauge32
_CfprVnicFcIfVnet_Object = MibTableColumn
cfprVnicFcIfVnet = _CfprVnicFcIfVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 17, 1, 15),
    _CfprVnicFcIfVnet_Type()
)
cfprVnicFcIfVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcIfVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcIfVnet.setDescription("Cisco Firepower vnic:FcIf:vnet managed object property")
_CfprVnicFcLifTable_Object = MibTable
cfprVnicFcLifTable = _CfprVnicFcLifTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18)
)
if mibBuilder.loadTexts:
    cfprVnicFcLifTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifTable.setDescription("Cisco Firepower vnic:FcLif managed object table")
_CfprVnicFcLifEntry_Object = MibTableRow
cfprVnicFcLifEntry = _CfprVnicFcLifEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1)
)
cfprVnicFcLifEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicFcLifInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicFcLifEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifEntry.setDescription("Entry for the cfprVnicFcLifTable table.")
_CfprVnicFcLifInstanceId_Type = CfprManagedObjectId
_CfprVnicFcLifInstanceId_Object = MibTableColumn
cfprVnicFcLifInstanceId = _CfprVnicFcLifInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 1),
    _CfprVnicFcLifInstanceId_Type()
)
cfprVnicFcLifInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicFcLifInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicFcLifDn_Type = CfprManagedObjectDn
_CfprVnicFcLifDn_Object = MibTableColumn
cfprVnicFcLifDn = _CfprVnicFcLifDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 2),
    _CfprVnicFcLifDn_Type()
)
cfprVnicFcLifDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifDn.setDescription("Cisco Firepower vnic:FcLif:dn managed object property")
_CfprVnicFcLifRn_Type = SnmpAdminString
_CfprVnicFcLifRn_Object = MibTableColumn
cfprVnicFcLifRn = _CfprVnicFcLifRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 3),
    _CfprVnicFcLifRn_Type()
)
cfprVnicFcLifRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifRn.setDescription("Cisco Firepower vnic:FcLif:rn managed object property")
_CfprVnicFcLifAddr_Type = Unsigned64
_CfprVnicFcLifAddr_Object = MibTableColumn
cfprVnicFcLifAddr = _CfprVnicFcLifAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 4),
    _CfprVnicFcLifAddr_Type()
)
cfprVnicFcLifAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifAddr.setDescription("Cisco Firepower vnic:FcLif:addr managed object property")
_CfprVnicFcLifName_Type = SnmpAdminString
_CfprVnicFcLifName_Object = MibTableColumn
cfprVnicFcLifName = _CfprVnicFcLifName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 5),
    _CfprVnicFcLifName_Type()
)
cfprVnicFcLifName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifName.setDescription("Cisco Firepower vnic:FcLif:name managed object property")
_CfprVnicFcLifNicDn_Type = SnmpAdminString
_CfprVnicFcLifNicDn_Object = MibTableColumn
cfprVnicFcLifNicDn = _CfprVnicFcLifNicDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 6),
    _CfprVnicFcLifNicDn_Type()
)
cfprVnicFcLifNicDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifNicDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifNicDn.setDescription("Cisco Firepower vnic:FcLif:nicDn managed object property")
_CfprVnicFcLifOwner_Type = CfprVnicConnectionOwner
_CfprVnicFcLifOwner_Object = MibTableColumn
cfprVnicFcLifOwner = _CfprVnicFcLifOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 7),
    _CfprVnicFcLifOwner_Type()
)
cfprVnicFcLifOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifOwner.setDescription("Cisco Firepower vnic:FcLif:owner managed object property")
_CfprVnicFcLifSwitchId_Type = CfprNetworkSwitchId
_CfprVnicFcLifSwitchId_Object = MibTableColumn
cfprVnicFcLifSwitchId = _CfprVnicFcLifSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 8),
    _CfprVnicFcLifSwitchId_Type()
)
cfprVnicFcLifSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifSwitchId.setDescription("Cisco Firepower vnic:FcLif:switchId managed object property")
_CfprVnicFcLifType_Type = CfprVnicConnectionType
_CfprVnicFcLifType_Object = MibTableColumn
cfprVnicFcLifType = _CfprVnicFcLifType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 9),
    _CfprVnicFcLifType_Type()
)
cfprVnicFcLifType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifType.setDescription("Cisco Firepower vnic:FcLif:type managed object property")
_CfprVnicFcLifVnicDn_Type = SnmpAdminString
_CfprVnicFcLifVnicDn_Object = MibTableColumn
cfprVnicFcLifVnicDn = _CfprVnicFcLifVnicDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 18, 1, 10),
    _CfprVnicFcLifVnicDn_Type()
)
cfprVnicFcLifVnicDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcLifVnicDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcLifVnicDn.setDescription("Cisco Firepower vnic:FcLif:vnicDn managed object property")
_CfprVnicFcNodeTable_Object = MibTable
cfprVnicFcNodeTable = _CfprVnicFcNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19)
)
if mibBuilder.loadTexts:
    cfprVnicFcNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeTable.setDescription("Cisco Firepower vnic:FcNode managed object table")
_CfprVnicFcNodeEntry_Object = MibTableRow
cfprVnicFcNodeEntry = _CfprVnicFcNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1)
)
cfprVnicFcNodeEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicFcNodeInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicFcNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeEntry.setDescription("Entry for the cfprVnicFcNodeTable table.")
_CfprVnicFcNodeInstanceId_Type = CfprManagedObjectId
_CfprVnicFcNodeInstanceId_Object = MibTableColumn
cfprVnicFcNodeInstanceId = _CfprVnicFcNodeInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 1),
    _CfprVnicFcNodeInstanceId_Type()
)
cfprVnicFcNodeInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicFcNodeInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicFcNodeDn_Type = CfprManagedObjectDn
_CfprVnicFcNodeDn_Object = MibTableColumn
cfprVnicFcNodeDn = _CfprVnicFcNodeDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 2),
    _CfprVnicFcNodeDn_Type()
)
cfprVnicFcNodeDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeDn.setDescription("Cisco Firepower vnic:FcNode:dn managed object property")
_CfprVnicFcNodeRn_Type = SnmpAdminString
_CfprVnicFcNodeRn_Object = MibTableColumn
cfprVnicFcNodeRn = _CfprVnicFcNodeRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 3),
    _CfprVnicFcNodeRn_Type()
)
cfprVnicFcNodeRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeRn.setDescription("Cisco Firepower vnic:FcNode:rn managed object property")
_CfprVnicFcNodeAddrData_Type = Unsigned64
_CfprVnicFcNodeAddrData_Object = MibTableColumn
cfprVnicFcNodeAddrData = _CfprVnicFcNodeAddrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 4),
    _CfprVnicFcNodeAddrData_Type()
)
cfprVnicFcNodeAddrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeAddrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeAddrData.setDescription("Cisco Firepower vnic:FcNode:addr managed object property")
_CfprVnicFcNodeFltAggr_Type = Unsigned64
_CfprVnicFcNodeFltAggr_Object = MibTableColumn
cfprVnicFcNodeFltAggr = _CfprVnicFcNodeFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 5),
    _CfprVnicFcNodeFltAggr_Type()
)
cfprVnicFcNodeFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeFltAggr.setDescription("Cisco Firepower vnic:FcNode:fltAggr managed object property")
_CfprVnicFcNodeIdentPoolName_Type = SnmpAdminString
_CfprVnicFcNodeIdentPoolName_Object = MibTableColumn
cfprVnicFcNodeIdentPoolName = _CfprVnicFcNodeIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 6),
    _CfprVnicFcNodeIdentPoolName_Type()
)
cfprVnicFcNodeIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeIdentPoolName.setDescription("Cisco Firepower vnic:FcNode:identPoolName managed object property")
_CfprVnicFcNodeMaxDerivableWWPN_Type = Gauge32
_CfprVnicFcNodeMaxDerivableWWPN_Object = MibTableColumn
cfprVnicFcNodeMaxDerivableWWPN = _CfprVnicFcNodeMaxDerivableWWPN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 7),
    _CfprVnicFcNodeMaxDerivableWWPN_Type()
)
cfprVnicFcNodeMaxDerivableWWPN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeMaxDerivableWWPN.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeMaxDerivableWWPN.setDescription("Cisco Firepower vnic:FcNode:maxDerivableWWPN managed object property")
_CfprVnicFcNodeOperIdentPoolName_Type = SnmpAdminString
_CfprVnicFcNodeOperIdentPoolName_Object = MibTableColumn
cfprVnicFcNodeOperIdentPoolName = _CfprVnicFcNodeOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 8),
    _CfprVnicFcNodeOperIdentPoolName_Type()
)
cfprVnicFcNodeOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeOperIdentPoolName.setDescription("Cisco Firepower vnic:FcNode:operIdentPoolName managed object property")
_CfprVnicFcNodeOwner_Type = CfprVnicFcNodeOwner
_CfprVnicFcNodeOwner_Object = MibTableColumn
cfprVnicFcNodeOwner = _CfprVnicFcNodeOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 19, 1, 9),
    _CfprVnicFcNodeOwner_Type()
)
cfprVnicFcNodeOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcNodeOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcNodeOwner.setDescription("Cisco Firepower vnic:FcNode:owner managed object property")
_CfprVnicFcOEIfTable_Object = MibTable
cfprVnicFcOEIfTable = _CfprVnicFcOEIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20)
)
if mibBuilder.loadTexts:
    cfprVnicFcOEIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfTable.setDescription("Cisco Firepower vnic:FcOEIf managed object table")
_CfprVnicFcOEIfEntry_Object = MibTableRow
cfprVnicFcOEIfEntry = _CfprVnicFcOEIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1)
)
cfprVnicFcOEIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicFcOEIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicFcOEIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfEntry.setDescription("Entry for the cfprVnicFcOEIfTable table.")
_CfprVnicFcOEIfInstanceId_Type = CfprManagedObjectId
_CfprVnicFcOEIfInstanceId_Object = MibTableColumn
cfprVnicFcOEIfInstanceId = _CfprVnicFcOEIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 1),
    _CfprVnicFcOEIfInstanceId_Type()
)
cfprVnicFcOEIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicFcOEIfDn_Type = CfprManagedObjectDn
_CfprVnicFcOEIfDn_Object = MibTableColumn
cfprVnicFcOEIfDn = _CfprVnicFcOEIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 2),
    _CfprVnicFcOEIfDn_Type()
)
cfprVnicFcOEIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfDn.setDescription("Cisco Firepower vnic:FcOEIf:dn managed object property")
_CfprVnicFcOEIfRn_Type = SnmpAdminString
_CfprVnicFcOEIfRn_Object = MibTableColumn
cfprVnicFcOEIfRn = _CfprVnicFcOEIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 3),
    _CfprVnicFcOEIfRn_Type()
)
cfprVnicFcOEIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfRn.setDescription("Cisco Firepower vnic:FcOEIf:rn managed object property")
_CfprVnicFcOEIfConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicFcOEIfConfigQualifier_Object = MibTableColumn
cfprVnicFcOEIfConfigQualifier = _CfprVnicFcOEIfConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 4),
    _CfprVnicFcOEIfConfigQualifier_Type()
)
cfprVnicFcOEIfConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfConfigQualifier.setDescription("Cisco Firepower vnic:FcOEIf:configQualifier managed object property")
_CfprVnicFcOEIfInitiator_Type = Unsigned64
_CfprVnicFcOEIfInitiator_Object = MibTableColumn
cfprVnicFcOEIfInitiator = _CfprVnicFcOEIfInitiator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 5),
    _CfprVnicFcOEIfInitiator_Type()
)
cfprVnicFcOEIfInitiator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfInitiator.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfInitiator.setDescription("Cisco Firepower vnic:FcOEIf:initiator managed object property")
_CfprVnicFcOEIfName_Type = SnmpAdminString
_CfprVnicFcOEIfName_Object = MibTableColumn
cfprVnicFcOEIfName = _CfprVnicFcOEIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 6),
    _CfprVnicFcOEIfName_Type()
)
cfprVnicFcOEIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfName.setDescription("Cisco Firepower vnic:FcOEIf:name managed object property")
_CfprVnicFcOEIfOperState_Type = CfprVnicIfOperState
_CfprVnicFcOEIfOperState_Object = MibTableColumn
cfprVnicFcOEIfOperState = _CfprVnicFcOEIfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 7),
    _CfprVnicFcOEIfOperState_Type()
)
cfprVnicFcOEIfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOperState.setDescription("Cisco Firepower vnic:FcOEIf:operState managed object property")
_CfprVnicFcOEIfOperVnetDn_Type = SnmpAdminString
_CfprVnicFcOEIfOperVnetDn_Object = MibTableColumn
cfprVnicFcOEIfOperVnetDn = _CfprVnicFcOEIfOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 8),
    _CfprVnicFcOEIfOperVnetDn_Type()
)
cfprVnicFcOEIfOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOperVnetDn.setDescription("Cisco Firepower vnic:FcOEIf:operVnetDn managed object property")
_CfprVnicFcOEIfOperVnetName_Type = SnmpAdminString
_CfprVnicFcOEIfOperVnetName_Object = MibTableColumn
cfprVnicFcOEIfOperVnetName = _CfprVnicFcOEIfOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 9),
    _CfprVnicFcOEIfOperVnetName_Type()
)
cfprVnicFcOEIfOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOperVnetName.setDescription("Cisco Firepower vnic:FcOEIf:operVnetName managed object property")
_CfprVnicFcOEIfOwner_Type = CfprVnicConnectionOwner
_CfprVnicFcOEIfOwner_Object = MibTableColumn
cfprVnicFcOEIfOwner = _CfprVnicFcOEIfOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 10),
    _CfprVnicFcOEIfOwner_Type()
)
cfprVnicFcOEIfOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfOwner.setDescription("Cisco Firepower vnic:FcOEIf:owner managed object property")
_CfprVnicFcOEIfPubNwId_Type = Gauge32
_CfprVnicFcOEIfPubNwId_Object = MibTableColumn
cfprVnicFcOEIfPubNwId = _CfprVnicFcOEIfPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 11),
    _CfprVnicFcOEIfPubNwId_Type()
)
cfprVnicFcOEIfPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfPubNwId.setDescription("Cisco Firepower vnic:FcOEIf:pubNwId managed object property")
_CfprVnicFcOEIfSharing_Type = CfprFabricVlanSharingType
_CfprVnicFcOEIfSharing_Object = MibTableColumn
cfprVnicFcOEIfSharing = _CfprVnicFcOEIfSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 12),
    _CfprVnicFcOEIfSharing_Type()
)
cfprVnicFcOEIfSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfSharing.setDescription("Cisco Firepower vnic:FcOEIf:sharing managed object property")
_CfprVnicFcOEIfSwitchId_Type = CfprVnicL2IfSwitchId
_CfprVnicFcOEIfSwitchId_Object = MibTableColumn
cfprVnicFcOEIfSwitchId = _CfprVnicFcOEIfSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 13),
    _CfprVnicFcOEIfSwitchId_Type()
)
cfprVnicFcOEIfSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfSwitchId.setDescription("Cisco Firepower vnic:FcOEIf:switchId managed object property")
_CfprVnicFcOEIfType_Type = CfprVnicAFcIfType
_CfprVnicFcOEIfType_Object = MibTableColumn
cfprVnicFcOEIfType = _CfprVnicFcOEIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 14),
    _CfprVnicFcOEIfType_Type()
)
cfprVnicFcOEIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfType.setDescription("Cisco Firepower vnic:FcOEIf:type managed object property")
_CfprVnicFcOEIfVnet_Type = Gauge32
_CfprVnicFcOEIfVnet_Object = MibTableColumn
cfprVnicFcOEIfVnet = _CfprVnicFcOEIfVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 20, 1, 15),
    _CfprVnicFcOEIfVnet_Type()
)
cfprVnicFcOEIfVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicFcOEIfVnet.setDescription("Cisco Firepower vnic:FcOEIf:vnet managed object property")
_CfprVnicIPv4DhcpTable_Object = MibTable
cfprVnicIPv4DhcpTable = _CfprVnicIPv4DhcpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21)
)
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpTable.setDescription("Cisco Firepower vnic:IPv4Dhcp managed object table")
_CfprVnicIPv4DhcpEntry_Object = MibTableRow
cfprVnicIPv4DhcpEntry = _CfprVnicIPv4DhcpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21, 1)
)
cfprVnicIPv4DhcpEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIPv4DhcpInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpEntry.setDescription("Entry for the cfprVnicIPv4DhcpTable table.")
_CfprVnicIPv4DhcpInstanceId_Type = CfprManagedObjectId
_CfprVnicIPv4DhcpInstanceId_Object = MibTableColumn
cfprVnicIPv4DhcpInstanceId = _CfprVnicIPv4DhcpInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21, 1, 1),
    _CfprVnicIPv4DhcpInstanceId_Type()
)
cfprVnicIPv4DhcpInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIPv4DhcpDn_Type = CfprManagedObjectDn
_CfprVnicIPv4DhcpDn_Object = MibTableColumn
cfprVnicIPv4DhcpDn = _CfprVnicIPv4DhcpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21, 1, 2),
    _CfprVnicIPv4DhcpDn_Type()
)
cfprVnicIPv4DhcpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpDn.setDescription("Cisco Firepower vnic:IPv4Dhcp:dn managed object property")
_CfprVnicIPv4DhcpRn_Type = SnmpAdminString
_CfprVnicIPv4DhcpRn_Object = MibTableColumn
cfprVnicIPv4DhcpRn = _CfprVnicIPv4DhcpRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21, 1, 3),
    _CfprVnicIPv4DhcpRn_Type()
)
cfprVnicIPv4DhcpRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpRn.setDescription("Cisco Firepower vnic:IPv4Dhcp:rn managed object property")
_CfprVnicIPv4DhcpAddr_Type = InetAddressIPv4
_CfprVnicIPv4DhcpAddr_Object = MibTableColumn
cfprVnicIPv4DhcpAddr = _CfprVnicIPv4DhcpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21, 1, 4),
    _CfprVnicIPv4DhcpAddr_Type()
)
cfprVnicIPv4DhcpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpAddr.setDescription("Cisco Firepower vnic:IPv4Dhcp:addr managed object property")
_CfprVnicIPv4DhcpDefGw_Type = InetAddressIPv4
_CfprVnicIPv4DhcpDefGw_Object = MibTableColumn
cfprVnicIPv4DhcpDefGw = _CfprVnicIPv4DhcpDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21, 1, 5),
    _CfprVnicIPv4DhcpDefGw_Type()
)
cfprVnicIPv4DhcpDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpDefGw.setDescription("Cisco Firepower vnic:IPv4Dhcp:defGw managed object property")
_CfprVnicIPv4DhcpSubnet_Type = InetAddressIPv4
_CfprVnicIPv4DhcpSubnet_Object = MibTableColumn
cfprVnicIPv4DhcpSubnet = _CfprVnicIPv4DhcpSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 21, 1, 6),
    _CfprVnicIPv4DhcpSubnet_Type()
)
cfprVnicIPv4DhcpSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DhcpSubnet.setDescription("Cisco Firepower vnic:IPv4Dhcp:subnet managed object property")
_CfprVnicIPv4DnsTable_Object = MibTable
cfprVnicIPv4DnsTable = _CfprVnicIPv4DnsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22)
)
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsTable.setDescription("Cisco Firepower vnic:IPv4Dns managed object table")
_CfprVnicIPv4DnsEntry_Object = MibTableRow
cfprVnicIPv4DnsEntry = _CfprVnicIPv4DnsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1)
)
cfprVnicIPv4DnsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIPv4DnsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsEntry.setDescription("Entry for the cfprVnicIPv4DnsTable table.")
_CfprVnicIPv4DnsInstanceId_Type = CfprManagedObjectId
_CfprVnicIPv4DnsInstanceId_Object = MibTableColumn
cfprVnicIPv4DnsInstanceId = _CfprVnicIPv4DnsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1, 1),
    _CfprVnicIPv4DnsInstanceId_Type()
)
cfprVnicIPv4DnsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIPv4DnsDn_Type = CfprManagedObjectDn
_CfprVnicIPv4DnsDn_Object = MibTableColumn
cfprVnicIPv4DnsDn = _CfprVnicIPv4DnsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1, 2),
    _CfprVnicIPv4DnsDn_Type()
)
cfprVnicIPv4DnsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsDn.setDescription("Cisco Firepower vnic:IPv4Dns:dn managed object property")
_CfprVnicIPv4DnsRn_Type = SnmpAdminString
_CfprVnicIPv4DnsRn_Object = MibTableColumn
cfprVnicIPv4DnsRn = _CfprVnicIPv4DnsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1, 3),
    _CfprVnicIPv4DnsRn_Type()
)
cfprVnicIPv4DnsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsRn.setDescription("Cisco Firepower vnic:IPv4Dns:rn managed object property")
_CfprVnicIPv4DnsAddr_Type = InetAddressIPv4
_CfprVnicIPv4DnsAddr_Object = MibTableColumn
cfprVnicIPv4DnsAddr = _CfprVnicIPv4DnsAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1, 4),
    _CfprVnicIPv4DnsAddr_Type()
)
cfprVnicIPv4DnsAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsAddr.setDescription("Cisco Firepower vnic:IPv4Dns:addr managed object property")
_CfprVnicIPv4DnsDefGw_Type = InetAddressIPv4
_CfprVnicIPv4DnsDefGw_Object = MibTableColumn
cfprVnicIPv4DnsDefGw = _CfprVnicIPv4DnsDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1, 5),
    _CfprVnicIPv4DnsDefGw_Type()
)
cfprVnicIPv4DnsDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsDefGw.setDescription("Cisco Firepower vnic:IPv4Dns:defGw managed object property")
_CfprVnicIPv4DnsPref_Type = CfprVnicIPv4DnsPref
_CfprVnicIPv4DnsPref_Object = MibTableColumn
cfprVnicIPv4DnsPref = _CfprVnicIPv4DnsPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1, 6),
    _CfprVnicIPv4DnsPref_Type()
)
cfprVnicIPv4DnsPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsPref.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsPref.setDescription("Cisco Firepower vnic:IPv4Dns:pref managed object property")
_CfprVnicIPv4DnsSubnet_Type = InetAddressIPv4
_CfprVnicIPv4DnsSubnet_Object = MibTableColumn
cfprVnicIPv4DnsSubnet = _CfprVnicIPv4DnsSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 22, 1, 7),
    _CfprVnicIPv4DnsSubnet_Type()
)
cfprVnicIPv4DnsSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4DnsSubnet.setDescription("Cisco Firepower vnic:IPv4Dns:subnet managed object property")
_CfprVnicIPv4IfTable_Object = MibTable
cfprVnicIPv4IfTable = _CfprVnicIPv4IfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23)
)
if mibBuilder.loadTexts:
    cfprVnicIPv4IfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfTable.setDescription("Cisco Firepower vnic:IPv4If managed object table")
_CfprVnicIPv4IfEntry_Object = MibTableRow
cfprVnicIPv4IfEntry = _CfprVnicIPv4IfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1)
)
cfprVnicIPv4IfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIPv4IfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIPv4IfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfEntry.setDescription("Entry for the cfprVnicIPv4IfTable table.")
_CfprVnicIPv4IfInstanceId_Type = CfprManagedObjectId
_CfprVnicIPv4IfInstanceId_Object = MibTableColumn
cfprVnicIPv4IfInstanceId = _CfprVnicIPv4IfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 1),
    _CfprVnicIPv4IfInstanceId_Type()
)
cfprVnicIPv4IfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIPv4IfDn_Type = CfprManagedObjectDn
_CfprVnicIPv4IfDn_Object = MibTableColumn
cfprVnicIPv4IfDn = _CfprVnicIPv4IfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 2),
    _CfprVnicIPv4IfDn_Type()
)
cfprVnicIPv4IfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfDn.setDescription("Cisco Firepower vnic:IPv4If:dn managed object property")
_CfprVnicIPv4IfRn_Type = SnmpAdminString
_CfprVnicIPv4IfRn_Object = MibTableColumn
cfprVnicIPv4IfRn = _CfprVnicIPv4IfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 3),
    _CfprVnicIPv4IfRn_Type()
)
cfprVnicIPv4IfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfRn.setDescription("Cisco Firepower vnic:IPv4If:rn managed object property")
_CfprVnicIPv4IfAddr_Type = InetAddressIPv4
_CfprVnicIPv4IfAddr_Object = MibTableColumn
cfprVnicIPv4IfAddr = _CfprVnicIPv4IfAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 4),
    _CfprVnicIPv4IfAddr_Type()
)
cfprVnicIPv4IfAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfAddr.setDescription("Cisco Firepower vnic:IPv4If:addr managed object property")
_CfprVnicIPv4IfConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicIPv4IfConfigQualifier_Object = MibTableColumn
cfprVnicIPv4IfConfigQualifier = _CfprVnicIPv4IfConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 5),
    _CfprVnicIPv4IfConfigQualifier_Type()
)
cfprVnicIPv4IfConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfConfigQualifier.setDescription("Cisco Firepower vnic:IPv4If:configQualifier managed object property")
_CfprVnicIPv4IfName_Type = SnmpAdminString
_CfprVnicIPv4IfName_Object = MibTableColumn
cfprVnicIPv4IfName = _CfprVnicIPv4IfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 6),
    _CfprVnicIPv4IfName_Type()
)
cfprVnicIPv4IfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfName.setDescription("Cisco Firepower vnic:IPv4If:name managed object property")
_CfprVnicIPv4IfOperState_Type = CfprVnicIfOperState
_CfprVnicIPv4IfOperState_Object = MibTableColumn
cfprVnicIPv4IfOperState = _CfprVnicIPv4IfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 7),
    _CfprVnicIPv4IfOperState_Type()
)
cfprVnicIPv4IfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOperState.setDescription("Cisco Firepower vnic:IPv4If:operState managed object property")
_CfprVnicIPv4IfOperVnetDn_Type = SnmpAdminString
_CfprVnicIPv4IfOperVnetDn_Object = MibTableColumn
cfprVnicIPv4IfOperVnetDn = _CfprVnicIPv4IfOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 8),
    _CfprVnicIPv4IfOperVnetDn_Type()
)
cfprVnicIPv4IfOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOperVnetDn.setDescription("Cisco Firepower vnic:IPv4If:operVnetDn managed object property")
_CfprVnicIPv4IfOperVnetName_Type = SnmpAdminString
_CfprVnicIPv4IfOperVnetName_Object = MibTableColumn
cfprVnicIPv4IfOperVnetName = _CfprVnicIPv4IfOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 9),
    _CfprVnicIPv4IfOperVnetName_Type()
)
cfprVnicIPv4IfOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOperVnetName.setDescription("Cisco Firepower vnic:IPv4If:operVnetName managed object property")
_CfprVnicIPv4IfOwner_Type = CfprVnicConnectionOwner
_CfprVnicIPv4IfOwner_Object = MibTableColumn
cfprVnicIPv4IfOwner = _CfprVnicIPv4IfOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 10),
    _CfprVnicIPv4IfOwner_Type()
)
cfprVnicIPv4IfOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfOwner.setDescription("Cisco Firepower vnic:IPv4If:owner managed object property")
_CfprVnicIPv4IfPubNwId_Type = Gauge32
_CfprVnicIPv4IfPubNwId_Object = MibTableColumn
cfprVnicIPv4IfPubNwId = _CfprVnicIPv4IfPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 11),
    _CfprVnicIPv4IfPubNwId_Type()
)
cfprVnicIPv4IfPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfPubNwId.setDescription("Cisco Firepower vnic:IPv4If:pubNwId managed object property")
_CfprVnicIPv4IfSharing_Type = CfprFabricVlanSharingType
_CfprVnicIPv4IfSharing_Object = MibTableColumn
cfprVnicIPv4IfSharing = _CfprVnicIPv4IfSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 12),
    _CfprVnicIPv4IfSharing_Type()
)
cfprVnicIPv4IfSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfSharing.setDescription("Cisco Firepower vnic:IPv4If:sharing managed object property")
_CfprVnicIPv4IfSwitchId_Type = CfprNetworkSwitchId
_CfprVnicIPv4IfSwitchId_Object = MibTableColumn
cfprVnicIPv4IfSwitchId = _CfprVnicIPv4IfSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 13),
    _CfprVnicIPv4IfSwitchId_Type()
)
cfprVnicIPv4IfSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfSwitchId.setDescription("Cisco Firepower vnic:IPv4If:switchId managed object property")
_CfprVnicIPv4IfType_Type = CfprVnicConnectionType
_CfprVnicIPv4IfType_Object = MibTableColumn
cfprVnicIPv4IfType = _CfprVnicIPv4IfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 14),
    _CfprVnicIPv4IfType_Type()
)
cfprVnicIPv4IfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfType.setDescription("Cisco Firepower vnic:IPv4If:type managed object property")
_CfprVnicIPv4IfVnet_Type = Gauge32
_CfprVnicIPv4IfVnet_Object = MibTableColumn
cfprVnicIPv4IfVnet = _CfprVnicIPv4IfVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 23, 1, 15),
    _CfprVnicIPv4IfVnet_Type()
)
cfprVnicIPv4IfVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IfVnet.setDescription("Cisco Firepower vnic:IPv4If:vnet managed object property")
_CfprVnicIPv4IscsiAddrTable_Object = MibTable
cfprVnicIPv4IscsiAddrTable = _CfprVnicIPv4IscsiAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24)
)
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrTable.setDescription("Cisco Firepower vnic:IPv4IscsiAddr managed object table")
_CfprVnicIPv4IscsiAddrEntry_Object = MibTableRow
cfprVnicIPv4IscsiAddrEntry = _CfprVnicIPv4IscsiAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1)
)
cfprVnicIPv4IscsiAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIPv4IscsiAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrEntry.setDescription("Entry for the cfprVnicIPv4IscsiAddrTable table.")
_CfprVnicIPv4IscsiAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIPv4IscsiAddrInstanceId_Object = MibTableColumn
cfprVnicIPv4IscsiAddrInstanceId = _CfprVnicIPv4IscsiAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 1),
    _CfprVnicIPv4IscsiAddrInstanceId_Type()
)
cfprVnicIPv4IscsiAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIPv4IscsiAddrDn_Type = CfprManagedObjectDn
_CfprVnicIPv4IscsiAddrDn_Object = MibTableColumn
cfprVnicIPv4IscsiAddrDn = _CfprVnicIPv4IscsiAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 2),
    _CfprVnicIPv4IscsiAddrDn_Type()
)
cfprVnicIPv4IscsiAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrDn.setDescription("Cisco Firepower vnic:IPv4IscsiAddr:dn managed object property")
_CfprVnicIPv4IscsiAddrRn_Type = SnmpAdminString
_CfprVnicIPv4IscsiAddrRn_Object = MibTableColumn
cfprVnicIPv4IscsiAddrRn = _CfprVnicIPv4IscsiAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 3),
    _CfprVnicIPv4IscsiAddrRn_Type()
)
cfprVnicIPv4IscsiAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrRn.setDescription("Cisco Firepower vnic:IPv4IscsiAddr:rn managed object property")
_CfprVnicIPv4IscsiAddrAddr_Type = InetAddressIPv4
_CfprVnicIPv4IscsiAddrAddr_Object = MibTableColumn
cfprVnicIPv4IscsiAddrAddr = _CfprVnicIPv4IscsiAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 4),
    _CfprVnicIPv4IscsiAddrAddr_Type()
)
cfprVnicIPv4IscsiAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrAddr.setDescription("Cisco Firepower vnic:IPv4IscsiAddr:addr managed object property")
_CfprVnicIPv4IscsiAddrDefGw_Type = InetAddressIPv4
_CfprVnicIPv4IscsiAddrDefGw_Object = MibTableColumn
cfprVnicIPv4IscsiAddrDefGw = _CfprVnicIPv4IscsiAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 5),
    _CfprVnicIPv4IscsiAddrDefGw_Type()
)
cfprVnicIPv4IscsiAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrDefGw.setDescription("Cisco Firepower vnic:IPv4IscsiAddr:defGw managed object property")
_CfprVnicIPv4IscsiAddrPrimDns_Type = InetAddressIPv4
_CfprVnicIPv4IscsiAddrPrimDns_Object = MibTableColumn
cfprVnicIPv4IscsiAddrPrimDns = _CfprVnicIPv4IscsiAddrPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 6),
    _CfprVnicIPv4IscsiAddrPrimDns_Type()
)
cfprVnicIPv4IscsiAddrPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrPrimDns.setDescription("Cisco Firepower vnic:IPv4IscsiAddr:primDns managed object property")
_CfprVnicIPv4IscsiAddrSecDns_Type = InetAddressIPv4
_CfprVnicIPv4IscsiAddrSecDns_Object = MibTableColumn
cfprVnicIPv4IscsiAddrSecDns = _CfprVnicIPv4IscsiAddrSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 7),
    _CfprVnicIPv4IscsiAddrSecDns_Type()
)
cfprVnicIPv4IscsiAddrSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrSecDns.setDescription("Cisco Firepower vnic:IPv4IscsiAddr:secDns managed object property")
_CfprVnicIPv4IscsiAddrSubnet_Type = InetAddressIPv4
_CfprVnicIPv4IscsiAddrSubnet_Object = MibTableColumn
cfprVnicIPv4IscsiAddrSubnet = _CfprVnicIPv4IscsiAddrSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 24, 1, 8),
    _CfprVnicIPv4IscsiAddrSubnet_Type()
)
cfprVnicIPv4IscsiAddrSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4IscsiAddrSubnet.setDescription("Cisco Firepower vnic:IPv4IscsiAddr:subnet managed object property")
_CfprVnicIPv4PooledIscsiAddrTable_Object = MibTable
cfprVnicIPv4PooledIscsiAddrTable = _CfprVnicIPv4PooledIscsiAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25)
)
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrTable.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr managed object table")
_CfprVnicIPv4PooledIscsiAddrEntry_Object = MibTableRow
cfprVnicIPv4PooledIscsiAddrEntry = _CfprVnicIPv4PooledIscsiAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1)
)
cfprVnicIPv4PooledIscsiAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIPv4PooledIscsiAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrEntry.setDescription("Entry for the cfprVnicIPv4PooledIscsiAddrTable table.")
_CfprVnicIPv4PooledIscsiAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIPv4PooledIscsiAddrInstanceId_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrInstanceId = _CfprVnicIPv4PooledIscsiAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 1),
    _CfprVnicIPv4PooledIscsiAddrInstanceId_Type()
)
cfprVnicIPv4PooledIscsiAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIPv4PooledIscsiAddrDn_Type = CfprManagedObjectDn
_CfprVnicIPv4PooledIscsiAddrDn_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrDn = _CfprVnicIPv4PooledIscsiAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 2),
    _CfprVnicIPv4PooledIscsiAddrDn_Type()
)
cfprVnicIPv4PooledIscsiAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrDn.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:dn managed object property")
_CfprVnicIPv4PooledIscsiAddrRn_Type = SnmpAdminString
_CfprVnicIPv4PooledIscsiAddrRn_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrRn = _CfprVnicIPv4PooledIscsiAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 3),
    _CfprVnicIPv4PooledIscsiAddrRn_Type()
)
cfprVnicIPv4PooledIscsiAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrRn.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:rn managed object property")
_CfprVnicIPv4PooledIscsiAddrAddr_Type = InetAddressIPv4
_CfprVnicIPv4PooledIscsiAddrAddr_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrAddr = _CfprVnicIPv4PooledIscsiAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 4),
    _CfprVnicIPv4PooledIscsiAddrAddr_Type()
)
cfprVnicIPv4PooledIscsiAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrAddr.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:addr managed object property")
_CfprVnicIPv4PooledIscsiAddrDefGw_Type = InetAddressIPv4
_CfprVnicIPv4PooledIscsiAddrDefGw_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrDefGw = _CfprVnicIPv4PooledIscsiAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 5),
    _CfprVnicIPv4PooledIscsiAddrDefGw_Type()
)
cfprVnicIPv4PooledIscsiAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrDefGw.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:defGw managed object property")
_CfprVnicIPv4PooledIscsiAddrIdentPoolName_Type = SnmpAdminString
_CfprVnicIPv4PooledIscsiAddrIdentPoolName_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrIdentPoolName = _CfprVnicIPv4PooledIscsiAddrIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 6),
    _CfprVnicIPv4PooledIscsiAddrIdentPoolName_Type()
)
cfprVnicIPv4PooledIscsiAddrIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrIdentPoolName.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:identPoolName managed object property")
_CfprVnicIPv4PooledIscsiAddrOperIdentPoolName_Type = SnmpAdminString
_CfprVnicIPv4PooledIscsiAddrOperIdentPoolName_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrOperIdentPoolName = _CfprVnicIPv4PooledIscsiAddrOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 7),
    _CfprVnicIPv4PooledIscsiAddrOperIdentPoolName_Type()
)
cfprVnicIPv4PooledIscsiAddrOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrOperIdentPoolName.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:operIdentPoolName managed object property")
_CfprVnicIPv4PooledIscsiAddrPrimDns_Type = InetAddressIPv4
_CfprVnicIPv4PooledIscsiAddrPrimDns_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrPrimDns = _CfprVnicIPv4PooledIscsiAddrPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 8),
    _CfprVnicIPv4PooledIscsiAddrPrimDns_Type()
)
cfprVnicIPv4PooledIscsiAddrPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrPrimDns.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:primDns managed object property")
_CfprVnicIPv4PooledIscsiAddrSecDns_Type = InetAddressIPv4
_CfprVnicIPv4PooledIscsiAddrSecDns_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrSecDns = _CfprVnicIPv4PooledIscsiAddrSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 9),
    _CfprVnicIPv4PooledIscsiAddrSecDns_Type()
)
cfprVnicIPv4PooledIscsiAddrSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrSecDns.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:secDns managed object property")
_CfprVnicIPv4PooledIscsiAddrSubnet_Type = InetAddressIPv4
_CfprVnicIPv4PooledIscsiAddrSubnet_Object = MibTableColumn
cfprVnicIPv4PooledIscsiAddrSubnet = _CfprVnicIPv4PooledIscsiAddrSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 25, 1, 10),
    _CfprVnicIPv4PooledIscsiAddrSubnet_Type()
)
cfprVnicIPv4PooledIscsiAddrSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4PooledIscsiAddrSubnet.setDescription("Cisco Firepower vnic:IPv4PooledIscsiAddr:subnet managed object property")
_CfprVnicIPv4StaticRouteTable_Object = MibTable
cfprVnicIPv4StaticRouteTable = _CfprVnicIPv4StaticRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26)
)
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteTable.setDescription("Cisco Firepower vnic:IPv4StaticRoute managed object table")
_CfprVnicIPv4StaticRouteEntry_Object = MibTableRow
cfprVnicIPv4StaticRouteEntry = _CfprVnicIPv4StaticRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1)
)
cfprVnicIPv4StaticRouteEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIPv4StaticRouteInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteEntry.setDescription("Entry for the cfprVnicIPv4StaticRouteTable table.")
_CfprVnicIPv4StaticRouteInstanceId_Type = CfprManagedObjectId
_CfprVnicIPv4StaticRouteInstanceId_Object = MibTableColumn
cfprVnicIPv4StaticRouteInstanceId = _CfprVnicIPv4StaticRouteInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 1),
    _CfprVnicIPv4StaticRouteInstanceId_Type()
)
cfprVnicIPv4StaticRouteInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIPv4StaticRouteDn_Type = CfprManagedObjectDn
_CfprVnicIPv4StaticRouteDn_Object = MibTableColumn
cfprVnicIPv4StaticRouteDn = _CfprVnicIPv4StaticRouteDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 2),
    _CfprVnicIPv4StaticRouteDn_Type()
)
cfprVnicIPv4StaticRouteDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteDn.setDescription("Cisco Firepower vnic:IPv4StaticRoute:dn managed object property")
_CfprVnicIPv4StaticRouteRn_Type = SnmpAdminString
_CfprVnicIPv4StaticRouteRn_Object = MibTableColumn
cfprVnicIPv4StaticRouteRn = _CfprVnicIPv4StaticRouteRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 3),
    _CfprVnicIPv4StaticRouteRn_Type()
)
cfprVnicIPv4StaticRouteRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteRn.setDescription("Cisco Firepower vnic:IPv4StaticRoute:rn managed object property")
_CfprVnicIPv4StaticRouteAddr_Type = InetAddressIPv4
_CfprVnicIPv4StaticRouteAddr_Object = MibTableColumn
cfprVnicIPv4StaticRouteAddr = _CfprVnicIPv4StaticRouteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 4),
    _CfprVnicIPv4StaticRouteAddr_Type()
)
cfprVnicIPv4StaticRouteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteAddr.setDescription("Cisco Firepower vnic:IPv4StaticRoute:addr managed object property")
_CfprVnicIPv4StaticRouteDefGw_Type = InetAddressIPv4
_CfprVnicIPv4StaticRouteDefGw_Object = MibTableColumn
cfprVnicIPv4StaticRouteDefGw = _CfprVnicIPv4StaticRouteDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 5),
    _CfprVnicIPv4StaticRouteDefGw_Type()
)
cfprVnicIPv4StaticRouteDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteDefGw.setDescription("Cisco Firepower vnic:IPv4StaticRoute:defGw managed object property")
_CfprVnicIPv4StaticRouteGwAddr_Type = InetAddressIPv4
_CfprVnicIPv4StaticRouteGwAddr_Object = MibTableColumn
cfprVnicIPv4StaticRouteGwAddr = _CfprVnicIPv4StaticRouteGwAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 6),
    _CfprVnicIPv4StaticRouteGwAddr_Type()
)
cfprVnicIPv4StaticRouteGwAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteGwAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteGwAddr.setDescription("Cisco Firepower vnic:IPv4StaticRoute:gwAddr managed object property")
_CfprVnicIPv4StaticRouteGwSubnet_Type = InetAddressIPv4
_CfprVnicIPv4StaticRouteGwSubnet_Object = MibTableColumn
cfprVnicIPv4StaticRouteGwSubnet = _CfprVnicIPv4StaticRouteGwSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 7),
    _CfprVnicIPv4StaticRouteGwSubnet_Type()
)
cfprVnicIPv4StaticRouteGwSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteGwSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteGwSubnet.setDescription("Cisco Firepower vnic:IPv4StaticRoute:gwSubnet managed object property")
_CfprVnicIPv4StaticRouteSubnet_Type = InetAddressIPv4
_CfprVnicIPv4StaticRouteSubnet_Object = MibTableColumn
cfprVnicIPv4StaticRouteSubnet = _CfprVnicIPv4StaticRouteSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 26, 1, 8),
    _CfprVnicIPv4StaticRouteSubnet_Type()
)
cfprVnicIPv4StaticRouteSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIPv4StaticRouteSubnet.setDescription("Cisco Firepower vnic:IPv4StaticRoute:subnet managed object property")
_CfprVnicIScsiTable_Object = MibTable
cfprVnicIScsiTable = _CfprVnicIScsiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27)
)
if mibBuilder.loadTexts:
    cfprVnicIScsiTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiTable.setDescription("Cisco Firepower vnic:IScsi managed object table")
_CfprVnicIScsiEntry_Object = MibTableRow
cfprVnicIScsiEntry = _CfprVnicIScsiEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1)
)
cfprVnicIScsiEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIScsiInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIScsiEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiEntry.setDescription("Entry for the cfprVnicIScsiTable table.")
_CfprVnicIScsiInstanceId_Type = CfprManagedObjectId
_CfprVnicIScsiInstanceId_Object = MibTableColumn
cfprVnicIScsiInstanceId = _CfprVnicIScsiInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 1),
    _CfprVnicIScsiInstanceId_Type()
)
cfprVnicIScsiInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIScsiInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIScsiDn_Type = CfprManagedObjectDn
_CfprVnicIScsiDn_Object = MibTableColumn
cfprVnicIScsiDn = _CfprVnicIScsiDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 2),
    _CfprVnicIScsiDn_Type()
)
cfprVnicIScsiDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiDn.setDescription("Cisco Firepower vnic:IScsi:dn managed object property")
_CfprVnicIScsiRn_Type = SnmpAdminString
_CfprVnicIScsiRn_Object = MibTableColumn
cfprVnicIScsiRn = _CfprVnicIScsiRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 3),
    _CfprVnicIScsiRn_Type()
)
cfprVnicIScsiRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiRn.setDescription("Cisco Firepower vnic:IScsi:rn managed object property")
_CfprVnicIScsiAdaptorProfileName_Type = SnmpAdminString
_CfprVnicIScsiAdaptorProfileName_Object = MibTableColumn
cfprVnicIScsiAdaptorProfileName = _CfprVnicIScsiAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 4),
    _CfprVnicIScsiAdaptorProfileName_Type()
)
cfprVnicIScsiAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAdaptorProfileName.setDescription("Cisco Firepower vnic:IScsi:adaptorProfileName managed object property")
_CfprVnicIScsiAddr_Type = MacAddress
_CfprVnicIScsiAddr_Object = MibTableColumn
cfprVnicIScsiAddr = _CfprVnicIScsiAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 5),
    _CfprVnicIScsiAddr_Type()
)
cfprVnicIScsiAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAddr.setDescription("Cisco Firepower vnic:IScsi:addr managed object property")
_CfprVnicIScsiAdminHostPort_Type = CfprFabricHostPortId
_CfprVnicIScsiAdminHostPort_Object = MibTableColumn
cfprVnicIScsiAdminHostPort = _CfprVnicIScsiAdminHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 6),
    _CfprVnicIScsiAdminHostPort_Type()
)
cfprVnicIScsiAdminHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAdminHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAdminHostPort.setDescription("Cisco Firepower vnic:IScsi:adminHostPort managed object property")
_CfprVnicIScsiAdminVcon_Type = SnmpAdminString
_CfprVnicIScsiAdminVcon_Object = MibTableColumn
cfprVnicIScsiAdminVcon = _CfprVnicIScsiAdminVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 7),
    _CfprVnicIScsiAdminVcon_Type()
)
cfprVnicIScsiAdminVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAdminVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAdminVcon.setDescription("Cisco Firepower vnic:IScsi:adminVcon managed object property")
_CfprVnicIScsiAppRole_Type = CfprVnicAppRole
_CfprVnicIScsiAppRole_Object = MibTableColumn
cfprVnicIScsiAppRole = _CfprVnicIScsiAppRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 8),
    _CfprVnicIScsiAppRole_Type()
)
cfprVnicIScsiAppRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAppRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAppRole.setDescription("Cisco Firepower vnic:IScsi:appRole managed object property")
_CfprVnicIScsiAuthProfileName_Type = SnmpAdminString
_CfprVnicIScsiAuthProfileName_Object = MibTableColumn
cfprVnicIScsiAuthProfileName = _CfprVnicIScsiAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 9),
    _CfprVnicIScsiAuthProfileName_Type()
)
cfprVnicIScsiAuthProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAuthProfileName.setDescription("Cisco Firepower vnic:IScsi:authProfileName managed object property")
_CfprVnicIScsiBootDev_Type = CfprVnicVnicBootDev
_CfprVnicIScsiBootDev_Object = MibTableColumn
cfprVnicIScsiBootDev = _CfprVnicIScsiBootDev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 10),
    _CfprVnicIScsiBootDev_Type()
)
cfprVnicIScsiBootDev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootDev.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootDev.setDescription("Cisco Firepower vnic:IScsi:bootDev managed object property")
_CfprVnicIScsiConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicIScsiConfigQualifier_Object = MibTableColumn
cfprVnicIScsiConfigQualifier = _CfprVnicIScsiConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 11),
    _CfprVnicIScsiConfigQualifier_Type()
)
cfprVnicIScsiConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiConfigQualifier.setDescription("Cisco Firepower vnic:IScsi:configQualifier managed object property")
_CfprVnicIScsiConfigState_Type = CfprLsConfigState
_CfprVnicIScsiConfigState_Object = MibTableColumn
cfprVnicIScsiConfigState = _CfprVnicIScsiConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 12),
    _CfprVnicIScsiConfigState_Type()
)
cfprVnicIScsiConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiConfigState.setDescription("Cisco Firepower vnic:IScsi:configState managed object property")
_CfprVnicIScsiEquipmentDn_Type = SnmpAdminString
_CfprVnicIScsiEquipmentDn_Object = MibTableColumn
cfprVnicIScsiEquipmentDn = _CfprVnicIScsiEquipmentDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 13),
    _CfprVnicIScsiEquipmentDn_Type()
)
cfprVnicIScsiEquipmentDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiEquipmentDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiEquipmentDn.setDescription("Cisco Firepower vnic:IScsi:equipmentDn managed object property")
_CfprVnicIScsiEthEpDn_Type = SnmpAdminString
_CfprVnicIScsiEthEpDn_Object = MibTableColumn
cfprVnicIScsiEthEpDn = _CfprVnicIScsiEthEpDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 14),
    _CfprVnicIScsiEthEpDn_Type()
)
cfprVnicIScsiEthEpDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiEthEpDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiEthEpDn.setDescription("Cisco Firepower vnic:IScsi:ethEpDn managed object property")
_CfprVnicIScsiExtIPState_Type = CfprVnicExternalMgmtIPMode
_CfprVnicIScsiExtIPState_Object = MibTableColumn
cfprVnicIScsiExtIPState = _CfprVnicIScsiExtIPState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 15),
    _CfprVnicIScsiExtIPState_Type()
)
cfprVnicIScsiExtIPState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiExtIPState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiExtIPState.setDescription("Cisco Firepower vnic:IScsi:extIPState managed object property")
_CfprVnicIScsiFltAggr_Type = Unsigned64
_CfprVnicIScsiFltAggr_Object = MibTableColumn
cfprVnicIScsiFltAggr = _CfprVnicIScsiFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 16),
    _CfprVnicIScsiFltAggr_Type()
)
cfprVnicIScsiFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiFltAggr.setDescription("Cisco Firepower vnic:IScsi:fltAggr managed object property")
_CfprVnicIScsiIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiIdentPoolName_Object = MibTableColumn
cfprVnicIScsiIdentPoolName = _CfprVnicIScsiIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 17),
    _CfprVnicIScsiIdentPoolName_Type()
)
cfprVnicIScsiIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiIdentPoolName.setDescription("Cisco Firepower vnic:IScsi:identPoolName managed object property")
_CfprVnicIScsiInitNameSuffix_Type = SnmpAdminString
_CfprVnicIScsiInitNameSuffix_Object = MibTableColumn
cfprVnicIScsiInitNameSuffix = _CfprVnicIScsiInitNameSuffix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 18),
    _CfprVnicIScsiInitNameSuffix_Type()
)
cfprVnicIScsiInitNameSuffix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiInitNameSuffix.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiInitNameSuffix.setDescription("Cisco Firepower vnic:IScsi:initNameSuffix managed object property")
_CfprVnicIScsiInitiatorName_Type = SnmpAdminString
_CfprVnicIScsiInitiatorName_Object = MibTableColumn
cfprVnicIScsiInitiatorName = _CfprVnicIScsiInitiatorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 19),
    _CfprVnicIScsiInitiatorName_Type()
)
cfprVnicIScsiInitiatorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiInitiatorName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiInitiatorName.setDescription("Cisco Firepower vnic:IScsi:initiatorName managed object property")
_CfprVnicIScsiInstType_Type = CfprVnicInstantiation
_CfprVnicIScsiInstType_Object = MibTableColumn
cfprVnicIScsiInstType = _CfprVnicIScsiInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 20),
    _CfprVnicIScsiInstType_Type()
)
cfprVnicIScsiInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiInstType.setDescription("Cisco Firepower vnic:IScsi:instType managed object property")
_CfprVnicIScsiIqnIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiIqnIdentPoolName_Object = MibTableColumn
cfprVnicIScsiIqnIdentPoolName = _CfprVnicIScsiIqnIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 21),
    _CfprVnicIScsiIqnIdentPoolName_Type()
)
cfprVnicIScsiIqnIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiIqnIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiIqnIdentPoolName.setDescription("Cisco Firepower vnic:IScsi:iqnIdentPoolName managed object property")
_CfprVnicIScsiName_Type = SnmpAdminString
_CfprVnicIScsiName_Object = MibTableColumn
cfprVnicIScsiName = _CfprVnicIScsiName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 22),
    _CfprVnicIScsiName_Type()
)
cfprVnicIScsiName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiName.setDescription("Cisco Firepower vnic:IScsi:name managed object property")
_CfprVnicIScsiNwTemplName_Type = SnmpAdminString
_CfprVnicIScsiNwTemplName_Object = MibTableColumn
cfprVnicIScsiNwTemplName = _CfprVnicIScsiNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 23),
    _CfprVnicIScsiNwTemplName_Type()
)
cfprVnicIScsiNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNwTemplName.setDescription("Cisco Firepower vnic:IScsi:nwTemplName managed object property")
_CfprVnicIScsiOperAdaptorProfileName_Type = SnmpAdminString
_CfprVnicIScsiOperAdaptorProfileName_Object = MibTableColumn
cfprVnicIScsiOperAdaptorProfileName = _CfprVnicIScsiOperAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 24),
    _CfprVnicIScsiOperAdaptorProfileName_Type()
)
cfprVnicIScsiOperAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperAdaptorProfileName.setDescription("Cisco Firepower vnic:IScsi:operAdaptorProfileName managed object property")
_CfprVnicIScsiOperAuthProfileName_Type = SnmpAdminString
_CfprVnicIScsiOperAuthProfileName_Object = MibTableColumn
cfprVnicIScsiOperAuthProfileName = _CfprVnicIScsiOperAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 25),
    _CfprVnicIScsiOperAuthProfileName_Type()
)
cfprVnicIScsiOperAuthProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperAuthProfileName.setDescription("Cisco Firepower vnic:IScsi:operAuthProfileName managed object property")
_CfprVnicIScsiOperHostPort_Type = CfprVnicVnicOperHostPort
_CfprVnicIScsiOperHostPort_Object = MibTableColumn
cfprVnicIScsiOperHostPort = _CfprVnicIScsiOperHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 26),
    _CfprVnicIScsiOperHostPort_Type()
)
cfprVnicIScsiOperHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperHostPort.setDescription("Cisco Firepower vnic:IScsi:operHostPort managed object property")
_CfprVnicIScsiOperIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiOperIdentPoolName_Object = MibTableColumn
cfprVnicIScsiOperIdentPoolName = _CfprVnicIScsiOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 27),
    _CfprVnicIScsiOperIdentPoolName_Type()
)
cfprVnicIScsiOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperIdentPoolName.setDescription("Cisco Firepower vnic:IScsi:operIdentPoolName managed object property")
_CfprVnicIScsiOperIqnIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiOperIqnIdentPoolName_Object = MibTableColumn
cfprVnicIScsiOperIqnIdentPoolName = _CfprVnicIScsiOperIqnIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 28),
    _CfprVnicIScsiOperIqnIdentPoolName_Type()
)
cfprVnicIScsiOperIqnIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperIqnIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperIqnIdentPoolName.setDescription("Cisco Firepower vnic:IScsi:operIqnIdentPoolName managed object property")
_CfprVnicIScsiOperOrder_Type = Gauge32
_CfprVnicIScsiOperOrder_Object = MibTableColumn
cfprVnicIScsiOperOrder = _CfprVnicIScsiOperOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 29),
    _CfprVnicIScsiOperOrder_Type()
)
cfprVnicIScsiOperOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperOrder.setDescription("Cisco Firepower vnic:IScsi:operOrder managed object property")
_CfprVnicIScsiOperSpeed_Type = Gauge32
_CfprVnicIScsiOperSpeed_Object = MibTableColumn
cfprVnicIScsiOperSpeed = _CfprVnicIScsiOperSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 30),
    _CfprVnicIScsiOperSpeed_Type()
)
cfprVnicIScsiOperSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperSpeed.setDescription("Cisco Firepower vnic:IScsi:operSpeed managed object property")
_CfprVnicIScsiOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicIScsiOperStatsPolicyName_Object = MibTableColumn
cfprVnicIScsiOperStatsPolicyName = _CfprVnicIScsiOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 31),
    _CfprVnicIScsiOperStatsPolicyName_Type()
)
cfprVnicIScsiOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperStatsPolicyName.setDescription("Cisco Firepower vnic:IScsi:operStatsPolicyName managed object property")
_CfprVnicIScsiOperVcon_Type = SnmpAdminString
_CfprVnicIScsiOperVcon_Object = MibTableColumn
cfprVnicIScsiOperVcon = _CfprVnicIScsiOperVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 32),
    _CfprVnicIScsiOperVcon_Type()
)
cfprVnicIScsiOperVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOperVcon.setDescription("Cisco Firepower vnic:IScsi:operVcon managed object property")
_CfprVnicIScsiOrder_Type = Gauge32
_CfprVnicIScsiOrder_Object = MibTableColumn
cfprVnicIScsiOrder = _CfprVnicIScsiOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 33),
    _CfprVnicIScsiOrder_Type()
)
cfprVnicIScsiOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOrder.setDescription("Cisco Firepower vnic:IScsi:order managed object property")
_CfprVnicIScsiOwner_Type = CfprVnicConnectionOwner
_CfprVnicIScsiOwner_Object = MibTableColumn
cfprVnicIScsiOwner = _CfprVnicIScsiOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 34),
    _CfprVnicIScsiOwner_Type()
)
cfprVnicIScsiOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiOwner.setDescription("Cisco Firepower vnic:IScsi:owner managed object property")
_CfprVnicIScsiPinToGroupName_Type = SnmpAdminString
_CfprVnicIScsiPinToGroupName_Object = MibTableColumn
cfprVnicIScsiPinToGroupName = _CfprVnicIScsiPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 35),
    _CfprVnicIScsiPinToGroupName_Type()
)
cfprVnicIScsiPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiPinToGroupName.setDescription("Cisco Firepower vnic:IScsi:pinToGroupName managed object property")
_CfprVnicIScsiQosPolicyName_Type = SnmpAdminString
_CfprVnicIScsiQosPolicyName_Object = MibTableColumn
cfprVnicIScsiQosPolicyName = _CfprVnicIScsiQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 36),
    _CfprVnicIScsiQosPolicyName_Type()
)
cfprVnicIScsiQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiQosPolicyName.setDescription("Cisco Firepower vnic:IScsi:qosPolicyName managed object property")
_CfprVnicIScsiStatsPolicyName_Type = SnmpAdminString
_CfprVnicIScsiStatsPolicyName_Object = MibTableColumn
cfprVnicIScsiStatsPolicyName = _CfprVnicIScsiStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 37),
    _CfprVnicIScsiStatsPolicyName_Type()
)
cfprVnicIScsiStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStatsPolicyName.setDescription("Cisco Firepower vnic:IScsi:statsPolicyName managed object property")
_CfprVnicIScsiSwitchId_Type = CfprNetworkSwitchId
_CfprVnicIScsiSwitchId_Object = MibTableColumn
cfprVnicIScsiSwitchId = _CfprVnicIScsiSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 38),
    _CfprVnicIScsiSwitchId_Type()
)
cfprVnicIScsiSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiSwitchId.setDescription("Cisco Firepower vnic:IScsi:switchId managed object property")
_CfprVnicIScsiType_Type = CfprVnicConnectionType
_CfprVnicIScsiType_Object = MibTableColumn
cfprVnicIScsiType = _CfprVnicIScsiType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 39),
    _CfprVnicIScsiType_Type()
)
cfprVnicIScsiType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiType.setDescription("Cisco Firepower vnic:IScsi:type managed object property")
_CfprVnicIScsiVnicDefType_Type = CfprVnicIScsiIfDefType
_CfprVnicIScsiVnicDefType_Object = MibTableColumn
cfprVnicIScsiVnicDefType = _CfprVnicIScsiVnicDefType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 40),
    _CfprVnicIScsiVnicDefType_Type()
)
cfprVnicIScsiVnicDefType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiVnicDefType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiVnicDefType.setDescription("Cisco Firepower vnic:IScsi:vnicDefType managed object property")
_CfprVnicIScsiVnicName_Type = SnmpAdminString
_CfprVnicIScsiVnicName_Object = MibTableColumn
cfprVnicIScsiVnicName = _CfprVnicIScsiVnicName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 27, 1, 41),
    _CfprVnicIScsiVnicName_Type()
)
cfprVnicIScsiVnicName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiVnicName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiVnicName.setDescription("Cisco Firepower vnic:IScsi:vnicName managed object property")
_CfprVnicIScsiAutoTargetIfTable_Object = MibTable
cfprVnicIScsiAutoTargetIfTable = _CfprVnicIScsiAutoTargetIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 28)
)
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfTable.setDescription("Cisco Firepower vnic:IScsiAutoTargetIf managed object table")
_CfprVnicIScsiAutoTargetIfEntry_Object = MibTableRow
cfprVnicIScsiAutoTargetIfEntry = _CfprVnicIScsiAutoTargetIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 28, 1)
)
cfprVnicIScsiAutoTargetIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIScsiAutoTargetIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfEntry.setDescription("Entry for the cfprVnicIScsiAutoTargetIfTable table.")
_CfprVnicIScsiAutoTargetIfInstanceId_Type = CfprManagedObjectId
_CfprVnicIScsiAutoTargetIfInstanceId_Object = MibTableColumn
cfprVnicIScsiAutoTargetIfInstanceId = _CfprVnicIScsiAutoTargetIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 28, 1, 1),
    _CfprVnicIScsiAutoTargetIfInstanceId_Type()
)
cfprVnicIScsiAutoTargetIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIScsiAutoTargetIfDn_Type = CfprManagedObjectDn
_CfprVnicIScsiAutoTargetIfDn_Object = MibTableColumn
cfprVnicIScsiAutoTargetIfDn = _CfprVnicIScsiAutoTargetIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 28, 1, 2),
    _CfprVnicIScsiAutoTargetIfDn_Type()
)
cfprVnicIScsiAutoTargetIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfDn.setDescription("Cisco Firepower vnic:IScsiAutoTargetIf:dn managed object property")
_CfprVnicIScsiAutoTargetIfRn_Type = SnmpAdminString
_CfprVnicIScsiAutoTargetIfRn_Object = MibTableColumn
cfprVnicIScsiAutoTargetIfRn = _CfprVnicIScsiAutoTargetIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 28, 1, 3),
    _CfprVnicIScsiAutoTargetIfRn_Type()
)
cfprVnicIScsiAutoTargetIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfRn.setDescription("Cisco Firepower vnic:IScsiAutoTargetIf:rn managed object property")
_CfprVnicIScsiAutoTargetIfDhcpVendorId_Type = SnmpAdminString
_CfprVnicIScsiAutoTargetIfDhcpVendorId_Object = MibTableColumn
cfprVnicIScsiAutoTargetIfDhcpVendorId = _CfprVnicIScsiAutoTargetIfDhcpVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 28, 1, 4),
    _CfprVnicIScsiAutoTargetIfDhcpVendorId_Type()
)
cfprVnicIScsiAutoTargetIfDhcpVendorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfDhcpVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiAutoTargetIfDhcpVendorId.setDescription("Cisco Firepower vnic:IScsiAutoTargetIf:dhcpVendorId managed object property")
_CfprVnicIScsiBootParamsTable_Object = MibTable
cfprVnicIScsiBootParamsTable = _CfprVnicIScsiBootParamsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29)
)
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsTable.setDescription("Cisco Firepower vnic:IScsiBootParams managed object table")
_CfprVnicIScsiBootParamsEntry_Object = MibTableRow
cfprVnicIScsiBootParamsEntry = _CfprVnicIScsiBootParamsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1)
)
cfprVnicIScsiBootParamsEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIScsiBootParamsInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsEntry.setDescription("Entry for the cfprVnicIScsiBootParamsTable table.")
_CfprVnicIScsiBootParamsInstanceId_Type = CfprManagedObjectId
_CfprVnicIScsiBootParamsInstanceId_Object = MibTableColumn
cfprVnicIScsiBootParamsInstanceId = _CfprVnicIScsiBootParamsInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 1),
    _CfprVnicIScsiBootParamsInstanceId_Type()
)
cfprVnicIScsiBootParamsInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIScsiBootParamsDn_Type = CfprManagedObjectDn
_CfprVnicIScsiBootParamsDn_Object = MibTableColumn
cfprVnicIScsiBootParamsDn = _CfprVnicIScsiBootParamsDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 2),
    _CfprVnicIScsiBootParamsDn_Type()
)
cfprVnicIScsiBootParamsDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsDn.setDescription("Cisco Firepower vnic:IScsiBootParams:dn managed object property")
_CfprVnicIScsiBootParamsRn_Type = SnmpAdminString
_CfprVnicIScsiBootParamsRn_Object = MibTableColumn
cfprVnicIScsiBootParamsRn = _CfprVnicIScsiBootParamsRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 3),
    _CfprVnicIScsiBootParamsRn_Type()
)
cfprVnicIScsiBootParamsRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsRn.setDescription("Cisco Firepower vnic:IScsiBootParams:rn managed object property")
_CfprVnicIScsiBootParamsDescr_Type = SnmpAdminString
_CfprVnicIScsiBootParamsDescr_Object = MibTableColumn
cfprVnicIScsiBootParamsDescr = _CfprVnicIScsiBootParamsDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 4),
    _CfprVnicIScsiBootParamsDescr_Type()
)
cfprVnicIScsiBootParamsDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsDescr.setDescription("Cisco Firepower vnic:IScsiBootParams:descr managed object property")
_CfprVnicIScsiBootParamsIntId_Type = SnmpAdminString
_CfprVnicIScsiBootParamsIntId_Object = MibTableColumn
cfprVnicIScsiBootParamsIntId = _CfprVnicIScsiBootParamsIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 5),
    _CfprVnicIScsiBootParamsIntId_Type()
)
cfprVnicIScsiBootParamsIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsIntId.setDescription("Cisco Firepower vnic:IScsiBootParams:intId managed object property")
_CfprVnicIScsiBootParamsName_Type = SnmpAdminString
_CfprVnicIScsiBootParamsName_Object = MibTableColumn
cfprVnicIScsiBootParamsName = _CfprVnicIScsiBootParamsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 6),
    _CfprVnicIScsiBootParamsName_Type()
)
cfprVnicIScsiBootParamsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsName.setDescription("Cisco Firepower vnic:IScsiBootParams:name managed object property")
_CfprVnicIScsiBootParamsPolicyLevel_Type = Gauge32
_CfprVnicIScsiBootParamsPolicyLevel_Object = MibTableColumn
cfprVnicIScsiBootParamsPolicyLevel = _CfprVnicIScsiBootParamsPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 7),
    _CfprVnicIScsiBootParamsPolicyLevel_Type()
)
cfprVnicIScsiBootParamsPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsPolicyLevel.setDescription("Cisco Firepower vnic:IScsiBootParams:policyLevel managed object property")
_CfprVnicIScsiBootParamsPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicIScsiBootParamsPolicyOwner_Object = MibTableColumn
cfprVnicIScsiBootParamsPolicyOwner = _CfprVnicIScsiBootParamsPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 29, 1, 8),
    _CfprVnicIScsiBootParamsPolicyOwner_Type()
)
cfprVnicIScsiBootParamsPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootParamsPolicyOwner.setDescription("Cisco Firepower vnic:IScsiBootParams:policyOwner managed object property")
_CfprVnicIScsiBootVnicTable_Object = MibTable
cfprVnicIScsiBootVnicTable = _CfprVnicIScsiBootVnicTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30)
)
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicTable.setDescription("Cisco Firepower vnic:IScsiBootVnic managed object table")
_CfprVnicIScsiBootVnicEntry_Object = MibTableRow
cfprVnicIScsiBootVnicEntry = _CfprVnicIScsiBootVnicEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1)
)
cfprVnicIScsiBootVnicEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIScsiBootVnicInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicEntry.setDescription("Entry for the cfprVnicIScsiBootVnicTable table.")
_CfprVnicIScsiBootVnicInstanceId_Type = CfprManagedObjectId
_CfprVnicIScsiBootVnicInstanceId_Object = MibTableColumn
cfprVnicIScsiBootVnicInstanceId = _CfprVnicIScsiBootVnicInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 1),
    _CfprVnicIScsiBootVnicInstanceId_Type()
)
cfprVnicIScsiBootVnicInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIScsiBootVnicDn_Type = CfprManagedObjectDn
_CfprVnicIScsiBootVnicDn_Object = MibTableColumn
cfprVnicIScsiBootVnicDn = _CfprVnicIScsiBootVnicDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 2),
    _CfprVnicIScsiBootVnicDn_Type()
)
cfprVnicIScsiBootVnicDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicDn.setDescription("Cisco Firepower vnic:IScsiBootVnic:dn managed object property")
_CfprVnicIScsiBootVnicRn_Type = SnmpAdminString
_CfprVnicIScsiBootVnicRn_Object = MibTableColumn
cfprVnicIScsiBootVnicRn = _CfprVnicIScsiBootVnicRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 3),
    _CfprVnicIScsiBootVnicRn_Type()
)
cfprVnicIScsiBootVnicRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicRn.setDescription("Cisco Firepower vnic:IScsiBootVnic:rn managed object property")
_CfprVnicIScsiBootVnicAuthProfileName_Type = SnmpAdminString
_CfprVnicIScsiBootVnicAuthProfileName_Object = MibTableColumn
cfprVnicIScsiBootVnicAuthProfileName = _CfprVnicIScsiBootVnicAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 4),
    _CfprVnicIScsiBootVnicAuthProfileName_Type()
)
cfprVnicIScsiBootVnicAuthProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicAuthProfileName.setDescription("Cisco Firepower vnic:IScsiBootVnic:authProfileName managed object property")
_CfprVnicIScsiBootVnicDescr_Type = SnmpAdminString
_CfprVnicIScsiBootVnicDescr_Object = MibTableColumn
cfprVnicIScsiBootVnicDescr = _CfprVnicIScsiBootVnicDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 5),
    _CfprVnicIScsiBootVnicDescr_Type()
)
cfprVnicIScsiBootVnicDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicDescr.setDescription("Cisco Firepower vnic:IScsiBootVnic:descr managed object property")
_CfprVnicIScsiBootVnicInitiatorName_Type = SnmpAdminString
_CfprVnicIScsiBootVnicInitiatorName_Object = MibTableColumn
cfprVnicIScsiBootVnicInitiatorName = _CfprVnicIScsiBootVnicInitiatorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 6),
    _CfprVnicIScsiBootVnicInitiatorName_Type()
)
cfprVnicIScsiBootVnicInitiatorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicInitiatorName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicInitiatorName.setDescription("Cisco Firepower vnic:IScsiBootVnic:initiatorName managed object property")
_CfprVnicIScsiBootVnicIntId_Type = SnmpAdminString
_CfprVnicIScsiBootVnicIntId_Object = MibTableColumn
cfprVnicIScsiBootVnicIntId = _CfprVnicIScsiBootVnicIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 7),
    _CfprVnicIScsiBootVnicIntId_Type()
)
cfprVnicIScsiBootVnicIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicIntId.setDescription("Cisco Firepower vnic:IScsiBootVnic:intId managed object property")
_CfprVnicIScsiBootVnicIqnIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiBootVnicIqnIdentPoolName_Object = MibTableColumn
cfprVnicIScsiBootVnicIqnIdentPoolName = _CfprVnicIScsiBootVnicIqnIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 8),
    _CfprVnicIScsiBootVnicIqnIdentPoolName_Type()
)
cfprVnicIScsiBootVnicIqnIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicIqnIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicIqnIdentPoolName.setDescription("Cisco Firepower vnic:IScsiBootVnic:iqnIdentPoolName managed object property")
_CfprVnicIScsiBootVnicName_Type = SnmpAdminString
_CfprVnicIScsiBootVnicName_Object = MibTableColumn
cfprVnicIScsiBootVnicName = _CfprVnicIScsiBootVnicName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 9),
    _CfprVnicIScsiBootVnicName_Type()
)
cfprVnicIScsiBootVnicName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicName.setDescription("Cisco Firepower vnic:IScsiBootVnic:name managed object property")
_CfprVnicIScsiBootVnicOperAuthProfileName_Type = SnmpAdminString
_CfprVnicIScsiBootVnicOperAuthProfileName_Object = MibTableColumn
cfprVnicIScsiBootVnicOperAuthProfileName = _CfprVnicIScsiBootVnicOperAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 10),
    _CfprVnicIScsiBootVnicOperAuthProfileName_Type()
)
cfprVnicIScsiBootVnicOperAuthProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicOperAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicOperAuthProfileName.setDescription("Cisco Firepower vnic:IScsiBootVnic:operAuthProfileName managed object property")
_CfprVnicIScsiBootVnicOperIqnIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiBootVnicOperIqnIdentPoolName_Object = MibTableColumn
cfprVnicIScsiBootVnicOperIqnIdentPoolName = _CfprVnicIScsiBootVnicOperIqnIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 11),
    _CfprVnicIScsiBootVnicOperIqnIdentPoolName_Type()
)
cfprVnicIScsiBootVnicOperIqnIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicOperIqnIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicOperIqnIdentPoolName.setDescription("Cisco Firepower vnic:IScsiBootVnic:operIqnIdentPoolName managed object property")
_CfprVnicIScsiBootVnicPolicyLevel_Type = Gauge32
_CfprVnicIScsiBootVnicPolicyLevel_Object = MibTableColumn
cfprVnicIScsiBootVnicPolicyLevel = _CfprVnicIScsiBootVnicPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 12),
    _CfprVnicIScsiBootVnicPolicyLevel_Type()
)
cfprVnicIScsiBootVnicPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicPolicyLevel.setDescription("Cisco Firepower vnic:IScsiBootVnic:policyLevel managed object property")
_CfprVnicIScsiBootVnicPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicIScsiBootVnicPolicyOwner_Object = MibTableColumn
cfprVnicIScsiBootVnicPolicyOwner = _CfprVnicIScsiBootVnicPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 30, 1, 13),
    _CfprVnicIScsiBootVnicPolicyOwner_Type()
)
cfprVnicIScsiBootVnicPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiBootVnicPolicyOwner.setDescription("Cisco Firepower vnic:IScsiBootVnic:policyOwner managed object property")
_CfprVnicIScsiLCPTable_Object = MibTable
cfprVnicIScsiLCPTable = _CfprVnicIScsiLCPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31)
)
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPTable.setDescription("Cisco Firepower vnic:IScsiLCP managed object table")
_CfprVnicIScsiLCPEntry_Object = MibTableRow
cfprVnicIScsiLCPEntry = _CfprVnicIScsiLCPEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1)
)
cfprVnicIScsiLCPEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIScsiLCPInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPEntry.setDescription("Entry for the cfprVnicIScsiLCPTable table.")
_CfprVnicIScsiLCPInstanceId_Type = CfprManagedObjectId
_CfprVnicIScsiLCPInstanceId_Object = MibTableColumn
cfprVnicIScsiLCPInstanceId = _CfprVnicIScsiLCPInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 1),
    _CfprVnicIScsiLCPInstanceId_Type()
)
cfprVnicIScsiLCPInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIScsiLCPDn_Type = CfprManagedObjectDn
_CfprVnicIScsiLCPDn_Object = MibTableColumn
cfprVnicIScsiLCPDn = _CfprVnicIScsiLCPDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 2),
    _CfprVnicIScsiLCPDn_Type()
)
cfprVnicIScsiLCPDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPDn.setDescription("Cisco Firepower vnic:IScsiLCP:dn managed object property")
_CfprVnicIScsiLCPRn_Type = SnmpAdminString
_CfprVnicIScsiLCPRn_Object = MibTableColumn
cfprVnicIScsiLCPRn = _CfprVnicIScsiLCPRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 3),
    _CfprVnicIScsiLCPRn_Type()
)
cfprVnicIScsiLCPRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPRn.setDescription("Cisco Firepower vnic:IScsiLCP:rn managed object property")
_CfprVnicIScsiLCPAdaptorProfileName_Type = SnmpAdminString
_CfprVnicIScsiLCPAdaptorProfileName_Object = MibTableColumn
cfprVnicIScsiLCPAdaptorProfileName = _CfprVnicIScsiLCPAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 4),
    _CfprVnicIScsiLCPAdaptorProfileName_Type()
)
cfprVnicIScsiLCPAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAdaptorProfileName.setDescription("Cisco Firepower vnic:IScsiLCP:adaptorProfileName managed object property")
_CfprVnicIScsiLCPAddr_Type = MacAddress
_CfprVnicIScsiLCPAddr_Object = MibTableColumn
cfprVnicIScsiLCPAddr = _CfprVnicIScsiLCPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 5),
    _CfprVnicIScsiLCPAddr_Type()
)
cfprVnicIScsiLCPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAddr.setDescription("Cisco Firepower vnic:IScsiLCP:addr managed object property")
_CfprVnicIScsiLCPAdminHostPort_Type = CfprFabricHostPortId
_CfprVnicIScsiLCPAdminHostPort_Object = MibTableColumn
cfprVnicIScsiLCPAdminHostPort = _CfprVnicIScsiLCPAdminHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 6),
    _CfprVnicIScsiLCPAdminHostPort_Type()
)
cfprVnicIScsiLCPAdminHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAdminHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAdminHostPort.setDescription("Cisco Firepower vnic:IScsiLCP:adminHostPort managed object property")
_CfprVnicIScsiLCPAdminVcon_Type = SnmpAdminString
_CfprVnicIScsiLCPAdminVcon_Object = MibTableColumn
cfprVnicIScsiLCPAdminVcon = _CfprVnicIScsiLCPAdminVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 7),
    _CfprVnicIScsiLCPAdminVcon_Type()
)
cfprVnicIScsiLCPAdminVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAdminVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAdminVcon.setDescription("Cisco Firepower vnic:IScsiLCP:adminVcon managed object property")
_CfprVnicIScsiLCPAppRole_Type = CfprVnicAppRole
_CfprVnicIScsiLCPAppRole_Object = MibTableColumn
cfprVnicIScsiLCPAppRole = _CfprVnicIScsiLCPAppRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 8),
    _CfprVnicIScsiLCPAppRole_Type()
)
cfprVnicIScsiLCPAppRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAppRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPAppRole.setDescription("Cisco Firepower vnic:IScsiLCP:appRole managed object property")
_CfprVnicIScsiLCPBootDev_Type = CfprVnicVnicBootDev
_CfprVnicIScsiLCPBootDev_Object = MibTableColumn
cfprVnicIScsiLCPBootDev = _CfprVnicIScsiLCPBootDev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 9),
    _CfprVnicIScsiLCPBootDev_Type()
)
cfprVnicIScsiLCPBootDev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPBootDev.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPBootDev.setDescription("Cisco Firepower vnic:IScsiLCP:bootDev managed object property")
_CfprVnicIScsiLCPConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicIScsiLCPConfigQualifier_Object = MibTableColumn
cfprVnicIScsiLCPConfigQualifier = _CfprVnicIScsiLCPConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 10),
    _CfprVnicIScsiLCPConfigQualifier_Type()
)
cfprVnicIScsiLCPConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPConfigQualifier.setDescription("Cisco Firepower vnic:IScsiLCP:configQualifier managed object property")
_CfprVnicIScsiLCPConfigState_Type = CfprLsConfigState
_CfprVnicIScsiLCPConfigState_Object = MibTableColumn
cfprVnicIScsiLCPConfigState = _CfprVnicIScsiLCPConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 11),
    _CfprVnicIScsiLCPConfigState_Type()
)
cfprVnicIScsiLCPConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPConfigState.setDescription("Cisco Firepower vnic:IScsiLCP:configState managed object property")
_CfprVnicIScsiLCPEquipmentDn_Type = SnmpAdminString
_CfprVnicIScsiLCPEquipmentDn_Object = MibTableColumn
cfprVnicIScsiLCPEquipmentDn = _CfprVnicIScsiLCPEquipmentDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 12),
    _CfprVnicIScsiLCPEquipmentDn_Type()
)
cfprVnicIScsiLCPEquipmentDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPEquipmentDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPEquipmentDn.setDescription("Cisco Firepower vnic:IScsiLCP:equipmentDn managed object property")
_CfprVnicIScsiLCPFltAggr_Type = Unsigned64
_CfprVnicIScsiLCPFltAggr_Object = MibTableColumn
cfprVnicIScsiLCPFltAggr = _CfprVnicIScsiLCPFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 13),
    _CfprVnicIScsiLCPFltAggr_Type()
)
cfprVnicIScsiLCPFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPFltAggr.setDescription("Cisco Firepower vnic:IScsiLCP:fltAggr managed object property")
_CfprVnicIScsiLCPIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiLCPIdentPoolName_Object = MibTableColumn
cfprVnicIScsiLCPIdentPoolName = _CfprVnicIScsiLCPIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 14),
    _CfprVnicIScsiLCPIdentPoolName_Type()
)
cfprVnicIScsiLCPIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPIdentPoolName.setDescription("Cisco Firepower vnic:IScsiLCP:identPoolName managed object property")
_CfprVnicIScsiLCPInstType_Type = CfprVnicInstantiation
_CfprVnicIScsiLCPInstType_Object = MibTableColumn
cfprVnicIScsiLCPInstType = _CfprVnicIScsiLCPInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 15),
    _CfprVnicIScsiLCPInstType_Type()
)
cfprVnicIScsiLCPInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPInstType.setDescription("Cisco Firepower vnic:IScsiLCP:instType managed object property")
_CfprVnicIScsiLCPName_Type = SnmpAdminString
_CfprVnicIScsiLCPName_Object = MibTableColumn
cfprVnicIScsiLCPName = _CfprVnicIScsiLCPName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 16),
    _CfprVnicIScsiLCPName_Type()
)
cfprVnicIScsiLCPName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPName.setDescription("Cisco Firepower vnic:IScsiLCP:name managed object property")
_CfprVnicIScsiLCPNwTemplName_Type = SnmpAdminString
_CfprVnicIScsiLCPNwTemplName_Object = MibTableColumn
cfprVnicIScsiLCPNwTemplName = _CfprVnicIScsiLCPNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 17),
    _CfprVnicIScsiLCPNwTemplName_Type()
)
cfprVnicIScsiLCPNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPNwTemplName.setDescription("Cisco Firepower vnic:IScsiLCP:nwTemplName managed object property")
_CfprVnicIScsiLCPOperAdaptorProfileName_Type = SnmpAdminString
_CfprVnicIScsiLCPOperAdaptorProfileName_Object = MibTableColumn
cfprVnicIScsiLCPOperAdaptorProfileName = _CfprVnicIScsiLCPOperAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 18),
    _CfprVnicIScsiLCPOperAdaptorProfileName_Type()
)
cfprVnicIScsiLCPOperAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperAdaptorProfileName.setDescription("Cisco Firepower vnic:IScsiLCP:operAdaptorProfileName managed object property")
_CfprVnicIScsiLCPOperHostPort_Type = CfprVnicVnicOperHostPort
_CfprVnicIScsiLCPOperHostPort_Object = MibTableColumn
cfprVnicIScsiLCPOperHostPort = _CfprVnicIScsiLCPOperHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 19),
    _CfprVnicIScsiLCPOperHostPort_Type()
)
cfprVnicIScsiLCPOperHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperHostPort.setDescription("Cisco Firepower vnic:IScsiLCP:operHostPort managed object property")
_CfprVnicIScsiLCPOperIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiLCPOperIdentPoolName_Object = MibTableColumn
cfprVnicIScsiLCPOperIdentPoolName = _CfprVnicIScsiLCPOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 20),
    _CfprVnicIScsiLCPOperIdentPoolName_Type()
)
cfprVnicIScsiLCPOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperIdentPoolName.setDescription("Cisco Firepower vnic:IScsiLCP:operIdentPoolName managed object property")
_CfprVnicIScsiLCPOperOrder_Type = Gauge32
_CfprVnicIScsiLCPOperOrder_Object = MibTableColumn
cfprVnicIScsiLCPOperOrder = _CfprVnicIScsiLCPOperOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 21),
    _CfprVnicIScsiLCPOperOrder_Type()
)
cfprVnicIScsiLCPOperOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperOrder.setDescription("Cisco Firepower vnic:IScsiLCP:operOrder managed object property")
_CfprVnicIScsiLCPOperSpeed_Type = Gauge32
_CfprVnicIScsiLCPOperSpeed_Object = MibTableColumn
cfprVnicIScsiLCPOperSpeed = _CfprVnicIScsiLCPOperSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 22),
    _CfprVnicIScsiLCPOperSpeed_Type()
)
cfprVnicIScsiLCPOperSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperSpeed.setDescription("Cisco Firepower vnic:IScsiLCP:operSpeed managed object property")
_CfprVnicIScsiLCPOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicIScsiLCPOperStatsPolicyName_Object = MibTableColumn
cfprVnicIScsiLCPOperStatsPolicyName = _CfprVnicIScsiLCPOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 23),
    _CfprVnicIScsiLCPOperStatsPolicyName_Type()
)
cfprVnicIScsiLCPOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperStatsPolicyName.setDescription("Cisco Firepower vnic:IScsiLCP:operStatsPolicyName managed object property")
_CfprVnicIScsiLCPOperVcon_Type = SnmpAdminString
_CfprVnicIScsiLCPOperVcon_Object = MibTableColumn
cfprVnicIScsiLCPOperVcon = _CfprVnicIScsiLCPOperVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 24),
    _CfprVnicIScsiLCPOperVcon_Type()
)
cfprVnicIScsiLCPOperVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOperVcon.setDescription("Cisco Firepower vnic:IScsiLCP:operVcon managed object property")
_CfprVnicIScsiLCPOrder_Type = Gauge32
_CfprVnicIScsiLCPOrder_Object = MibTableColumn
cfprVnicIScsiLCPOrder = _CfprVnicIScsiLCPOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 25),
    _CfprVnicIScsiLCPOrder_Type()
)
cfprVnicIScsiLCPOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOrder.setDescription("Cisco Firepower vnic:IScsiLCP:order managed object property")
_CfprVnicIScsiLCPOwner_Type = CfprVnicConnectionOwner
_CfprVnicIScsiLCPOwner_Object = MibTableColumn
cfprVnicIScsiLCPOwner = _CfprVnicIScsiLCPOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 26),
    _CfprVnicIScsiLCPOwner_Type()
)
cfprVnicIScsiLCPOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPOwner.setDescription("Cisco Firepower vnic:IScsiLCP:owner managed object property")
_CfprVnicIScsiLCPPinToGroupName_Type = SnmpAdminString
_CfprVnicIScsiLCPPinToGroupName_Object = MibTableColumn
cfprVnicIScsiLCPPinToGroupName = _CfprVnicIScsiLCPPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 27),
    _CfprVnicIScsiLCPPinToGroupName_Type()
)
cfprVnicIScsiLCPPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPPinToGroupName.setDescription("Cisco Firepower vnic:IScsiLCP:pinToGroupName managed object property")
_CfprVnicIScsiLCPQosPolicyName_Type = SnmpAdminString
_CfprVnicIScsiLCPQosPolicyName_Object = MibTableColumn
cfprVnicIScsiLCPQosPolicyName = _CfprVnicIScsiLCPQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 28),
    _CfprVnicIScsiLCPQosPolicyName_Type()
)
cfprVnicIScsiLCPQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPQosPolicyName.setDescription("Cisco Firepower vnic:IScsiLCP:qosPolicyName managed object property")
_CfprVnicIScsiLCPStatsPolicyName_Type = SnmpAdminString
_CfprVnicIScsiLCPStatsPolicyName_Object = MibTableColumn
cfprVnicIScsiLCPStatsPolicyName = _CfprVnicIScsiLCPStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 29),
    _CfprVnicIScsiLCPStatsPolicyName_Type()
)
cfprVnicIScsiLCPStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPStatsPolicyName.setDescription("Cisco Firepower vnic:IScsiLCP:statsPolicyName managed object property")
_CfprVnicIScsiLCPSwitchId_Type = CfprNetworkSwitchId
_CfprVnicIScsiLCPSwitchId_Object = MibTableColumn
cfprVnicIScsiLCPSwitchId = _CfprVnicIScsiLCPSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 30),
    _CfprVnicIScsiLCPSwitchId_Type()
)
cfprVnicIScsiLCPSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPSwitchId.setDescription("Cisco Firepower vnic:IScsiLCP:switchId managed object property")
_CfprVnicIScsiLCPType_Type = CfprVnicConnectionType
_CfprVnicIScsiLCPType_Object = MibTableColumn
cfprVnicIScsiLCPType = _CfprVnicIScsiLCPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 31),
    _CfprVnicIScsiLCPType_Type()
)
cfprVnicIScsiLCPType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPType.setDescription("Cisco Firepower vnic:IScsiLCP:type managed object property")
_CfprVnicIScsiLCPVnicName_Type = SnmpAdminString
_CfprVnicIScsiLCPVnicName_Object = MibTableColumn
cfprVnicIScsiLCPVnicName = _CfprVnicIScsiLCPVnicName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 31, 1, 32),
    _CfprVnicIScsiLCPVnicName_Type()
)
cfprVnicIScsiLCPVnicName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPVnicName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiLCPVnicName.setDescription("Cisco Firepower vnic:IScsiLCP:vnicName managed object property")
_CfprVnicIScsiNodeTable_Object = MibTable
cfprVnicIScsiNodeTable = _CfprVnicIScsiNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32)
)
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeTable.setDescription("Cisco Firepower vnic:IScsiNode managed object table")
_CfprVnicIScsiNodeEntry_Object = MibTableRow
cfprVnicIScsiNodeEntry = _CfprVnicIScsiNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1)
)
cfprVnicIScsiNodeEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIScsiNodeInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeEntry.setDescription("Entry for the cfprVnicIScsiNodeTable table.")
_CfprVnicIScsiNodeInstanceId_Type = CfprManagedObjectId
_CfprVnicIScsiNodeInstanceId_Object = MibTableColumn
cfprVnicIScsiNodeInstanceId = _CfprVnicIScsiNodeInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 1),
    _CfprVnicIScsiNodeInstanceId_Type()
)
cfprVnicIScsiNodeInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIScsiNodeDn_Type = CfprManagedObjectDn
_CfprVnicIScsiNodeDn_Object = MibTableColumn
cfprVnicIScsiNodeDn = _CfprVnicIScsiNodeDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 2),
    _CfprVnicIScsiNodeDn_Type()
)
cfprVnicIScsiNodeDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeDn.setDescription("Cisco Firepower vnic:IScsiNode:dn managed object property")
_CfprVnicIScsiNodeRn_Type = SnmpAdminString
_CfprVnicIScsiNodeRn_Object = MibTableColumn
cfprVnicIScsiNodeRn = _CfprVnicIScsiNodeRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 3),
    _CfprVnicIScsiNodeRn_Type()
)
cfprVnicIScsiNodeRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeRn.setDescription("Cisco Firepower vnic:IScsiNode:rn managed object property")
_CfprVnicIScsiNodeFltAggr_Type = Unsigned64
_CfprVnicIScsiNodeFltAggr_Object = MibTableColumn
cfprVnicIScsiNodeFltAggr = _CfprVnicIScsiNodeFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 4),
    _CfprVnicIScsiNodeFltAggr_Type()
)
cfprVnicIScsiNodeFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeFltAggr.setDescription("Cisco Firepower vnic:IScsiNode:fltAggr managed object property")
_CfprVnicIScsiNodeInitNameSuffix_Type = SnmpAdminString
_CfprVnicIScsiNodeInitNameSuffix_Object = MibTableColumn
cfprVnicIScsiNodeInitNameSuffix = _CfprVnicIScsiNodeInitNameSuffix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 5),
    _CfprVnicIScsiNodeInitNameSuffix_Type()
)
cfprVnicIScsiNodeInitNameSuffix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeInitNameSuffix.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeInitNameSuffix.setDescription("Cisco Firepower vnic:IScsiNode:initNameSuffix managed object property")
_CfprVnicIScsiNodeInitiatorName_Type = SnmpAdminString
_CfprVnicIScsiNodeInitiatorName_Object = MibTableColumn
cfprVnicIScsiNodeInitiatorName = _CfprVnicIScsiNodeInitiatorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 6),
    _CfprVnicIScsiNodeInitiatorName_Type()
)
cfprVnicIScsiNodeInitiatorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeInitiatorName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeInitiatorName.setDescription("Cisco Firepower vnic:IScsiNode:initiatorName managed object property")
_CfprVnicIScsiNodeIqnIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiNodeIqnIdentPoolName_Object = MibTableColumn
cfprVnicIScsiNodeIqnIdentPoolName = _CfprVnicIScsiNodeIqnIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 7),
    _CfprVnicIScsiNodeIqnIdentPoolName_Type()
)
cfprVnicIScsiNodeIqnIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeIqnIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeIqnIdentPoolName.setDescription("Cisco Firepower vnic:IScsiNode:iqnIdentPoolName managed object property")
_CfprVnicIScsiNodeOperIqnIdentPoolName_Type = SnmpAdminString
_CfprVnicIScsiNodeOperIqnIdentPoolName_Object = MibTableColumn
cfprVnicIScsiNodeOperIqnIdentPoolName = _CfprVnicIScsiNodeOperIqnIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 8),
    _CfprVnicIScsiNodeOperIqnIdentPoolName_Type()
)
cfprVnicIScsiNodeOperIqnIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeOperIqnIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeOperIqnIdentPoolName.setDescription("Cisco Firepower vnic:IScsiNode:operIqnIdentPoolName managed object property")
_CfprVnicIScsiNodeOwner_Type = CfprVnicIScsiNodeOwner
_CfprVnicIScsiNodeOwner_Object = MibTableColumn
cfprVnicIScsiNodeOwner = _CfprVnicIScsiNodeOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 32, 1, 9),
    _CfprVnicIScsiNodeOwner_Type()
)
cfprVnicIScsiNodeOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiNodeOwner.setDescription("Cisco Firepower vnic:IScsiNode:owner managed object property")
_CfprVnicIScsiStaticTargetIfTable_Object = MibTable
cfprVnicIScsiStaticTargetIfTable = _CfprVnicIScsiStaticTargetIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33)
)
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfTable.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf managed object table")
_CfprVnicIScsiStaticTargetIfEntry_Object = MibTableRow
cfprVnicIScsiStaticTargetIfEntry = _CfprVnicIScsiStaticTargetIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1)
)
cfprVnicIScsiStaticTargetIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIScsiStaticTargetIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfEntry.setDescription("Entry for the cfprVnicIScsiStaticTargetIfTable table.")
_CfprVnicIScsiStaticTargetIfInstanceId_Type = CfprManagedObjectId
_CfprVnicIScsiStaticTargetIfInstanceId_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfInstanceId = _CfprVnicIScsiStaticTargetIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 1),
    _CfprVnicIScsiStaticTargetIfInstanceId_Type()
)
cfprVnicIScsiStaticTargetIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIScsiStaticTargetIfDn_Type = CfprManagedObjectDn
_CfprVnicIScsiStaticTargetIfDn_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfDn = _CfprVnicIScsiStaticTargetIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 2),
    _CfprVnicIScsiStaticTargetIfDn_Type()
)
cfprVnicIScsiStaticTargetIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfDn.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:dn managed object property")
_CfprVnicIScsiStaticTargetIfRn_Type = SnmpAdminString
_CfprVnicIScsiStaticTargetIfRn_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfRn = _CfprVnicIScsiStaticTargetIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 3),
    _CfprVnicIScsiStaticTargetIfRn_Type()
)
cfprVnicIScsiStaticTargetIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfRn.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:rn managed object property")
_CfprVnicIScsiStaticTargetIfAuthProfileName_Type = SnmpAdminString
_CfprVnicIScsiStaticTargetIfAuthProfileName_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfAuthProfileName = _CfprVnicIScsiStaticTargetIfAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 4),
    _CfprVnicIScsiStaticTargetIfAuthProfileName_Type()
)
cfprVnicIScsiStaticTargetIfAuthProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfAuthProfileName.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:authProfileName managed object property")
_CfprVnicIScsiStaticTargetIfIpAddress_Type = InetAddressIPv4
_CfprVnicIScsiStaticTargetIfIpAddress_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfIpAddress = _CfprVnicIScsiStaticTargetIfIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 5),
    _CfprVnicIScsiStaticTargetIfIpAddress_Type()
)
cfprVnicIScsiStaticTargetIfIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfIpAddress.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:ipAddress managed object property")
_CfprVnicIScsiStaticTargetIfName_Type = SnmpAdminString
_CfprVnicIScsiStaticTargetIfName_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfName = _CfprVnicIScsiStaticTargetIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 6),
    _CfprVnicIScsiStaticTargetIfName_Type()
)
cfprVnicIScsiStaticTargetIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfName.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:name managed object property")
_CfprVnicIScsiStaticTargetIfOperAuthProfileName_Type = SnmpAdminString
_CfprVnicIScsiStaticTargetIfOperAuthProfileName_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfOperAuthProfileName = _CfprVnicIScsiStaticTargetIfOperAuthProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 7),
    _CfprVnicIScsiStaticTargetIfOperAuthProfileName_Type()
)
cfprVnicIScsiStaticTargetIfOperAuthProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfOperAuthProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfOperAuthProfileName.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:operAuthProfileName managed object property")
_CfprVnicIScsiStaticTargetIfPort_Type = Gauge32
_CfprVnicIScsiStaticTargetIfPort_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfPort = _CfprVnicIScsiStaticTargetIfPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 8),
    _CfprVnicIScsiStaticTargetIfPort_Type()
)
cfprVnicIScsiStaticTargetIfPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfPort.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:port managed object property")
_CfprVnicIScsiStaticTargetIfPriority_Type = Gauge32
_CfprVnicIScsiStaticTargetIfPriority_Object = MibTableColumn
cfprVnicIScsiStaticTargetIfPriority = _CfprVnicIScsiStaticTargetIfPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 33, 1, 9),
    _CfprVnicIScsiStaticTargetIfPriority_Type()
)
cfprVnicIScsiStaticTargetIfPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfPriority.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIScsiStaticTargetIfPriority.setDescription("Cisco Firepower vnic:IScsiStaticTargetIf:priority managed object property")
_CfprVnicInternalProfileTable_Object = MibTable
cfprVnicInternalProfileTable = _CfprVnicInternalProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34)
)
if mibBuilder.loadTexts:
    cfprVnicInternalProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileTable.setDescription("Cisco Firepower vnic:InternalProfile managed object table")
_CfprVnicInternalProfileEntry_Object = MibTableRow
cfprVnicInternalProfileEntry = _CfprVnicInternalProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1)
)
cfprVnicInternalProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicInternalProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicInternalProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileEntry.setDescription("Entry for the cfprVnicInternalProfileTable table.")
_CfprVnicInternalProfileInstanceId_Type = CfprManagedObjectId
_CfprVnicInternalProfileInstanceId_Object = MibTableColumn
cfprVnicInternalProfileInstanceId = _CfprVnicInternalProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 1),
    _CfprVnicInternalProfileInstanceId_Type()
)
cfprVnicInternalProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicInternalProfileDn_Type = CfprManagedObjectDn
_CfprVnicInternalProfileDn_Object = MibTableColumn
cfprVnicInternalProfileDn = _CfprVnicInternalProfileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 2),
    _CfprVnicInternalProfileDn_Type()
)
cfprVnicInternalProfileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileDn.setDescription("Cisco Firepower vnic:InternalProfile:dn managed object property")
_CfprVnicInternalProfileRn_Type = SnmpAdminString
_CfprVnicInternalProfileRn_Object = MibTableColumn
cfprVnicInternalProfileRn = _CfprVnicInternalProfileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 3),
    _CfprVnicInternalProfileRn_Type()
)
cfprVnicInternalProfileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileRn.setDescription("Cisco Firepower vnic:InternalProfile:rn managed object property")
_CfprVnicInternalProfileDescr_Type = SnmpAdminString
_CfprVnicInternalProfileDescr_Object = MibTableColumn
cfprVnicInternalProfileDescr = _CfprVnicInternalProfileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 4),
    _CfprVnicInternalProfileDescr_Type()
)
cfprVnicInternalProfileDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileDescr.setDescription("Cisco Firepower vnic:InternalProfile:descr managed object property")
_CfprVnicInternalProfileIntId_Type = SnmpAdminString
_CfprVnicInternalProfileIntId_Object = MibTableColumn
cfprVnicInternalProfileIntId = _CfprVnicInternalProfileIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 5),
    _CfprVnicInternalProfileIntId_Type()
)
cfprVnicInternalProfileIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileIntId.setDescription("Cisco Firepower vnic:InternalProfile:intId managed object property")
_CfprVnicInternalProfileMaxPorts_Type = Gauge32
_CfprVnicInternalProfileMaxPorts_Object = MibTableColumn
cfprVnicInternalProfileMaxPorts = _CfprVnicInternalProfileMaxPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 6),
    _CfprVnicInternalProfileMaxPorts_Type()
)
cfprVnicInternalProfileMaxPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileMaxPorts.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileMaxPorts.setDescription("Cisco Firepower vnic:InternalProfile:maxPorts managed object property")
_CfprVnicInternalProfileName_Type = SnmpAdminString
_CfprVnicInternalProfileName_Object = MibTableColumn
cfprVnicInternalProfileName = _CfprVnicInternalProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 7),
    _CfprVnicInternalProfileName_Type()
)
cfprVnicInternalProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfileName.setDescription("Cisco Firepower vnic:InternalProfile:name managed object property")
_CfprVnicInternalProfilePolicyLevel_Type = Gauge32
_CfprVnicInternalProfilePolicyLevel_Object = MibTableColumn
cfprVnicInternalProfilePolicyLevel = _CfprVnicInternalProfilePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 8),
    _CfprVnicInternalProfilePolicyLevel_Type()
)
cfprVnicInternalProfilePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfilePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfilePolicyLevel.setDescription("Cisco Firepower vnic:InternalProfile:policyLevel managed object property")
_CfprVnicInternalProfilePolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicInternalProfilePolicyOwner_Object = MibTableColumn
cfprVnicInternalProfilePolicyOwner = _CfprVnicInternalProfilePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 34, 1, 9),
    _CfprVnicInternalProfilePolicyOwner_Type()
)
cfprVnicInternalProfilePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicInternalProfilePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicInternalProfilePolicyOwner.setDescription("Cisco Firepower vnic:InternalProfile:policyOwner managed object property")
_CfprVnicIpV4HistoryTable_Object = MibTable
cfprVnicIpV4HistoryTable = _CfprVnicIpV4HistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 35)
)
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryTable.setDescription("Cisco Firepower vnic:IpV4History managed object table")
_CfprVnicIpV4HistoryEntry_Object = MibTableRow
cfprVnicIpV4HistoryEntry = _CfprVnicIpV4HistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 35, 1)
)
cfprVnicIpV4HistoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV4HistoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryEntry.setDescription("Entry for the cfprVnicIpV4HistoryTable table.")
_CfprVnicIpV4HistoryInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV4HistoryInstanceId_Object = MibTableColumn
cfprVnicIpV4HistoryInstanceId = _CfprVnicIpV4HistoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 35, 1, 1),
    _CfprVnicIpV4HistoryInstanceId_Type()
)
cfprVnicIpV4HistoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV4HistoryDn_Type = CfprManagedObjectDn
_CfprVnicIpV4HistoryDn_Object = MibTableColumn
cfprVnicIpV4HistoryDn = _CfprVnicIpV4HistoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 35, 1, 2),
    _CfprVnicIpV4HistoryDn_Type()
)
cfprVnicIpV4HistoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryDn.setDescription("Cisco Firepower vnic:IpV4History:dn managed object property")
_CfprVnicIpV4HistoryRn_Type = SnmpAdminString
_CfprVnicIpV4HistoryRn_Object = MibTableColumn
cfprVnicIpV4HistoryRn = _CfprVnicIpV4HistoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 35, 1, 3),
    _CfprVnicIpV4HistoryRn_Type()
)
cfprVnicIpV4HistoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryRn.setDescription("Cisco Firepower vnic:IpV4History:rn managed object property")
_CfprVnicIpV4HistoryOldIpV4Addr_Type = InetAddressIPv4
_CfprVnicIpV4HistoryOldIpV4Addr_Object = MibTableColumn
cfprVnicIpV4HistoryOldIpV4Addr = _CfprVnicIpV4HistoryOldIpV4Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 35, 1, 4),
    _CfprVnicIpV4HistoryOldIpV4Addr_Type()
)
cfprVnicIpV4HistoryOldIpV4Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryOldIpV4Addr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4HistoryOldIpV4Addr.setDescription("Cisco Firepower vnic:IpV4History:oldIpV4Addr managed object property")
_CfprVnicIpV4MgmtPooledAddrTable_Object = MibTable
cfprVnicIpV4MgmtPooledAddrTable = _CfprVnicIpV4MgmtPooledAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36)
)
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrTable.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr managed object table")
_CfprVnicIpV4MgmtPooledAddrEntry_Object = MibTableRow
cfprVnicIpV4MgmtPooledAddrEntry = _CfprVnicIpV4MgmtPooledAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1)
)
cfprVnicIpV4MgmtPooledAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV4MgmtPooledAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrEntry.setDescription("Entry for the cfprVnicIpV4MgmtPooledAddrTable table.")
_CfprVnicIpV4MgmtPooledAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV4MgmtPooledAddrInstanceId_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrInstanceId = _CfprVnicIpV4MgmtPooledAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 1),
    _CfprVnicIpV4MgmtPooledAddrInstanceId_Type()
)
cfprVnicIpV4MgmtPooledAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV4MgmtPooledAddrDn_Type = CfprManagedObjectDn
_CfprVnicIpV4MgmtPooledAddrDn_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrDn = _CfprVnicIpV4MgmtPooledAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 2),
    _CfprVnicIpV4MgmtPooledAddrDn_Type()
)
cfprVnicIpV4MgmtPooledAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrDn.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:dn managed object property")
_CfprVnicIpV4MgmtPooledAddrRn_Type = SnmpAdminString
_CfprVnicIpV4MgmtPooledAddrRn_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrRn = _CfprVnicIpV4MgmtPooledAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 3),
    _CfprVnicIpV4MgmtPooledAddrRn_Type()
)
cfprVnicIpV4MgmtPooledAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrRn.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:rn managed object property")
_CfprVnicIpV4MgmtPooledAddrAddr_Type = InetAddressIPv4
_CfprVnicIpV4MgmtPooledAddrAddr_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrAddr = _CfprVnicIpV4MgmtPooledAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 4),
    _CfprVnicIpV4MgmtPooledAddrAddr_Type()
)
cfprVnicIpV4MgmtPooledAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrAddr.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:addr managed object property")
_CfprVnicIpV4MgmtPooledAddrDefGw_Type = InetAddressIPv4
_CfprVnicIpV4MgmtPooledAddrDefGw_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrDefGw = _CfprVnicIpV4MgmtPooledAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 5),
    _CfprVnicIpV4MgmtPooledAddrDefGw_Type()
)
cfprVnicIpV4MgmtPooledAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrDefGw.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:defGw managed object property")
_CfprVnicIpV4MgmtPooledAddrName_Type = SnmpAdminString
_CfprVnicIpV4MgmtPooledAddrName_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrName = _CfprVnicIpV4MgmtPooledAddrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 6),
    _CfprVnicIpV4MgmtPooledAddrName_Type()
)
cfprVnicIpV4MgmtPooledAddrName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrName.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:name managed object property")
_CfprVnicIpV4MgmtPooledAddrOperName_Type = SnmpAdminString
_CfprVnicIpV4MgmtPooledAddrOperName_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrOperName = _CfprVnicIpV4MgmtPooledAddrOperName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 7),
    _CfprVnicIpV4MgmtPooledAddrOperName_Type()
)
cfprVnicIpV4MgmtPooledAddrOperName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrOperName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrOperName.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:operName managed object property")
_CfprVnicIpV4MgmtPooledAddrPrimDns_Type = InetAddressIPv4
_CfprVnicIpV4MgmtPooledAddrPrimDns_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrPrimDns = _CfprVnicIpV4MgmtPooledAddrPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 8),
    _CfprVnicIpV4MgmtPooledAddrPrimDns_Type()
)
cfprVnicIpV4MgmtPooledAddrPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrPrimDns.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:primDns managed object property")
_CfprVnicIpV4MgmtPooledAddrSecDns_Type = InetAddressIPv4
_CfprVnicIpV4MgmtPooledAddrSecDns_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrSecDns = _CfprVnicIpV4MgmtPooledAddrSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 9),
    _CfprVnicIpV4MgmtPooledAddrSecDns_Type()
)
cfprVnicIpV4MgmtPooledAddrSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrSecDns.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:secDns managed object property")
_CfprVnicIpV4MgmtPooledAddrSubnet_Type = InetAddressIPv4
_CfprVnicIpV4MgmtPooledAddrSubnet_Object = MibTableColumn
cfprVnicIpV4MgmtPooledAddrSubnet = _CfprVnicIpV4MgmtPooledAddrSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 36, 1, 10),
    _CfprVnicIpV4MgmtPooledAddrSubnet_Type()
)
cfprVnicIpV4MgmtPooledAddrSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4MgmtPooledAddrSubnet.setDescription("Cisco Firepower vnic:IpV4MgmtPooledAddr:subnet managed object property")
_CfprVnicIpV4PooledAddrTable_Object = MibTable
cfprVnicIpV4PooledAddrTable = _CfprVnicIpV4PooledAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37)
)
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrTable.setDescription("Cisco Firepower vnic:IpV4PooledAddr managed object table")
_CfprVnicIpV4PooledAddrEntry_Object = MibTableRow
cfprVnicIpV4PooledAddrEntry = _CfprVnicIpV4PooledAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1)
)
cfprVnicIpV4PooledAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV4PooledAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrEntry.setDescription("Entry for the cfprVnicIpV4PooledAddrTable table.")
_CfprVnicIpV4PooledAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV4PooledAddrInstanceId_Object = MibTableColumn
cfprVnicIpV4PooledAddrInstanceId = _CfprVnicIpV4PooledAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 1),
    _CfprVnicIpV4PooledAddrInstanceId_Type()
)
cfprVnicIpV4PooledAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV4PooledAddrDn_Type = CfprManagedObjectDn
_CfprVnicIpV4PooledAddrDn_Object = MibTableColumn
cfprVnicIpV4PooledAddrDn = _CfprVnicIpV4PooledAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 2),
    _CfprVnicIpV4PooledAddrDn_Type()
)
cfprVnicIpV4PooledAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrDn.setDescription("Cisco Firepower vnic:IpV4PooledAddr:dn managed object property")
_CfprVnicIpV4PooledAddrRn_Type = SnmpAdminString
_CfprVnicIpV4PooledAddrRn_Object = MibTableColumn
cfprVnicIpV4PooledAddrRn = _CfprVnicIpV4PooledAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 3),
    _CfprVnicIpV4PooledAddrRn_Type()
)
cfprVnicIpV4PooledAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrRn.setDescription("Cisco Firepower vnic:IpV4PooledAddr:rn managed object property")
_CfprVnicIpV4PooledAddrAddr_Type = InetAddressIPv4
_CfprVnicIpV4PooledAddrAddr_Object = MibTableColumn
cfprVnicIpV4PooledAddrAddr = _CfprVnicIpV4PooledAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 4),
    _CfprVnicIpV4PooledAddrAddr_Type()
)
cfprVnicIpV4PooledAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrAddr.setDescription("Cisco Firepower vnic:IpV4PooledAddr:addr managed object property")
_CfprVnicIpV4PooledAddrDefGw_Type = InetAddressIPv4
_CfprVnicIpV4PooledAddrDefGw_Object = MibTableColumn
cfprVnicIpV4PooledAddrDefGw = _CfprVnicIpV4PooledAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 5),
    _CfprVnicIpV4PooledAddrDefGw_Type()
)
cfprVnicIpV4PooledAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrDefGw.setDescription("Cisco Firepower vnic:IpV4PooledAddr:defGw managed object property")
_CfprVnicIpV4PooledAddrName_Type = SnmpAdminString
_CfprVnicIpV4PooledAddrName_Object = MibTableColumn
cfprVnicIpV4PooledAddrName = _CfprVnicIpV4PooledAddrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 6),
    _CfprVnicIpV4PooledAddrName_Type()
)
cfprVnicIpV4PooledAddrName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrName.setDescription("Cisco Firepower vnic:IpV4PooledAddr:name managed object property")
_CfprVnicIpV4PooledAddrOperName_Type = SnmpAdminString
_CfprVnicIpV4PooledAddrOperName_Object = MibTableColumn
cfprVnicIpV4PooledAddrOperName = _CfprVnicIpV4PooledAddrOperName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 7),
    _CfprVnicIpV4PooledAddrOperName_Type()
)
cfprVnicIpV4PooledAddrOperName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrOperName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrOperName.setDescription("Cisco Firepower vnic:IpV4PooledAddr:operName managed object property")
_CfprVnicIpV4PooledAddrPrimDns_Type = InetAddressIPv4
_CfprVnicIpV4PooledAddrPrimDns_Object = MibTableColumn
cfprVnicIpV4PooledAddrPrimDns = _CfprVnicIpV4PooledAddrPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 8),
    _CfprVnicIpV4PooledAddrPrimDns_Type()
)
cfprVnicIpV4PooledAddrPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrPrimDns.setDescription("Cisco Firepower vnic:IpV4PooledAddr:primDns managed object property")
_CfprVnicIpV4PooledAddrSecDns_Type = InetAddressIPv4
_CfprVnicIpV4PooledAddrSecDns_Object = MibTableColumn
cfprVnicIpV4PooledAddrSecDns = _CfprVnicIpV4PooledAddrSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 9),
    _CfprVnicIpV4PooledAddrSecDns_Type()
)
cfprVnicIpV4PooledAddrSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrSecDns.setDescription("Cisco Firepower vnic:IpV4PooledAddr:secDns managed object property")
_CfprVnicIpV4PooledAddrSubnet_Type = InetAddressIPv4
_CfprVnicIpV4PooledAddrSubnet_Object = MibTableColumn
cfprVnicIpV4PooledAddrSubnet = _CfprVnicIpV4PooledAddrSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 37, 1, 10),
    _CfprVnicIpV4PooledAddrSubnet_Type()
)
cfprVnicIpV4PooledAddrSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4PooledAddrSubnet.setDescription("Cisco Firepower vnic:IpV4PooledAddr:subnet managed object property")
_CfprVnicIpV4ProfDerivedAddrTable_Object = MibTable
cfprVnicIpV4ProfDerivedAddrTable = _CfprVnicIpV4ProfDerivedAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38)
)
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrTable.setDescription("Cisco Firepower vnic:IpV4ProfDerivedAddr managed object table")
_CfprVnicIpV4ProfDerivedAddrEntry_Object = MibTableRow
cfprVnicIpV4ProfDerivedAddrEntry = _CfprVnicIpV4ProfDerivedAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38, 1)
)
cfprVnicIpV4ProfDerivedAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV4ProfDerivedAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrEntry.setDescription("Entry for the cfprVnicIpV4ProfDerivedAddrTable table.")
_CfprVnicIpV4ProfDerivedAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV4ProfDerivedAddrInstanceId_Object = MibTableColumn
cfprVnicIpV4ProfDerivedAddrInstanceId = _CfprVnicIpV4ProfDerivedAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38, 1, 1),
    _CfprVnicIpV4ProfDerivedAddrInstanceId_Type()
)
cfprVnicIpV4ProfDerivedAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV4ProfDerivedAddrDn_Type = CfprManagedObjectDn
_CfprVnicIpV4ProfDerivedAddrDn_Object = MibTableColumn
cfprVnicIpV4ProfDerivedAddrDn = _CfprVnicIpV4ProfDerivedAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38, 1, 2),
    _CfprVnicIpV4ProfDerivedAddrDn_Type()
)
cfprVnicIpV4ProfDerivedAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrDn.setDescription("Cisco Firepower vnic:IpV4ProfDerivedAddr:dn managed object property")
_CfprVnicIpV4ProfDerivedAddrRn_Type = SnmpAdminString
_CfprVnicIpV4ProfDerivedAddrRn_Object = MibTableColumn
cfprVnicIpV4ProfDerivedAddrRn = _CfprVnicIpV4ProfDerivedAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38, 1, 3),
    _CfprVnicIpV4ProfDerivedAddrRn_Type()
)
cfprVnicIpV4ProfDerivedAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrRn.setDescription("Cisco Firepower vnic:IpV4ProfDerivedAddr:rn managed object property")
_CfprVnicIpV4ProfDerivedAddrAddr_Type = InetAddressIPv4
_CfprVnicIpV4ProfDerivedAddrAddr_Object = MibTableColumn
cfprVnicIpV4ProfDerivedAddrAddr = _CfprVnicIpV4ProfDerivedAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38, 1, 4),
    _CfprVnicIpV4ProfDerivedAddrAddr_Type()
)
cfprVnicIpV4ProfDerivedAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrAddr.setDescription("Cisco Firepower vnic:IpV4ProfDerivedAddr:addr managed object property")
_CfprVnicIpV4ProfDerivedAddrDefGw_Type = InetAddressIPv4
_CfprVnicIpV4ProfDerivedAddrDefGw_Object = MibTableColumn
cfprVnicIpV4ProfDerivedAddrDefGw = _CfprVnicIpV4ProfDerivedAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38, 1, 5),
    _CfprVnicIpV4ProfDerivedAddrDefGw_Type()
)
cfprVnicIpV4ProfDerivedAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrDefGw.setDescription("Cisco Firepower vnic:IpV4ProfDerivedAddr:defGw managed object property")
_CfprVnicIpV4ProfDerivedAddrSubnet_Type = InetAddressIPv4
_CfprVnicIpV4ProfDerivedAddrSubnet_Object = MibTableColumn
cfprVnicIpV4ProfDerivedAddrSubnet = _CfprVnicIpV4ProfDerivedAddrSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 38, 1, 6),
    _CfprVnicIpV4ProfDerivedAddrSubnet_Type()
)
cfprVnicIpV4ProfDerivedAddrSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4ProfDerivedAddrSubnet.setDescription("Cisco Firepower vnic:IpV4ProfDerivedAddr:subnet managed object property")
_CfprVnicIpV4StaticAddrTable_Object = MibTable
cfprVnicIpV4StaticAddrTable = _CfprVnicIpV4StaticAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39)
)
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrTable.setDescription("Cisco Firepower vnic:IpV4StaticAddr managed object table")
_CfprVnicIpV4StaticAddrEntry_Object = MibTableRow
cfprVnicIpV4StaticAddrEntry = _CfprVnicIpV4StaticAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1)
)
cfprVnicIpV4StaticAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV4StaticAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrEntry.setDescription("Entry for the cfprVnicIpV4StaticAddrTable table.")
_CfprVnicIpV4StaticAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV4StaticAddrInstanceId_Object = MibTableColumn
cfprVnicIpV4StaticAddrInstanceId = _CfprVnicIpV4StaticAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 1),
    _CfprVnicIpV4StaticAddrInstanceId_Type()
)
cfprVnicIpV4StaticAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV4StaticAddrDn_Type = CfprManagedObjectDn
_CfprVnicIpV4StaticAddrDn_Object = MibTableColumn
cfprVnicIpV4StaticAddrDn = _CfprVnicIpV4StaticAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 2),
    _CfprVnicIpV4StaticAddrDn_Type()
)
cfprVnicIpV4StaticAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrDn.setDescription("Cisco Firepower vnic:IpV4StaticAddr:dn managed object property")
_CfprVnicIpV4StaticAddrRn_Type = SnmpAdminString
_CfprVnicIpV4StaticAddrRn_Object = MibTableColumn
cfprVnicIpV4StaticAddrRn = _CfprVnicIpV4StaticAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 3),
    _CfprVnicIpV4StaticAddrRn_Type()
)
cfprVnicIpV4StaticAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrRn.setDescription("Cisco Firepower vnic:IpV4StaticAddr:rn managed object property")
_CfprVnicIpV4StaticAddrAddr_Type = InetAddressIPv4
_CfprVnicIpV4StaticAddrAddr_Object = MibTableColumn
cfprVnicIpV4StaticAddrAddr = _CfprVnicIpV4StaticAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 4),
    _CfprVnicIpV4StaticAddrAddr_Type()
)
cfprVnicIpV4StaticAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrAddr.setDescription("Cisco Firepower vnic:IpV4StaticAddr:addr managed object property")
_CfprVnicIpV4StaticAddrDefGw_Type = InetAddressIPv4
_CfprVnicIpV4StaticAddrDefGw_Object = MibTableColumn
cfprVnicIpV4StaticAddrDefGw = _CfprVnicIpV4StaticAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 5),
    _CfprVnicIpV4StaticAddrDefGw_Type()
)
cfprVnicIpV4StaticAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrDefGw.setDescription("Cisco Firepower vnic:IpV4StaticAddr:defGw managed object property")
_CfprVnicIpV4StaticAddrPrimDns_Type = InetAddressIPv4
_CfprVnicIpV4StaticAddrPrimDns_Object = MibTableColumn
cfprVnicIpV4StaticAddrPrimDns = _CfprVnicIpV4StaticAddrPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 6),
    _CfprVnicIpV4StaticAddrPrimDns_Type()
)
cfprVnicIpV4StaticAddrPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrPrimDns.setDescription("Cisco Firepower vnic:IpV4StaticAddr:primDns managed object property")
_CfprVnicIpV4StaticAddrSecDns_Type = InetAddressIPv4
_CfprVnicIpV4StaticAddrSecDns_Object = MibTableColumn
cfprVnicIpV4StaticAddrSecDns = _CfprVnicIpV4StaticAddrSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 7),
    _CfprVnicIpV4StaticAddrSecDns_Type()
)
cfprVnicIpV4StaticAddrSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrSecDns.setDescription("Cisco Firepower vnic:IpV4StaticAddr:secDns managed object property")
_CfprVnicIpV4StaticAddrSubnet_Type = InetAddressIPv4
_CfprVnicIpV4StaticAddrSubnet_Object = MibTableColumn
cfprVnicIpV4StaticAddrSubnet = _CfprVnicIpV4StaticAddrSubnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 39, 1, 8),
    _CfprVnicIpV4StaticAddrSubnet_Type()
)
cfprVnicIpV4StaticAddrSubnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrSubnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV4StaticAddrSubnet.setDescription("Cisco Firepower vnic:IpV4StaticAddr:subnet managed object property")
_CfprVnicIpV6HistoryTable_Object = MibTable
cfprVnicIpV6HistoryTable = _CfprVnicIpV6HistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 40)
)
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryTable.setDescription("Cisco Firepower vnic:IpV6History managed object table")
_CfprVnicIpV6HistoryEntry_Object = MibTableRow
cfprVnicIpV6HistoryEntry = _CfprVnicIpV6HistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 40, 1)
)
cfprVnicIpV6HistoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV6HistoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryEntry.setDescription("Entry for the cfprVnicIpV6HistoryTable table.")
_CfprVnicIpV6HistoryInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV6HistoryInstanceId_Object = MibTableColumn
cfprVnicIpV6HistoryInstanceId = _CfprVnicIpV6HistoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 40, 1, 1),
    _CfprVnicIpV6HistoryInstanceId_Type()
)
cfprVnicIpV6HistoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV6HistoryDn_Type = CfprManagedObjectDn
_CfprVnicIpV6HistoryDn_Object = MibTableColumn
cfprVnicIpV6HistoryDn = _CfprVnicIpV6HistoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 40, 1, 2),
    _CfprVnicIpV6HistoryDn_Type()
)
cfprVnicIpV6HistoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryDn.setDescription("Cisco Firepower vnic:IpV6History:dn managed object property")
_CfprVnicIpV6HistoryRn_Type = SnmpAdminString
_CfprVnicIpV6HistoryRn_Object = MibTableColumn
cfprVnicIpV6HistoryRn = _CfprVnicIpV6HistoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 40, 1, 3),
    _CfprVnicIpV6HistoryRn_Type()
)
cfprVnicIpV6HistoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryRn.setDescription("Cisco Firepower vnic:IpV6History:rn managed object property")
_CfprVnicIpV6HistoryOldIpV6Addr_Type = InetAddressIPv6
_CfprVnicIpV6HistoryOldIpV6Addr_Object = MibTableColumn
cfprVnicIpV6HistoryOldIpV6Addr = _CfprVnicIpV6HistoryOldIpV6Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 40, 1, 4),
    _CfprVnicIpV6HistoryOldIpV6Addr_Type()
)
cfprVnicIpV6HistoryOldIpV6Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryOldIpV6Addr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6HistoryOldIpV6Addr.setDescription("Cisco Firepower vnic:IpV6History:oldIpV6Addr managed object property")
_CfprVnicIpV6MgmtPooledAddrTable_Object = MibTable
cfprVnicIpV6MgmtPooledAddrTable = _CfprVnicIpV6MgmtPooledAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41)
)
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrTable.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr managed object table")
_CfprVnicIpV6MgmtPooledAddrEntry_Object = MibTableRow
cfprVnicIpV6MgmtPooledAddrEntry = _CfprVnicIpV6MgmtPooledAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1)
)
cfprVnicIpV6MgmtPooledAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV6MgmtPooledAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrEntry.setDescription("Entry for the cfprVnicIpV6MgmtPooledAddrTable table.")
_CfprVnicIpV6MgmtPooledAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV6MgmtPooledAddrInstanceId_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrInstanceId = _CfprVnicIpV6MgmtPooledAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 1),
    _CfprVnicIpV6MgmtPooledAddrInstanceId_Type()
)
cfprVnicIpV6MgmtPooledAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV6MgmtPooledAddrDn_Type = CfprManagedObjectDn
_CfprVnicIpV6MgmtPooledAddrDn_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrDn = _CfprVnicIpV6MgmtPooledAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 2),
    _CfprVnicIpV6MgmtPooledAddrDn_Type()
)
cfprVnicIpV6MgmtPooledAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrDn.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:dn managed object property")
_CfprVnicIpV6MgmtPooledAddrRn_Type = SnmpAdminString
_CfprVnicIpV6MgmtPooledAddrRn_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrRn = _CfprVnicIpV6MgmtPooledAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 3),
    _CfprVnicIpV6MgmtPooledAddrRn_Type()
)
cfprVnicIpV6MgmtPooledAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrRn.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:rn managed object property")
_CfprVnicIpV6MgmtPooledAddrAddr_Type = InetAddressIPv6
_CfprVnicIpV6MgmtPooledAddrAddr_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrAddr = _CfprVnicIpV6MgmtPooledAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 4),
    _CfprVnicIpV6MgmtPooledAddrAddr_Type()
)
cfprVnicIpV6MgmtPooledAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrAddr.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:addr managed object property")
_CfprVnicIpV6MgmtPooledAddrDefGw_Type = InetAddressIPv6
_CfprVnicIpV6MgmtPooledAddrDefGw_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrDefGw = _CfprVnicIpV6MgmtPooledAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 5),
    _CfprVnicIpV6MgmtPooledAddrDefGw_Type()
)
cfprVnicIpV6MgmtPooledAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrDefGw.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:defGw managed object property")
_CfprVnicIpV6MgmtPooledAddrName_Type = SnmpAdminString
_CfprVnicIpV6MgmtPooledAddrName_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrName = _CfprVnicIpV6MgmtPooledAddrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 6),
    _CfprVnicIpV6MgmtPooledAddrName_Type()
)
cfprVnicIpV6MgmtPooledAddrName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrName.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:name managed object property")
_CfprVnicIpV6MgmtPooledAddrOperName_Type = SnmpAdminString
_CfprVnicIpV6MgmtPooledAddrOperName_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrOperName = _CfprVnicIpV6MgmtPooledAddrOperName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 7),
    _CfprVnicIpV6MgmtPooledAddrOperName_Type()
)
cfprVnicIpV6MgmtPooledAddrOperName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrOperName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrOperName.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:operName managed object property")
_CfprVnicIpV6MgmtPooledAddrPrefix_Type = Gauge32
_CfprVnicIpV6MgmtPooledAddrPrefix_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrPrefix = _CfprVnicIpV6MgmtPooledAddrPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 8),
    _CfprVnicIpV6MgmtPooledAddrPrefix_Type()
)
cfprVnicIpV6MgmtPooledAddrPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrPrefix.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:prefix managed object property")
_CfprVnicIpV6MgmtPooledAddrPrimDns_Type = InetAddressIPv6
_CfprVnicIpV6MgmtPooledAddrPrimDns_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrPrimDns = _CfprVnicIpV6MgmtPooledAddrPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 9),
    _CfprVnicIpV6MgmtPooledAddrPrimDns_Type()
)
cfprVnicIpV6MgmtPooledAddrPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrPrimDns.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:primDns managed object property")
_CfprVnicIpV6MgmtPooledAddrSecDns_Type = InetAddressIPv6
_CfprVnicIpV6MgmtPooledAddrSecDns_Object = MibTableColumn
cfprVnicIpV6MgmtPooledAddrSecDns = _CfprVnicIpV6MgmtPooledAddrSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 41, 1, 10),
    _CfprVnicIpV6MgmtPooledAddrSecDns_Type()
)
cfprVnicIpV6MgmtPooledAddrSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6MgmtPooledAddrSecDns.setDescription("Cisco Firepower vnic:IpV6MgmtPooledAddr:secDns managed object property")
_CfprVnicIpV6StaticAddrTable_Object = MibTable
cfprVnicIpV6StaticAddrTable = _CfprVnicIpV6StaticAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42)
)
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrTable.setDescription("Cisco Firepower vnic:IpV6StaticAddr managed object table")
_CfprVnicIpV6StaticAddrEntry_Object = MibTableRow
cfprVnicIpV6StaticAddrEntry = _CfprVnicIpV6StaticAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1)
)
cfprVnicIpV6StaticAddrEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpV6StaticAddrInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrEntry.setDescription("Entry for the cfprVnicIpV6StaticAddrTable table.")
_CfprVnicIpV6StaticAddrInstanceId_Type = CfprManagedObjectId
_CfprVnicIpV6StaticAddrInstanceId_Object = MibTableColumn
cfprVnicIpV6StaticAddrInstanceId = _CfprVnicIpV6StaticAddrInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 1),
    _CfprVnicIpV6StaticAddrInstanceId_Type()
)
cfprVnicIpV6StaticAddrInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpV6StaticAddrDn_Type = CfprManagedObjectDn
_CfprVnicIpV6StaticAddrDn_Object = MibTableColumn
cfprVnicIpV6StaticAddrDn = _CfprVnicIpV6StaticAddrDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 2),
    _CfprVnicIpV6StaticAddrDn_Type()
)
cfprVnicIpV6StaticAddrDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrDn.setDescription("Cisco Firepower vnic:IpV6StaticAddr:dn managed object property")
_CfprVnicIpV6StaticAddrRn_Type = SnmpAdminString
_CfprVnicIpV6StaticAddrRn_Object = MibTableColumn
cfprVnicIpV6StaticAddrRn = _CfprVnicIpV6StaticAddrRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 3),
    _CfprVnicIpV6StaticAddrRn_Type()
)
cfprVnicIpV6StaticAddrRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrRn.setDescription("Cisco Firepower vnic:IpV6StaticAddr:rn managed object property")
_CfprVnicIpV6StaticAddrAddr_Type = InetAddressIPv6
_CfprVnicIpV6StaticAddrAddr_Object = MibTableColumn
cfprVnicIpV6StaticAddrAddr = _CfprVnicIpV6StaticAddrAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 4),
    _CfprVnicIpV6StaticAddrAddr_Type()
)
cfprVnicIpV6StaticAddrAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrAddr.setDescription("Cisco Firepower vnic:IpV6StaticAddr:addr managed object property")
_CfprVnicIpV6StaticAddrDefGw_Type = InetAddressIPv6
_CfprVnicIpV6StaticAddrDefGw_Object = MibTableColumn
cfprVnicIpV6StaticAddrDefGw = _CfprVnicIpV6StaticAddrDefGw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 5),
    _CfprVnicIpV6StaticAddrDefGw_Type()
)
cfprVnicIpV6StaticAddrDefGw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrDefGw.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrDefGw.setDescription("Cisco Firepower vnic:IpV6StaticAddr:defGw managed object property")
_CfprVnicIpV6StaticAddrPrefix_Type = Gauge32
_CfprVnicIpV6StaticAddrPrefix_Object = MibTableColumn
cfprVnicIpV6StaticAddrPrefix = _CfprVnicIpV6StaticAddrPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 6),
    _CfprVnicIpV6StaticAddrPrefix_Type()
)
cfprVnicIpV6StaticAddrPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrPrefix.setDescription("Cisco Firepower vnic:IpV6StaticAddr:prefix managed object property")
_CfprVnicIpV6StaticAddrPrimDns_Type = InetAddressIPv6
_CfprVnicIpV6StaticAddrPrimDns_Object = MibTableColumn
cfprVnicIpV6StaticAddrPrimDns = _CfprVnicIpV6StaticAddrPrimDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 7),
    _CfprVnicIpV6StaticAddrPrimDns_Type()
)
cfprVnicIpV6StaticAddrPrimDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrPrimDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrPrimDns.setDescription("Cisco Firepower vnic:IpV6StaticAddr:primDns managed object property")
_CfprVnicIpV6StaticAddrSecDns_Type = InetAddressIPv6
_CfprVnicIpV6StaticAddrSecDns_Object = MibTableColumn
cfprVnicIpV6StaticAddrSecDns = _CfprVnicIpV6StaticAddrSecDns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 42, 1, 8),
    _CfprVnicIpV6StaticAddrSecDns_Type()
)
cfprVnicIpV6StaticAddrSecDns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrSecDns.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpV6StaticAddrSecDns.setDescription("Cisco Firepower vnic:IpV6StaticAddr:secDns managed object property")
_CfprVnicIpcTable_Object = MibTable
cfprVnicIpcTable = _CfprVnicIpcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43)
)
if mibBuilder.loadTexts:
    cfprVnicIpcTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcTable.setDescription("Cisco Firepower vnic:Ipc managed object table")
_CfprVnicIpcEntry_Object = MibTableRow
cfprVnicIpcEntry = _CfprVnicIpcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1)
)
cfprVnicIpcEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpcInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcEntry.setDescription("Entry for the cfprVnicIpcTable table.")
_CfprVnicIpcInstanceId_Type = CfprManagedObjectId
_CfprVnicIpcInstanceId_Object = MibTableColumn
cfprVnicIpcInstanceId = _CfprVnicIpcInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 1),
    _CfprVnicIpcInstanceId_Type()
)
cfprVnicIpcInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpcInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpcDn_Type = CfprManagedObjectDn
_CfprVnicIpcDn_Object = MibTableColumn
cfprVnicIpcDn = _CfprVnicIpcDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 2),
    _CfprVnicIpcDn_Type()
)
cfprVnicIpcDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcDn.setDescription("Cisco Firepower vnic:Ipc:dn managed object property")
_CfprVnicIpcRn_Type = SnmpAdminString
_CfprVnicIpcRn_Object = MibTableColumn
cfprVnicIpcRn = _CfprVnicIpcRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 3),
    _CfprVnicIpcRn_Type()
)
cfprVnicIpcRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcRn.setDescription("Cisco Firepower vnic:Ipc:rn managed object property")
_CfprVnicIpcAdaptorProfileName_Type = SnmpAdminString
_CfprVnicIpcAdaptorProfileName_Object = MibTableColumn
cfprVnicIpcAdaptorProfileName = _CfprVnicIpcAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 4),
    _CfprVnicIpcAdaptorProfileName_Type()
)
cfprVnicIpcAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcAdaptorProfileName.setDescription("Cisco Firepower vnic:Ipc:adaptorProfileName managed object property")
_CfprVnicIpcAddr_Type = MacAddress
_CfprVnicIpcAddr_Object = MibTableColumn
cfprVnicIpcAddr = _CfprVnicIpcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 5),
    _CfprVnicIpcAddr_Type()
)
cfprVnicIpcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcAddr.setDescription("Cisco Firepower vnic:Ipc:addr managed object property")
_CfprVnicIpcAdminHostPort_Type = CfprFabricHostPortId
_CfprVnicIpcAdminHostPort_Object = MibTableColumn
cfprVnicIpcAdminHostPort = _CfprVnicIpcAdminHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 6),
    _CfprVnicIpcAdminHostPort_Type()
)
cfprVnicIpcAdminHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcAdminHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcAdminHostPort.setDescription("Cisco Firepower vnic:Ipc:adminHostPort managed object property")
_CfprVnicIpcAdminVcon_Type = SnmpAdminString
_CfprVnicIpcAdminVcon_Object = MibTableColumn
cfprVnicIpcAdminVcon = _CfprVnicIpcAdminVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 7),
    _CfprVnicIpcAdminVcon_Type()
)
cfprVnicIpcAdminVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcAdminVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcAdminVcon.setDescription("Cisco Firepower vnic:Ipc:adminVcon managed object property")
_CfprVnicIpcAppRole_Type = CfprVnicAppRole
_CfprVnicIpcAppRole_Object = MibTableColumn
cfprVnicIpcAppRole = _CfprVnicIpcAppRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 8),
    _CfprVnicIpcAppRole_Type()
)
cfprVnicIpcAppRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcAppRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcAppRole.setDescription("Cisco Firepower vnic:Ipc:appRole managed object property")
_CfprVnicIpcBootDev_Type = CfprVnicVnicBootDev
_CfprVnicIpcBootDev_Object = MibTableColumn
cfprVnicIpcBootDev = _CfprVnicIpcBootDev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 9),
    _CfprVnicIpcBootDev_Type()
)
cfprVnicIpcBootDev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcBootDev.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcBootDev.setDescription("Cisco Firepower vnic:Ipc:bootDev managed object property")
_CfprVnicIpcConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicIpcConfigQualifier_Object = MibTableColumn
cfprVnicIpcConfigQualifier = _CfprVnicIpcConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 10),
    _CfprVnicIpcConfigQualifier_Type()
)
cfprVnicIpcConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcConfigQualifier.setDescription("Cisco Firepower vnic:Ipc:configQualifier managed object property")
_CfprVnicIpcConfigState_Type = CfprLsConfigState
_CfprVnicIpcConfigState_Object = MibTableColumn
cfprVnicIpcConfigState = _CfprVnicIpcConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 11),
    _CfprVnicIpcConfigState_Type()
)
cfprVnicIpcConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcConfigState.setDescription("Cisco Firepower vnic:Ipc:configState managed object property")
_CfprVnicIpcEquipmentDn_Type = SnmpAdminString
_CfprVnicIpcEquipmentDn_Object = MibTableColumn
cfprVnicIpcEquipmentDn = _CfprVnicIpcEquipmentDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 12),
    _CfprVnicIpcEquipmentDn_Type()
)
cfprVnicIpcEquipmentDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcEquipmentDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcEquipmentDn.setDescription("Cisco Firepower vnic:Ipc:equipmentDn managed object property")
_CfprVnicIpcIdentPoolName_Type = SnmpAdminString
_CfprVnicIpcIdentPoolName_Object = MibTableColumn
cfprVnicIpcIdentPoolName = _CfprVnicIpcIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 13),
    _CfprVnicIpcIdentPoolName_Type()
)
cfprVnicIpcIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIdentPoolName.setDescription("Cisco Firepower vnic:Ipc:identPoolName managed object property")
_CfprVnicIpcInstType_Type = CfprVnicInstantiation
_CfprVnicIpcInstType_Object = MibTableColumn
cfprVnicIpcInstType = _CfprVnicIpcInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 14),
    _CfprVnicIpcInstType_Type()
)
cfprVnicIpcInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcInstType.setDescription("Cisco Firepower vnic:Ipc:instType managed object property")
_CfprVnicIpcMtu_Type = Gauge32
_CfprVnicIpcMtu_Object = MibTableColumn
cfprVnicIpcMtu = _CfprVnicIpcMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 15),
    _CfprVnicIpcMtu_Type()
)
cfprVnicIpcMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcMtu.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcMtu.setDescription("Cisco Firepower vnic:Ipc:mtu managed object property")
_CfprVnicIpcName_Type = SnmpAdminString
_CfprVnicIpcName_Object = MibTableColumn
cfprVnicIpcName = _CfprVnicIpcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 16),
    _CfprVnicIpcName_Type()
)
cfprVnicIpcName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcName.setDescription("Cisco Firepower vnic:Ipc:name managed object property")
_CfprVnicIpcNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicIpcNwCtrlPolicyName_Object = MibTableColumn
cfprVnicIpcNwCtrlPolicyName = _CfprVnicIpcNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 17),
    _CfprVnicIpcNwCtrlPolicyName_Type()
)
cfprVnicIpcNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcNwCtrlPolicyName.setDescription("Cisco Firepower vnic:Ipc:nwCtrlPolicyName managed object property")
_CfprVnicIpcNwTemplName_Type = SnmpAdminString
_CfprVnicIpcNwTemplName_Object = MibTableColumn
cfprVnicIpcNwTemplName = _CfprVnicIpcNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 18),
    _CfprVnicIpcNwTemplName_Type()
)
cfprVnicIpcNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcNwTemplName.setDescription("Cisco Firepower vnic:Ipc:nwTemplName managed object property")
_CfprVnicIpcOperAdaptorProfileName_Type = SnmpAdminString
_CfprVnicIpcOperAdaptorProfileName_Object = MibTableColumn
cfprVnicIpcOperAdaptorProfileName = _CfprVnicIpcOperAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 19),
    _CfprVnicIpcOperAdaptorProfileName_Type()
)
cfprVnicIpcOperAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperAdaptorProfileName.setDescription("Cisco Firepower vnic:Ipc:operAdaptorProfileName managed object property")
_CfprVnicIpcOperHostPort_Type = CfprVnicVnicOperHostPort
_CfprVnicIpcOperHostPort_Object = MibTableColumn
cfprVnicIpcOperHostPort = _CfprVnicIpcOperHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 20),
    _CfprVnicIpcOperHostPort_Type()
)
cfprVnicIpcOperHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperHostPort.setDescription("Cisco Firepower vnic:Ipc:operHostPort managed object property")
_CfprVnicIpcOperIdentPoolName_Type = SnmpAdminString
_CfprVnicIpcOperIdentPoolName_Object = MibTableColumn
cfprVnicIpcOperIdentPoolName = _CfprVnicIpcOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 21),
    _CfprVnicIpcOperIdentPoolName_Type()
)
cfprVnicIpcOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperIdentPoolName.setDescription("Cisco Firepower vnic:Ipc:operIdentPoolName managed object property")
_CfprVnicIpcOperNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicIpcOperNwCtrlPolicyName_Object = MibTableColumn
cfprVnicIpcOperNwCtrlPolicyName = _CfprVnicIpcOperNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 22),
    _CfprVnicIpcOperNwCtrlPolicyName_Type()
)
cfprVnicIpcOperNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperNwCtrlPolicyName.setDescription("Cisco Firepower vnic:Ipc:operNwCtrlPolicyName managed object property")
_CfprVnicIpcOperNwTemplName_Type = SnmpAdminString
_CfprVnicIpcOperNwTemplName_Object = MibTableColumn
cfprVnicIpcOperNwTemplName = _CfprVnicIpcOperNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 23),
    _CfprVnicIpcOperNwTemplName_Type()
)
cfprVnicIpcOperNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperNwTemplName.setDescription("Cisco Firepower vnic:Ipc:operNwTemplName managed object property")
_CfprVnicIpcOperOrder_Type = Gauge32
_CfprVnicIpcOperOrder_Object = MibTableColumn
cfprVnicIpcOperOrder = _CfprVnicIpcOperOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 24),
    _CfprVnicIpcOperOrder_Type()
)
cfprVnicIpcOperOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperOrder.setDescription("Cisco Firepower vnic:Ipc:operOrder managed object property")
_CfprVnicIpcOperPinToGroupName_Type = SnmpAdminString
_CfprVnicIpcOperPinToGroupName_Object = MibTableColumn
cfprVnicIpcOperPinToGroupName = _CfprVnicIpcOperPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 25),
    _CfprVnicIpcOperPinToGroupName_Type()
)
cfprVnicIpcOperPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperPinToGroupName.setDescription("Cisco Firepower vnic:Ipc:operPinToGroupName managed object property")
_CfprVnicIpcOperQosPolicyName_Type = SnmpAdminString
_CfprVnicIpcOperQosPolicyName_Object = MibTableColumn
cfprVnicIpcOperQosPolicyName = _CfprVnicIpcOperQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 26),
    _CfprVnicIpcOperQosPolicyName_Type()
)
cfprVnicIpcOperQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperQosPolicyName.setDescription("Cisco Firepower vnic:Ipc:operQosPolicyName managed object property")
_CfprVnicIpcOperSpeed_Type = Gauge32
_CfprVnicIpcOperSpeed_Object = MibTableColumn
cfprVnicIpcOperSpeed = _CfprVnicIpcOperSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 27),
    _CfprVnicIpcOperSpeed_Type()
)
cfprVnicIpcOperSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperSpeed.setDescription("Cisco Firepower vnic:Ipc:operSpeed managed object property")
_CfprVnicIpcOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicIpcOperStatsPolicyName_Object = MibTableColumn
cfprVnicIpcOperStatsPolicyName = _CfprVnicIpcOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 28),
    _CfprVnicIpcOperStatsPolicyName_Type()
)
cfprVnicIpcOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperStatsPolicyName.setDescription("Cisco Firepower vnic:Ipc:operStatsPolicyName managed object property")
_CfprVnicIpcOperVcon_Type = SnmpAdminString
_CfprVnicIpcOperVcon_Object = MibTableColumn
cfprVnicIpcOperVcon = _CfprVnicIpcOperVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 29),
    _CfprVnicIpcOperVcon_Type()
)
cfprVnicIpcOperVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOperVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOperVcon.setDescription("Cisco Firepower vnic:Ipc:operVcon managed object property")
_CfprVnicIpcOrder_Type = Gauge32
_CfprVnicIpcOrder_Object = MibTableColumn
cfprVnicIpcOrder = _CfprVnicIpcOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 30),
    _CfprVnicIpcOrder_Type()
)
cfprVnicIpcOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOrder.setDescription("Cisco Firepower vnic:Ipc:order managed object property")
_CfprVnicIpcOwner_Type = CfprVnicConnectionOwner
_CfprVnicIpcOwner_Object = MibTableColumn
cfprVnicIpcOwner = _CfprVnicIpcOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 31),
    _CfprVnicIpcOwner_Type()
)
cfprVnicIpcOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcOwner.setDescription("Cisco Firepower vnic:Ipc:owner managed object property")
_CfprVnicIpcPinToGroupName_Type = SnmpAdminString
_CfprVnicIpcPinToGroupName_Object = MibTableColumn
cfprVnicIpcPinToGroupName = _CfprVnicIpcPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 32),
    _CfprVnicIpcPinToGroupName_Type()
)
cfprVnicIpcPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcPinToGroupName.setDescription("Cisco Firepower vnic:Ipc:pinToGroupName managed object property")
_CfprVnicIpcQosPolicyName_Type = SnmpAdminString
_CfprVnicIpcQosPolicyName_Object = MibTableColumn
cfprVnicIpcQosPolicyName = _CfprVnicIpcQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 33),
    _CfprVnicIpcQosPolicyName_Type()
)
cfprVnicIpcQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcQosPolicyName.setDescription("Cisco Firepower vnic:Ipc:qosPolicyName managed object property")
_CfprVnicIpcStatsPolicyName_Type = SnmpAdminString
_CfprVnicIpcStatsPolicyName_Object = MibTableColumn
cfprVnicIpcStatsPolicyName = _CfprVnicIpcStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 34),
    _CfprVnicIpcStatsPolicyName_Type()
)
cfprVnicIpcStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcStatsPolicyName.setDescription("Cisco Firepower vnic:Ipc:statsPolicyName managed object property")
_CfprVnicIpcSwitchId_Type = CfprVnicEtherBaseSwitchId
_CfprVnicIpcSwitchId_Object = MibTableColumn
cfprVnicIpcSwitchId = _CfprVnicIpcSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 35),
    _CfprVnicIpcSwitchId_Type()
)
cfprVnicIpcSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcSwitchId.setDescription("Cisco Firepower vnic:Ipc:switchId managed object property")
_CfprVnicIpcType_Type = CfprVnicIpcType
_CfprVnicIpcType_Object = MibTableColumn
cfprVnicIpcType = _CfprVnicIpcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 43, 1, 36),
    _CfprVnicIpcType_Type()
)
cfprVnicIpcType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcType.setDescription("Cisco Firepower vnic:Ipc:type managed object property")
_CfprVnicIpcIfTable_Object = MibTable
cfprVnicIpcIfTable = _CfprVnicIpcIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44)
)
if mibBuilder.loadTexts:
    cfprVnicIpcIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfTable.setDescription("Cisco Firepower vnic:IpcIf managed object table")
_CfprVnicIpcIfEntry_Object = MibTableRow
cfprVnicIpcIfEntry = _CfprVnicIpcIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1)
)
cfprVnicIpcIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIpcIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIpcIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfEntry.setDescription("Entry for the cfprVnicIpcIfTable table.")
_CfprVnicIpcIfInstanceId_Type = CfprManagedObjectId
_CfprVnicIpcIfInstanceId_Object = MibTableColumn
cfprVnicIpcIfInstanceId = _CfprVnicIpcIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 1),
    _CfprVnicIpcIfInstanceId_Type()
)
cfprVnicIpcIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIpcIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIpcIfDn_Type = CfprManagedObjectDn
_CfprVnicIpcIfDn_Object = MibTableColumn
cfprVnicIpcIfDn = _CfprVnicIpcIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 2),
    _CfprVnicIpcIfDn_Type()
)
cfprVnicIpcIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfDn.setDescription("Cisco Firepower vnic:IpcIf:dn managed object property")
_CfprVnicIpcIfRn_Type = SnmpAdminString
_CfprVnicIpcIfRn_Object = MibTableColumn
cfprVnicIpcIfRn = _CfprVnicIpcIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 3),
    _CfprVnicIpcIfRn_Type()
)
cfprVnicIpcIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfRn.setDescription("Cisco Firepower vnic:IpcIf:rn managed object property")
_CfprVnicIpcIfAddr_Type = MacAddress
_CfprVnicIpcIfAddr_Object = MibTableColumn
cfprVnicIpcIfAddr = _CfprVnicIpcIfAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 4),
    _CfprVnicIpcIfAddr_Type()
)
cfprVnicIpcIfAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfAddr.setDescription("Cisco Firepower vnic:IpcIf:addr managed object property")
_CfprVnicIpcIfConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicIpcIfConfigQualifier_Object = MibTableColumn
cfprVnicIpcIfConfigQualifier = _CfprVnicIpcIfConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 5),
    _CfprVnicIpcIfConfigQualifier_Type()
)
cfprVnicIpcIfConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfConfigQualifier.setDescription("Cisco Firepower vnic:IpcIf:configQualifier managed object property")
_CfprVnicIpcIfDefaultNet_Type = TruthValue
_CfprVnicIpcIfDefaultNet_Object = MibTableColumn
cfprVnicIpcIfDefaultNet = _CfprVnicIpcIfDefaultNet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 6),
    _CfprVnicIpcIfDefaultNet_Type()
)
cfprVnicIpcIfDefaultNet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfDefaultNet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfDefaultNet.setDescription("Cisco Firepower vnic:IpcIf:defaultNet managed object property")
_CfprVnicIpcIfName_Type = SnmpAdminString
_CfprVnicIpcIfName_Object = MibTableColumn
cfprVnicIpcIfName = _CfprVnicIpcIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 7),
    _CfprVnicIpcIfName_Type()
)
cfprVnicIpcIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfName.setDescription("Cisco Firepower vnic:IpcIf:name managed object property")
_CfprVnicIpcIfOperState_Type = CfprVnicIfOperState
_CfprVnicIpcIfOperState_Object = MibTableColumn
cfprVnicIpcIfOperState = _CfprVnicIpcIfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 8),
    _CfprVnicIpcIfOperState_Type()
)
cfprVnicIpcIfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOperState.setDescription("Cisco Firepower vnic:IpcIf:operState managed object property")
_CfprVnicIpcIfOperVnetDn_Type = SnmpAdminString
_CfprVnicIpcIfOperVnetDn_Object = MibTableColumn
cfprVnicIpcIfOperVnetDn = _CfprVnicIpcIfOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 9),
    _CfprVnicIpcIfOperVnetDn_Type()
)
cfprVnicIpcIfOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOperVnetDn.setDescription("Cisco Firepower vnic:IpcIf:operVnetDn managed object property")
_CfprVnicIpcIfOperVnetName_Type = SnmpAdminString
_CfprVnicIpcIfOperVnetName_Object = MibTableColumn
cfprVnicIpcIfOperVnetName = _CfprVnicIpcIfOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 10),
    _CfprVnicIpcIfOperVnetName_Type()
)
cfprVnicIpcIfOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOperVnetName.setDescription("Cisco Firepower vnic:IpcIf:operVnetName managed object property")
_CfprVnicIpcIfOwner_Type = CfprVnicConnectionOwner
_CfprVnicIpcIfOwner_Object = MibTableColumn
cfprVnicIpcIfOwner = _CfprVnicIpcIfOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 11),
    _CfprVnicIpcIfOwner_Type()
)
cfprVnicIpcIfOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfOwner.setDescription("Cisco Firepower vnic:IpcIf:owner managed object property")
_CfprVnicIpcIfPubNwId_Type = Gauge32
_CfprVnicIpcIfPubNwId_Object = MibTableColumn
cfprVnicIpcIfPubNwId = _CfprVnicIpcIfPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 12),
    _CfprVnicIpcIfPubNwId_Type()
)
cfprVnicIpcIfPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfPubNwId.setDescription("Cisco Firepower vnic:IpcIf:pubNwId managed object property")
_CfprVnicIpcIfSharing_Type = CfprFabricVlanSharingType
_CfprVnicIpcIfSharing_Object = MibTableColumn
cfprVnicIpcIfSharing = _CfprVnicIpcIfSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 13),
    _CfprVnicIpcIfSharing_Type()
)
cfprVnicIpcIfSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfSharing.setDescription("Cisco Firepower vnic:IpcIf:sharing managed object property")
_CfprVnicIpcIfSwitchId_Type = CfprVnicL2IfSwitchId
_CfprVnicIpcIfSwitchId_Object = MibTableColumn
cfprVnicIpcIfSwitchId = _CfprVnicIpcIfSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 14),
    _CfprVnicIpcIfSwitchId_Type()
)
cfprVnicIpcIfSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfSwitchId.setDescription("Cisco Firepower vnic:IpcIf:switchId managed object property")
_CfprVnicIpcIfType_Type = CfprVnicAIpcIfType
_CfprVnicIpcIfType_Object = MibTableColumn
cfprVnicIpcIfType = _CfprVnicIpcIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 15),
    _CfprVnicIpcIfType_Type()
)
cfprVnicIpcIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfType.setDescription("Cisco Firepower vnic:IpcIf:type managed object property")
_CfprVnicIpcIfVnet_Type = Gauge32
_CfprVnicIpcIfVnet_Object = MibTableColumn
cfprVnicIpcIfVnet = _CfprVnicIpcIfVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 44, 1, 16),
    _CfprVnicIpcIfVnet_Type()
)
cfprVnicIpcIfVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIpcIfVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIpcIfVnet.setDescription("Cisco Firepower vnic:IpcIf:vnet managed object property")
_CfprVnicIqnHistoryTable_Object = MibTable
cfprVnicIqnHistoryTable = _CfprVnicIqnHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 45)
)
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryTable.setDescription("Cisco Firepower vnic:IqnHistory managed object table")
_CfprVnicIqnHistoryEntry_Object = MibTableRow
cfprVnicIqnHistoryEntry = _CfprVnicIqnHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 45, 1)
)
cfprVnicIqnHistoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicIqnHistoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryEntry.setDescription("Entry for the cfprVnicIqnHistoryTable table.")
_CfprVnicIqnHistoryInstanceId_Type = CfprManagedObjectId
_CfprVnicIqnHistoryInstanceId_Object = MibTableColumn
cfprVnicIqnHistoryInstanceId = _CfprVnicIqnHistoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 45, 1, 1),
    _CfprVnicIqnHistoryInstanceId_Type()
)
cfprVnicIqnHistoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicIqnHistoryDn_Type = CfprManagedObjectDn
_CfprVnicIqnHistoryDn_Object = MibTableColumn
cfprVnicIqnHistoryDn = _CfprVnicIqnHistoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 45, 1, 2),
    _CfprVnicIqnHistoryDn_Type()
)
cfprVnicIqnHistoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryDn.setDescription("Cisco Firepower vnic:IqnHistory:dn managed object property")
_CfprVnicIqnHistoryRn_Type = SnmpAdminString
_CfprVnicIqnHistoryRn_Object = MibTableColumn
cfprVnicIqnHistoryRn = _CfprVnicIqnHistoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 45, 1, 3),
    _CfprVnicIqnHistoryRn_Type()
)
cfprVnicIqnHistoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryRn.setDescription("Cisco Firepower vnic:IqnHistory:rn managed object property")
_CfprVnicIqnHistoryOldInitiatorName_Type = SnmpAdminString
_CfprVnicIqnHistoryOldInitiatorName_Object = MibTableColumn
cfprVnicIqnHistoryOldInitiatorName = _CfprVnicIqnHistoryOldInitiatorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 45, 1, 4),
    _CfprVnicIqnHistoryOldInitiatorName_Type()
)
cfprVnicIqnHistoryOldInitiatorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryOldInitiatorName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicIqnHistoryOldInitiatorName.setDescription("Cisco Firepower vnic:IqnHistory:oldInitiatorName managed object property")
_CfprVnicLanConnPolicyTable_Object = MibTable
cfprVnicLanConnPolicyTable = _CfprVnicLanConnPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46)
)
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyTable.setDescription("Cisco Firepower vnic:LanConnPolicy managed object table")
_CfprVnicLanConnPolicyEntry_Object = MibTableRow
cfprVnicLanConnPolicyEntry = _CfprVnicLanConnPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1)
)
cfprVnicLanConnPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicLanConnPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyEntry.setDescription("Entry for the cfprVnicLanConnPolicyTable table.")
_CfprVnicLanConnPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicLanConnPolicyInstanceId_Object = MibTableColumn
cfprVnicLanConnPolicyInstanceId = _CfprVnicLanConnPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 1),
    _CfprVnicLanConnPolicyInstanceId_Type()
)
cfprVnicLanConnPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicLanConnPolicyDn_Type = CfprManagedObjectDn
_CfprVnicLanConnPolicyDn_Object = MibTableColumn
cfprVnicLanConnPolicyDn = _CfprVnicLanConnPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 2),
    _CfprVnicLanConnPolicyDn_Type()
)
cfprVnicLanConnPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyDn.setDescription("Cisco Firepower vnic:LanConnPolicy:dn managed object property")
_CfprVnicLanConnPolicyRn_Type = SnmpAdminString
_CfprVnicLanConnPolicyRn_Object = MibTableColumn
cfprVnicLanConnPolicyRn = _CfprVnicLanConnPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 3),
    _CfprVnicLanConnPolicyRn_Type()
)
cfprVnicLanConnPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyRn.setDescription("Cisco Firepower vnic:LanConnPolicy:rn managed object property")
_CfprVnicLanConnPolicyDescr_Type = SnmpAdminString
_CfprVnicLanConnPolicyDescr_Object = MibTableColumn
cfprVnicLanConnPolicyDescr = _CfprVnicLanConnPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 4),
    _CfprVnicLanConnPolicyDescr_Type()
)
cfprVnicLanConnPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyDescr.setDescription("Cisco Firepower vnic:LanConnPolicy:descr managed object property")
_CfprVnicLanConnPolicyFltAggr_Type = Unsigned64
_CfprVnicLanConnPolicyFltAggr_Object = MibTableColumn
cfprVnicLanConnPolicyFltAggr = _CfprVnicLanConnPolicyFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 5),
    _CfprVnicLanConnPolicyFltAggr_Type()
)
cfprVnicLanConnPolicyFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyFltAggr.setDescription("Cisco Firepower vnic:LanConnPolicy:fltAggr managed object property")
_CfprVnicLanConnPolicyIntId_Type = SnmpAdminString
_CfprVnicLanConnPolicyIntId_Object = MibTableColumn
cfprVnicLanConnPolicyIntId = _CfprVnicLanConnPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 6),
    _CfprVnicLanConnPolicyIntId_Type()
)
cfprVnicLanConnPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyIntId.setDescription("Cisco Firepower vnic:LanConnPolicy:intId managed object property")
_CfprVnicLanConnPolicyName_Type = SnmpAdminString
_CfprVnicLanConnPolicyName_Object = MibTableColumn
cfprVnicLanConnPolicyName = _CfprVnicLanConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 7),
    _CfprVnicLanConnPolicyName_Type()
)
cfprVnicLanConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyName.setDescription("Cisco Firepower vnic:LanConnPolicy:name managed object property")
_CfprVnicLanConnPolicyPolicyLevel_Type = Gauge32
_CfprVnicLanConnPolicyPolicyLevel_Object = MibTableColumn
cfprVnicLanConnPolicyPolicyLevel = _CfprVnicLanConnPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 8),
    _CfprVnicLanConnPolicyPolicyLevel_Type()
)
cfprVnicLanConnPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyPolicyLevel.setDescription("Cisco Firepower vnic:LanConnPolicy:policyLevel managed object property")
_CfprVnicLanConnPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicLanConnPolicyPolicyOwner_Object = MibTableColumn
cfprVnicLanConnPolicyPolicyOwner = _CfprVnicLanConnPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 46, 1, 9),
    _CfprVnicLanConnPolicyPolicyOwner_Type()
)
cfprVnicLanConnPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnPolicyPolicyOwner.setDescription("Cisco Firepower vnic:LanConnPolicy:policyOwner managed object property")
_CfprVnicLanConnTemplTable_Object = MibTable
cfprVnicLanConnTemplTable = _CfprVnicLanConnTemplTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47)
)
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplTable.setDescription("Cisco Firepower vnic:LanConnTempl managed object table")
_CfprVnicLanConnTemplEntry_Object = MibTableRow
cfprVnicLanConnTemplEntry = _CfprVnicLanConnTemplEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1)
)
cfprVnicLanConnTemplEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicLanConnTemplInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplEntry.setDescription("Entry for the cfprVnicLanConnTemplTable table.")
_CfprVnicLanConnTemplInstanceId_Type = CfprManagedObjectId
_CfprVnicLanConnTemplInstanceId_Object = MibTableColumn
cfprVnicLanConnTemplInstanceId = _CfprVnicLanConnTemplInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 1),
    _CfprVnicLanConnTemplInstanceId_Type()
)
cfprVnicLanConnTemplInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicLanConnTemplDn_Type = CfprManagedObjectDn
_CfprVnicLanConnTemplDn_Object = MibTableColumn
cfprVnicLanConnTemplDn = _CfprVnicLanConnTemplDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 2),
    _CfprVnicLanConnTemplDn_Type()
)
cfprVnicLanConnTemplDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplDn.setDescription("Cisco Firepower vnic:LanConnTempl:dn managed object property")
_CfprVnicLanConnTemplRn_Type = SnmpAdminString
_CfprVnicLanConnTemplRn_Object = MibTableColumn
cfprVnicLanConnTemplRn = _CfprVnicLanConnTemplRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 3),
    _CfprVnicLanConnTemplRn_Type()
)
cfprVnicLanConnTemplRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplRn.setDescription("Cisco Firepower vnic:LanConnTempl:rn managed object property")
_CfprVnicLanConnTemplDescr_Type = SnmpAdminString
_CfprVnicLanConnTemplDescr_Object = MibTableColumn
cfprVnicLanConnTemplDescr = _CfprVnicLanConnTemplDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 4),
    _CfprVnicLanConnTemplDescr_Type()
)
cfprVnicLanConnTemplDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplDescr.setDescription("Cisco Firepower vnic:LanConnTempl:descr managed object property")
_CfprVnicLanConnTemplIdentPoolName_Type = SnmpAdminString
_CfprVnicLanConnTemplIdentPoolName_Object = MibTableColumn
cfprVnicLanConnTemplIdentPoolName = _CfprVnicLanConnTemplIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 5),
    _CfprVnicLanConnTemplIdentPoolName_Type()
)
cfprVnicLanConnTemplIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplIdentPoolName.setDescription("Cisco Firepower vnic:LanConnTempl:identPoolName managed object property")
_CfprVnicLanConnTemplIntId_Type = SnmpAdminString
_CfprVnicLanConnTemplIntId_Object = MibTableColumn
cfprVnicLanConnTemplIntId = _CfprVnicLanConnTemplIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 6),
    _CfprVnicLanConnTemplIntId_Type()
)
cfprVnicLanConnTemplIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplIntId.setDescription("Cisco Firepower vnic:LanConnTempl:intId managed object property")
_CfprVnicLanConnTemplMtu_Type = Gauge32
_CfprVnicLanConnTemplMtu_Object = MibTableColumn
cfprVnicLanConnTemplMtu = _CfprVnicLanConnTemplMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 7),
    _CfprVnicLanConnTemplMtu_Type()
)
cfprVnicLanConnTemplMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplMtu.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplMtu.setDescription("Cisco Firepower vnic:LanConnTempl:mtu managed object property")
_CfprVnicLanConnTemplName_Type = SnmpAdminString
_CfprVnicLanConnTemplName_Object = MibTableColumn
cfprVnicLanConnTemplName = _CfprVnicLanConnTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 8),
    _CfprVnicLanConnTemplName_Type()
)
cfprVnicLanConnTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplName.setDescription("Cisco Firepower vnic:LanConnTempl:name managed object property")
_CfprVnicLanConnTemplNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicLanConnTemplNwCtrlPolicyName_Object = MibTableColumn
cfprVnicLanConnTemplNwCtrlPolicyName = _CfprVnicLanConnTemplNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 9),
    _CfprVnicLanConnTemplNwCtrlPolicyName_Type()
)
cfprVnicLanConnTemplNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplNwCtrlPolicyName.setDescription("Cisco Firepower vnic:LanConnTempl:nwCtrlPolicyName managed object property")
_CfprVnicLanConnTemplOperIdentPoolName_Type = SnmpAdminString
_CfprVnicLanConnTemplOperIdentPoolName_Object = MibTableColumn
cfprVnicLanConnTemplOperIdentPoolName = _CfprVnicLanConnTemplOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 10),
    _CfprVnicLanConnTemplOperIdentPoolName_Type()
)
cfprVnicLanConnTemplOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperIdentPoolName.setDescription("Cisco Firepower vnic:LanConnTempl:operIdentPoolName managed object property")
_CfprVnicLanConnTemplOperNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicLanConnTemplOperNwCtrlPolicyName_Object = MibTableColumn
cfprVnicLanConnTemplOperNwCtrlPolicyName = _CfprVnicLanConnTemplOperNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 11),
    _CfprVnicLanConnTemplOperNwCtrlPolicyName_Type()
)
cfprVnicLanConnTemplOperNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperNwCtrlPolicyName.setDescription("Cisco Firepower vnic:LanConnTempl:operNwCtrlPolicyName managed object property")
_CfprVnicLanConnTemplOperQosPolicyName_Type = SnmpAdminString
_CfprVnicLanConnTemplOperQosPolicyName_Object = MibTableColumn
cfprVnicLanConnTemplOperQosPolicyName = _CfprVnicLanConnTemplOperQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 12),
    _CfprVnicLanConnTemplOperQosPolicyName_Type()
)
cfprVnicLanConnTemplOperQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperQosPolicyName.setDescription("Cisco Firepower vnic:LanConnTempl:operQosPolicyName managed object property")
_CfprVnicLanConnTemplOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicLanConnTemplOperStatsPolicyName_Object = MibTableColumn
cfprVnicLanConnTemplOperStatsPolicyName = _CfprVnicLanConnTemplOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 13),
    _CfprVnicLanConnTemplOperStatsPolicyName_Type()
)
cfprVnicLanConnTemplOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplOperStatsPolicyName.setDescription("Cisco Firepower vnic:LanConnTempl:operStatsPolicyName managed object property")
_CfprVnicLanConnTemplPinToGroupName_Type = SnmpAdminString
_CfprVnicLanConnTemplPinToGroupName_Object = MibTableColumn
cfprVnicLanConnTemplPinToGroupName = _CfprVnicLanConnTemplPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 14),
    _CfprVnicLanConnTemplPinToGroupName_Type()
)
cfprVnicLanConnTemplPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplPinToGroupName.setDescription("Cisco Firepower vnic:LanConnTempl:pinToGroupName managed object property")
_CfprVnicLanConnTemplPolicyLevel_Type = Gauge32
_CfprVnicLanConnTemplPolicyLevel_Object = MibTableColumn
cfprVnicLanConnTemplPolicyLevel = _CfprVnicLanConnTemplPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 15),
    _CfprVnicLanConnTemplPolicyLevel_Type()
)
cfprVnicLanConnTemplPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplPolicyLevel.setDescription("Cisco Firepower vnic:LanConnTempl:policyLevel managed object property")
_CfprVnicLanConnTemplPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicLanConnTemplPolicyOwner_Object = MibTableColumn
cfprVnicLanConnTemplPolicyOwner = _CfprVnicLanConnTemplPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 16),
    _CfprVnicLanConnTemplPolicyOwner_Type()
)
cfprVnicLanConnTemplPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplPolicyOwner.setDescription("Cisco Firepower vnic:LanConnTempl:policyOwner managed object property")
_CfprVnicLanConnTemplQosPolicyName_Type = SnmpAdminString
_CfprVnicLanConnTemplQosPolicyName_Object = MibTableColumn
cfprVnicLanConnTemplQosPolicyName = _CfprVnicLanConnTemplQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 17),
    _CfprVnicLanConnTemplQosPolicyName_Type()
)
cfprVnicLanConnTemplQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplQosPolicyName.setDescription("Cisco Firepower vnic:LanConnTempl:qosPolicyName managed object property")
_CfprVnicLanConnTemplStatsPolicyName_Type = SnmpAdminString
_CfprVnicLanConnTemplStatsPolicyName_Object = MibTableColumn
cfprVnicLanConnTemplStatsPolicyName = _CfprVnicLanConnTemplStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 18),
    _CfprVnicLanConnTemplStatsPolicyName_Type()
)
cfprVnicLanConnTemplStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplStatsPolicyName.setDescription("Cisco Firepower vnic:LanConnTempl:statsPolicyName managed object property")
_CfprVnicLanConnTemplSwitchId_Type = CfprVnicLanConnTemplSwitchId
_CfprVnicLanConnTemplSwitchId_Object = MibTableColumn
cfprVnicLanConnTemplSwitchId = _CfprVnicLanConnTemplSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 19),
    _CfprVnicLanConnTemplSwitchId_Type()
)
cfprVnicLanConnTemplSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplSwitchId.setDescription("Cisco Firepower vnic:LanConnTempl:switchId managed object property")
_CfprVnicLanConnTemplTarget_Type = CfprVnicTemplateTarget
_CfprVnicLanConnTemplTarget_Object = MibTableColumn
cfprVnicLanConnTemplTarget = _CfprVnicLanConnTemplTarget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 20),
    _CfprVnicLanConnTemplTarget_Type()
)
cfprVnicLanConnTemplTarget.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplTarget.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplTarget.setDescription("Cisco Firepower vnic:LanConnTempl:target managed object property")
_CfprVnicLanConnTemplTemplType_Type = CfprVnicTemplateType
_CfprVnicLanConnTemplTemplType_Object = MibTableColumn
cfprVnicLanConnTemplTemplType = _CfprVnicLanConnTemplTemplType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 47, 1, 21),
    _CfprVnicLanConnTemplTemplType_Type()
)
cfprVnicLanConnTemplTemplType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplTemplType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLanConnTemplTemplType.setDescription("Cisco Firepower vnic:LanConnTempl:templType managed object property")
_CfprVnicLifVlanTable_Object = MibTable
cfprVnicLifVlanTable = _CfprVnicLifVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48)
)
if mibBuilder.loadTexts:
    cfprVnicLifVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanTable.setDescription("Cisco Firepower vnic:LifVlan managed object table")
_CfprVnicLifVlanEntry_Object = MibTableRow
cfprVnicLifVlanEntry = _CfprVnicLifVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1)
)
cfprVnicLifVlanEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicLifVlanInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicLifVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanEntry.setDescription("Entry for the cfprVnicLifVlanTable table.")
_CfprVnicLifVlanInstanceId_Type = CfprManagedObjectId
_CfprVnicLifVlanInstanceId_Object = MibTableColumn
cfprVnicLifVlanInstanceId = _CfprVnicLifVlanInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 1),
    _CfprVnicLifVlanInstanceId_Type()
)
cfprVnicLifVlanInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicLifVlanInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicLifVlanDn_Type = CfprManagedObjectDn
_CfprVnicLifVlanDn_Object = MibTableColumn
cfprVnicLifVlanDn = _CfprVnicLifVlanDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 2),
    _CfprVnicLifVlanDn_Type()
)
cfprVnicLifVlanDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanDn.setDescription("Cisco Firepower vnic:LifVlan:dn managed object property")
_CfprVnicLifVlanRn_Type = SnmpAdminString
_CfprVnicLifVlanRn_Object = MibTableColumn
cfprVnicLifVlanRn = _CfprVnicLifVlanRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 3),
    _CfprVnicLifVlanRn_Type()
)
cfprVnicLifVlanRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanRn.setDescription("Cisco Firepower vnic:LifVlan:rn managed object property")
_CfprVnicLifVlanAddr_Type = MacAddress
_CfprVnicLifVlanAddr_Object = MibTableColumn
cfprVnicLifVlanAddr = _CfprVnicLifVlanAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 4),
    _CfprVnicLifVlanAddr_Type()
)
cfprVnicLifVlanAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanAddr.setDescription("Cisco Firepower vnic:LifVlan:addr managed object property")
_CfprVnicLifVlanConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicLifVlanConfigQualifier_Object = MibTableColumn
cfprVnicLifVlanConfigQualifier = _CfprVnicLifVlanConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 5),
    _CfprVnicLifVlanConfigQualifier_Type()
)
cfprVnicLifVlanConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanConfigQualifier.setDescription("Cisco Firepower vnic:LifVlan:configQualifier managed object property")
_CfprVnicLifVlanDefaultNet_Type = TruthValue
_CfprVnicLifVlanDefaultNet_Object = MibTableColumn
cfprVnicLifVlanDefaultNet = _CfprVnicLifVlanDefaultNet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 6),
    _CfprVnicLifVlanDefaultNet_Type()
)
cfprVnicLifVlanDefaultNet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanDefaultNet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanDefaultNet.setDescription("Cisco Firepower vnic:LifVlan:defaultNet managed object property")
_CfprVnicLifVlanName_Type = SnmpAdminString
_CfprVnicLifVlanName_Object = MibTableColumn
cfprVnicLifVlanName = _CfprVnicLifVlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 7),
    _CfprVnicLifVlanName_Type()
)
cfprVnicLifVlanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanName.setDescription("Cisco Firepower vnic:LifVlan:name managed object property")
_CfprVnicLifVlanOperState_Type = CfprVnicIfOperState
_CfprVnicLifVlanOperState_Object = MibTableColumn
cfprVnicLifVlanOperState = _CfprVnicLifVlanOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 8),
    _CfprVnicLifVlanOperState_Type()
)
cfprVnicLifVlanOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOperState.setDescription("Cisco Firepower vnic:LifVlan:operState managed object property")
_CfprVnicLifVlanOperVnetDn_Type = SnmpAdminString
_CfprVnicLifVlanOperVnetDn_Object = MibTableColumn
cfprVnicLifVlanOperVnetDn = _CfprVnicLifVlanOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 9),
    _CfprVnicLifVlanOperVnetDn_Type()
)
cfprVnicLifVlanOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOperVnetDn.setDescription("Cisco Firepower vnic:LifVlan:operVnetDn managed object property")
_CfprVnicLifVlanOperVnetName_Type = SnmpAdminString
_CfprVnicLifVlanOperVnetName_Object = MibTableColumn
cfprVnicLifVlanOperVnetName = _CfprVnicLifVlanOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 10),
    _CfprVnicLifVlanOperVnetName_Type()
)
cfprVnicLifVlanOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOperVnetName.setDescription("Cisco Firepower vnic:LifVlan:operVnetName managed object property")
_CfprVnicLifVlanOwner_Type = CfprVnicConnectionOwner
_CfprVnicLifVlanOwner_Object = MibTableColumn
cfprVnicLifVlanOwner = _CfprVnicLifVlanOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 11),
    _CfprVnicLifVlanOwner_Type()
)
cfprVnicLifVlanOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanOwner.setDescription("Cisco Firepower vnic:LifVlan:owner managed object property")
_CfprVnicLifVlanPubNwId_Type = Gauge32
_CfprVnicLifVlanPubNwId_Object = MibTableColumn
cfprVnicLifVlanPubNwId = _CfprVnicLifVlanPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 12),
    _CfprVnicLifVlanPubNwId_Type()
)
cfprVnicLifVlanPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanPubNwId.setDescription("Cisco Firepower vnic:LifVlan:pubNwId managed object property")
_CfprVnicLifVlanSharing_Type = CfprFabricVlanSharingType
_CfprVnicLifVlanSharing_Object = MibTableColumn
cfprVnicLifVlanSharing = _CfprVnicLifVlanSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 13),
    _CfprVnicLifVlanSharing_Type()
)
cfprVnicLifVlanSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanSharing.setDescription("Cisco Firepower vnic:LifVlan:sharing managed object property")
_CfprVnicLifVlanSwitchId_Type = CfprVnicL2IfSwitchId
_CfprVnicLifVlanSwitchId_Object = MibTableColumn
cfprVnicLifVlanSwitchId = _CfprVnicLifVlanSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 14),
    _CfprVnicLifVlanSwitchId_Type()
)
cfprVnicLifVlanSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanSwitchId.setDescription("Cisco Firepower vnic:LifVlan:switchId managed object property")
_CfprVnicLifVlanType_Type = CfprVnicAEtherIfType
_CfprVnicLifVlanType_Object = MibTableColumn
cfprVnicLifVlanType = _CfprVnicLifVlanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 15),
    _CfprVnicLifVlanType_Type()
)
cfprVnicLifVlanType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanType.setDescription("Cisco Firepower vnic:LifVlan:type managed object property")
_CfprVnicLifVlanVnet_Type = Gauge32
_CfprVnicLifVlanVnet_Object = MibTableColumn
cfprVnicLifVlanVnet = _CfprVnicLifVlanVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 48, 1, 16),
    _CfprVnicLifVlanVnet_Type()
)
cfprVnicLifVlanVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVlanVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVlanVnet.setDescription("Cisco Firepower vnic:LifVlan:vnet managed object property")
_CfprVnicLifVsanTable_Object = MibTable
cfprVnicLifVsanTable = _CfprVnicLifVsanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49)
)
if mibBuilder.loadTexts:
    cfprVnicLifVsanTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanTable.setDescription("Cisco Firepower vnic:LifVsan managed object table")
_CfprVnicLifVsanEntry_Object = MibTableRow
cfprVnicLifVsanEntry = _CfprVnicLifVsanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1)
)
cfprVnicLifVsanEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicLifVsanInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicLifVsanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanEntry.setDescription("Entry for the cfprVnicLifVsanTable table.")
_CfprVnicLifVsanInstanceId_Type = CfprManagedObjectId
_CfprVnicLifVsanInstanceId_Object = MibTableColumn
cfprVnicLifVsanInstanceId = _CfprVnicLifVsanInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 1),
    _CfprVnicLifVsanInstanceId_Type()
)
cfprVnicLifVsanInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicLifVsanInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicLifVsanDn_Type = CfprManagedObjectDn
_CfprVnicLifVsanDn_Object = MibTableColumn
cfprVnicLifVsanDn = _CfprVnicLifVsanDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 2),
    _CfprVnicLifVsanDn_Type()
)
cfprVnicLifVsanDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanDn.setDescription("Cisco Firepower vnic:LifVsan:dn managed object property")
_CfprVnicLifVsanRn_Type = SnmpAdminString
_CfprVnicLifVsanRn_Object = MibTableColumn
cfprVnicLifVsanRn = _CfprVnicLifVsanRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 3),
    _CfprVnicLifVsanRn_Type()
)
cfprVnicLifVsanRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanRn.setDescription("Cisco Firepower vnic:LifVsan:rn managed object property")
_CfprVnicLifVsanConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicLifVsanConfigQualifier_Object = MibTableColumn
cfprVnicLifVsanConfigQualifier = _CfprVnicLifVsanConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 4),
    _CfprVnicLifVsanConfigQualifier_Type()
)
cfprVnicLifVsanConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanConfigQualifier.setDescription("Cisco Firepower vnic:LifVsan:configQualifier managed object property")
_CfprVnicLifVsanInitiator_Type = Unsigned64
_CfprVnicLifVsanInitiator_Object = MibTableColumn
cfprVnicLifVsanInitiator = _CfprVnicLifVsanInitiator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 5),
    _CfprVnicLifVsanInitiator_Type()
)
cfprVnicLifVsanInitiator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanInitiator.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanInitiator.setDescription("Cisco Firepower vnic:LifVsan:initiator managed object property")
_CfprVnicLifVsanName_Type = SnmpAdminString
_CfprVnicLifVsanName_Object = MibTableColumn
cfprVnicLifVsanName = _CfprVnicLifVsanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 6),
    _CfprVnicLifVsanName_Type()
)
cfprVnicLifVsanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanName.setDescription("Cisco Firepower vnic:LifVsan:name managed object property")
_CfprVnicLifVsanOperState_Type = CfprVnicIfOperState
_CfprVnicLifVsanOperState_Object = MibTableColumn
cfprVnicLifVsanOperState = _CfprVnicLifVsanOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 7),
    _CfprVnicLifVsanOperState_Type()
)
cfprVnicLifVsanOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOperState.setDescription("Cisco Firepower vnic:LifVsan:operState managed object property")
_CfprVnicLifVsanOperVnetDn_Type = SnmpAdminString
_CfprVnicLifVsanOperVnetDn_Object = MibTableColumn
cfprVnicLifVsanOperVnetDn = _CfprVnicLifVsanOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 8),
    _CfprVnicLifVsanOperVnetDn_Type()
)
cfprVnicLifVsanOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOperVnetDn.setDescription("Cisco Firepower vnic:LifVsan:operVnetDn managed object property")
_CfprVnicLifVsanOperVnetName_Type = SnmpAdminString
_CfprVnicLifVsanOperVnetName_Object = MibTableColumn
cfprVnicLifVsanOperVnetName = _CfprVnicLifVsanOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 9),
    _CfprVnicLifVsanOperVnetName_Type()
)
cfprVnicLifVsanOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOperVnetName.setDescription("Cisco Firepower vnic:LifVsan:operVnetName managed object property")
_CfprVnicLifVsanOwner_Type = CfprVnicConnectionOwner
_CfprVnicLifVsanOwner_Object = MibTableColumn
cfprVnicLifVsanOwner = _CfprVnicLifVsanOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 10),
    _CfprVnicLifVsanOwner_Type()
)
cfprVnicLifVsanOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanOwner.setDescription("Cisco Firepower vnic:LifVsan:owner managed object property")
_CfprVnicLifVsanPubNwId_Type = Gauge32
_CfprVnicLifVsanPubNwId_Object = MibTableColumn
cfprVnicLifVsanPubNwId = _CfprVnicLifVsanPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 11),
    _CfprVnicLifVsanPubNwId_Type()
)
cfprVnicLifVsanPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanPubNwId.setDescription("Cisco Firepower vnic:LifVsan:pubNwId managed object property")
_CfprVnicLifVsanSharing_Type = CfprFabricVlanSharingType
_CfprVnicLifVsanSharing_Object = MibTableColumn
cfprVnicLifVsanSharing = _CfprVnicLifVsanSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 12),
    _CfprVnicLifVsanSharing_Type()
)
cfprVnicLifVsanSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanSharing.setDescription("Cisco Firepower vnic:LifVsan:sharing managed object property")
_CfprVnicLifVsanSwitchId_Type = CfprVnicL2IfSwitchId
_CfprVnicLifVsanSwitchId_Object = MibTableColumn
cfprVnicLifVsanSwitchId = _CfprVnicLifVsanSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 13),
    _CfprVnicLifVsanSwitchId_Type()
)
cfprVnicLifVsanSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanSwitchId.setDescription("Cisco Firepower vnic:LifVsan:switchId managed object property")
_CfprVnicLifVsanType_Type = CfprVnicAFcIfType
_CfprVnicLifVsanType_Object = MibTableColumn
cfprVnicLifVsanType = _CfprVnicLifVsanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 14),
    _CfprVnicLifVsanType_Type()
)
cfprVnicLifVsanType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanType.setDescription("Cisco Firepower vnic:LifVsan:type managed object property")
_CfprVnicLifVsanVnet_Type = Gauge32
_CfprVnicLifVsanVnet_Object = MibTableColumn
cfprVnicLifVsanVnet = _CfprVnicLifVsanVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 49, 1, 15),
    _CfprVnicLifVsanVnet_Type()
)
cfprVnicLifVsanVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLifVsanVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLifVsanVnet.setDescription("Cisco Firepower vnic:LifVsan:vnet managed object property")
_CfprVnicLunTable_Object = MibTable
cfprVnicLunTable = _CfprVnicLunTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 50)
)
if mibBuilder.loadTexts:
    cfprVnicLunTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLunTable.setDescription("Cisco Firepower vnic:Lun managed object table")
_CfprVnicLunEntry_Object = MibTableRow
cfprVnicLunEntry = _CfprVnicLunEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 50, 1)
)
cfprVnicLunEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicLunInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicLunEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLunEntry.setDescription("Entry for the cfprVnicLunTable table.")
_CfprVnicLunInstanceId_Type = CfprManagedObjectId
_CfprVnicLunInstanceId_Object = MibTableColumn
cfprVnicLunInstanceId = _CfprVnicLunInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 50, 1, 1),
    _CfprVnicLunInstanceId_Type()
)
cfprVnicLunInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicLunInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLunInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicLunDn_Type = CfprManagedObjectDn
_CfprVnicLunDn_Object = MibTableColumn
cfprVnicLunDn = _CfprVnicLunDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 50, 1, 2),
    _CfprVnicLunDn_Type()
)
cfprVnicLunDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLunDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLunDn.setDescription("Cisco Firepower vnic:Lun:dn managed object property")
_CfprVnicLunRn_Type = SnmpAdminString
_CfprVnicLunRn_Object = MibTableColumn
cfprVnicLunRn = _CfprVnicLunRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 50, 1, 3),
    _CfprVnicLunRn_Type()
)
cfprVnicLunRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLunRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLunRn.setDescription("Cisco Firepower vnic:Lun:rn managed object property")
_CfprVnicLunBootable_Type = TruthValue
_CfprVnicLunBootable_Object = MibTableColumn
cfprVnicLunBootable = _CfprVnicLunBootable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 50, 1, 4),
    _CfprVnicLunBootable_Type()
)
cfprVnicLunBootable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLunBootable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLunBootable.setDescription("Cisco Firepower vnic:Lun:bootable managed object property")
_CfprVnicLunId_Type = CfprVnicLunId
_CfprVnicLunId_Object = MibTableColumn
cfprVnicLunId = _CfprVnicLunId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 50, 1, 5),
    _CfprVnicLunId_Type()
)
cfprVnicLunId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicLunId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicLunId.setDescription("Cisco Firepower vnic:Lun:id managed object property")
_CfprVnicMacHistoryTable_Object = MibTable
cfprVnicMacHistoryTable = _CfprVnicMacHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 51)
)
if mibBuilder.loadTexts:
    cfprVnicMacHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryTable.setDescription("Cisco Firepower vnic:MacHistory managed object table")
_CfprVnicMacHistoryEntry_Object = MibTableRow
cfprVnicMacHistoryEntry = _CfprVnicMacHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 51, 1)
)
cfprVnicMacHistoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicMacHistoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicMacHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryEntry.setDescription("Entry for the cfprVnicMacHistoryTable table.")
_CfprVnicMacHistoryInstanceId_Type = CfprManagedObjectId
_CfprVnicMacHistoryInstanceId_Object = MibTableColumn
cfprVnicMacHistoryInstanceId = _CfprVnicMacHistoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 51, 1, 1),
    _CfprVnicMacHistoryInstanceId_Type()
)
cfprVnicMacHistoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicMacHistoryDn_Type = CfprManagedObjectDn
_CfprVnicMacHistoryDn_Object = MibTableColumn
cfprVnicMacHistoryDn = _CfprVnicMacHistoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 51, 1, 2),
    _CfprVnicMacHistoryDn_Type()
)
cfprVnicMacHistoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryDn.setDescription("Cisco Firepower vnic:MacHistory:dn managed object property")
_CfprVnicMacHistoryRn_Type = SnmpAdminString
_CfprVnicMacHistoryRn_Object = MibTableColumn
cfprVnicMacHistoryRn = _CfprVnicMacHistoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 51, 1, 3),
    _CfprVnicMacHistoryRn_Type()
)
cfprVnicMacHistoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryRn.setDescription("Cisco Firepower vnic:MacHistory:rn managed object property")
_CfprVnicMacHistoryOldaddr_Type = MacAddress
_CfprVnicMacHistoryOldaddr_Object = MibTableColumn
cfprVnicMacHistoryOldaddr = _CfprVnicMacHistoryOldaddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 51, 1, 4),
    _CfprVnicMacHistoryOldaddr_Type()
)
cfprVnicMacHistoryOldaddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryOldaddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicMacHistoryOldaddr.setDescription("Cisco Firepower vnic:MacHistory:oldaddr managed object property")
_CfprVnicOProfileAliasTable_Object = MibTable
cfprVnicOProfileAliasTable = _CfprVnicOProfileAliasTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52)
)
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasTable.setDescription("Cisco Firepower vnic:OProfileAlias managed object table")
_CfprVnicOProfileAliasEntry_Object = MibTableRow
cfprVnicOProfileAliasEntry = _CfprVnicOProfileAliasEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1)
)
cfprVnicOProfileAliasEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicOProfileAliasInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasEntry.setDescription("Entry for the cfprVnicOProfileAliasTable table.")
_CfprVnicOProfileAliasInstanceId_Type = CfprManagedObjectId
_CfprVnicOProfileAliasInstanceId_Object = MibTableColumn
cfprVnicOProfileAliasInstanceId = _CfprVnicOProfileAliasInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1, 1),
    _CfprVnicOProfileAliasInstanceId_Type()
)
cfprVnicOProfileAliasInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicOProfileAliasDn_Type = CfprManagedObjectDn
_CfprVnicOProfileAliasDn_Object = MibTableColumn
cfprVnicOProfileAliasDn = _CfprVnicOProfileAliasDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1, 2),
    _CfprVnicOProfileAliasDn_Type()
)
cfprVnicOProfileAliasDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasDn.setDescription("Cisco Firepower vnic:OProfileAlias:dn managed object property")
_CfprVnicOProfileAliasRn_Type = SnmpAdminString
_CfprVnicOProfileAliasRn_Object = MibTableColumn
cfprVnicOProfileAliasRn = _CfprVnicOProfileAliasRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1, 3),
    _CfprVnicOProfileAliasRn_Type()
)
cfprVnicOProfileAliasRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasRn.setDescription("Cisco Firepower vnic:OProfileAlias:rn managed object property")
_CfprVnicOProfileAliasAlias_Type = SnmpAdminString
_CfprVnicOProfileAliasAlias_Object = MibTableColumn
cfprVnicOProfileAliasAlias = _CfprVnicOProfileAliasAlias_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1, 4),
    _CfprVnicOProfileAliasAlias_Type()
)
cfprVnicOProfileAliasAlias.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasAlias.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasAlias.setDescription("Cisco Firepower vnic:OProfileAlias:alias managed object property")
_CfprVnicOProfileAliasMgmtPlane_Type = CfprVmMgmtPlane
_CfprVnicOProfileAliasMgmtPlane_Object = MibTableColumn
cfprVnicOProfileAliasMgmtPlane = _CfprVnicOProfileAliasMgmtPlane_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1, 5),
    _CfprVnicOProfileAliasMgmtPlane_Type()
)
cfprVnicOProfileAliasMgmtPlane.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasMgmtPlane.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasMgmtPlane.setDescription("Cisco Firepower vnic:OProfileAlias:mgmtPlane managed object property")
_CfprVnicOProfileAliasVSwitchId_Type = SnmpAdminString
_CfprVnicOProfileAliasVSwitchId_Object = MibTableColumn
cfprVnicOProfileAliasVSwitchId = _CfprVnicOProfileAliasVSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1, 6),
    _CfprVnicOProfileAliasVSwitchId_Type()
)
cfprVnicOProfileAliasVSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasVSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasVSwitchId.setDescription("Cisco Firepower vnic:OProfileAlias:vSwitchId managed object property")
_CfprVnicOProfileAliasVSwitchName_Type = SnmpAdminString
_CfprVnicOProfileAliasVSwitchName_Object = MibTableColumn
cfprVnicOProfileAliasVSwitchName = _CfprVnicOProfileAliasVSwitchName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 52, 1, 7),
    _CfprVnicOProfileAliasVSwitchName_Type()
)
cfprVnicOProfileAliasVSwitchName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasVSwitchName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicOProfileAliasVSwitchName.setDescription("Cisco Firepower vnic:OProfileAlias:vSwitchName managed object property")
_CfprVnicProfileTable_Object = MibTable
cfprVnicProfileTable = _CfprVnicProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53)
)
if mibBuilder.loadTexts:
    cfprVnicProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileTable.setDescription("Cisco Firepower vnic:Profile managed object table")
_CfprVnicProfileEntry_Object = MibTableRow
cfprVnicProfileEntry = _CfprVnicProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1)
)
cfprVnicProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileEntry.setDescription("Entry for the cfprVnicProfileTable table.")
_CfprVnicProfileInstanceId_Type = CfprManagedObjectId
_CfprVnicProfileInstanceId_Object = MibTableColumn
cfprVnicProfileInstanceId = _CfprVnicProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 1),
    _CfprVnicProfileInstanceId_Type()
)
cfprVnicProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicProfileDn_Type = CfprManagedObjectDn
_CfprVnicProfileDn_Object = MibTableColumn
cfprVnicProfileDn = _CfprVnicProfileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 2),
    _CfprVnicProfileDn_Type()
)
cfprVnicProfileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileDn.setDescription("Cisco Firepower vnic:Profile:dn managed object property")
_CfprVnicProfileRn_Type = SnmpAdminString
_CfprVnicProfileRn_Object = MibTableColumn
cfprVnicProfileRn = _CfprVnicProfileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 3),
    _CfprVnicProfileRn_Type()
)
cfprVnicProfileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRn.setDescription("Cisco Firepower vnic:Profile:rn managed object property")
_CfprVnicProfileCdp_Type = CfprNwctrlAdminState
_CfprVnicProfileCdp_Object = MibTableColumn
cfprVnicProfileCdp = _CfprVnicProfileCdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 4),
    _CfprVnicProfileCdp_Type()
)
cfprVnicProfileCdp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileCdp.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileCdp.setDescription("Cisco Firepower vnic:Profile:cdp managed object property")
_CfprVnicProfileConfigQualifier_Type = CfprVnicProfileConfigQualifier
_CfprVnicProfileConfigQualifier_Object = MibTableColumn
cfprVnicProfileConfigQualifier = _CfprVnicProfileConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 5),
    _CfprVnicProfileConfigQualifier_Type()
)
cfprVnicProfileConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileConfigQualifier.setDescription("Cisco Firepower vnic:Profile:configQualifier managed object property")
_CfprVnicProfileCos_Type = Gauge32
_CfprVnicProfileCos_Object = MibTableColumn
cfprVnicProfileCos = _CfprVnicProfileCos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 6),
    _CfprVnicProfileCos_Type()
)
cfprVnicProfileCos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileCos.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileCos.setDescription("Cisco Firepower vnic:Profile:cos managed object property")
_CfprVnicProfileDescr_Type = SnmpAdminString
_CfprVnicProfileDescr_Object = MibTableColumn
cfprVnicProfileDescr = _CfprVnicProfileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 7),
    _CfprVnicProfileDescr_Type()
)
cfprVnicProfileDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileDescr.setDescription("Cisco Firepower vnic:Profile:descr managed object property")
_CfprVnicProfileForgeMac_Type = CfprDpsecForgedTransmit
_CfprVnicProfileForgeMac_Object = MibTableColumn
cfprVnicProfileForgeMac = _CfprVnicProfileForgeMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 8),
    _CfprVnicProfileForgeMac_Type()
)
cfprVnicProfileForgeMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileForgeMac.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileForgeMac.setDescription("Cisco Firepower vnic:Profile:forgeMac managed object property")
_CfprVnicProfileHostNwIOPerf_Type = CfprVnicHostNwIOPerfPref
_CfprVnicProfileHostNwIOPerf_Object = MibTableColumn
cfprVnicProfileHostNwIOPerf = _CfprVnicProfileHostNwIOPerf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 9),
    _CfprVnicProfileHostNwIOPerf_Type()
)
cfprVnicProfileHostNwIOPerf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileHostNwIOPerf.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileHostNwIOPerf.setDescription("Cisco Firepower vnic:Profile:hostNwIOPerf managed object property")
_CfprVnicProfileIntId_Type = SnmpAdminString
_CfprVnicProfileIntId_Object = MibTableColumn
cfprVnicProfileIntId = _CfprVnicProfileIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 10),
    _CfprVnicProfileIntId_Type()
)
cfprVnicProfileIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileIntId.setDescription("Cisco Firepower vnic:Profile:intId managed object property")
_CfprVnicProfileMacRegisterMode_Type = CfprNwctrlRegistrationMode
_CfprVnicProfileMacRegisterMode_Object = MibTableColumn
cfprVnicProfileMacRegisterMode = _CfprVnicProfileMacRegisterMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 11),
    _CfprVnicProfileMacRegisterMode_Type()
)
cfprVnicProfileMacRegisterMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileMacRegisterMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileMacRegisterMode.setDescription("Cisco Firepower vnic:Profile:macRegisterMode managed object property")
_CfprVnicProfileMaxPorts_Type = Gauge32
_CfprVnicProfileMaxPorts_Object = MibTableColumn
cfprVnicProfileMaxPorts = _CfprVnicProfileMaxPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 12),
    _CfprVnicProfileMaxPorts_Type()
)
cfprVnicProfileMaxPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileMaxPorts.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileMaxPorts.setDescription("Cisco Firepower vnic:Profile:maxPorts managed object property")
_CfprVnicProfileName_Type = SnmpAdminString
_CfprVnicProfileName_Object = MibTableColumn
cfprVnicProfileName = _CfprVnicProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 13),
    _CfprVnicProfileName_Type()
)
cfprVnicProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileName.setDescription("Cisco Firepower vnic:Profile:name managed object property")
_CfprVnicProfileNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicProfileNwCtrlPolicyName_Object = MibTableColumn
cfprVnicProfileNwCtrlPolicyName = _CfprVnicProfileNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 14),
    _CfprVnicProfileNwCtrlPolicyName_Type()
)
cfprVnicProfileNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileNwCtrlPolicyName.setDescription("Cisco Firepower vnic:Profile:nwCtrlPolicyName managed object property")
_CfprVnicProfileOperNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicProfileOperNwCtrlPolicyName_Object = MibTableColumn
cfprVnicProfileOperNwCtrlPolicyName = _CfprVnicProfileOperNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 15),
    _CfprVnicProfileOperNwCtrlPolicyName_Type()
)
cfprVnicProfileOperNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileOperNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileOperNwCtrlPolicyName.setDescription("Cisco Firepower vnic:Profile:operNwCtrlPolicyName managed object property")
_CfprVnicProfileOperQosPolicyName_Type = SnmpAdminString
_CfprVnicProfileOperQosPolicyName_Object = MibTableColumn
cfprVnicProfileOperQosPolicyName = _CfprVnicProfileOperQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 16),
    _CfprVnicProfileOperQosPolicyName_Type()
)
cfprVnicProfileOperQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileOperQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileOperQosPolicyName.setDescription("Cisco Firepower vnic:Profile:operQosPolicyName managed object property")
_CfprVnicProfilePinToGroupName_Type = SnmpAdminString
_CfprVnicProfilePinToGroupName_Object = MibTableColumn
cfprVnicProfilePinToGroupName = _CfprVnicProfilePinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 17),
    _CfprVnicProfilePinToGroupName_Type()
)
cfprVnicProfilePinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfilePinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfilePinToGroupName.setDescription("Cisco Firepower vnic:Profile:pinToGroupName managed object property")
_CfprVnicProfilePolicyLevel_Type = Gauge32
_CfprVnicProfilePolicyLevel_Object = MibTableColumn
cfprVnicProfilePolicyLevel = _CfprVnicProfilePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 18),
    _CfprVnicProfilePolicyLevel_Type()
)
cfprVnicProfilePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfilePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfilePolicyLevel.setDescription("Cisco Firepower vnic:Profile:policyLevel managed object property")
_CfprVnicProfilePolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicProfilePolicyOwner_Object = MibTableColumn
cfprVnicProfilePolicyOwner = _CfprVnicProfilePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 19),
    _CfprVnicProfilePolicyOwner_Type()
)
cfprVnicProfilePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfilePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfilePolicyOwner.setDescription("Cisco Firepower vnic:Profile:policyOwner managed object property")
_CfprVnicProfilePortProfileUuid_Type = SnmpAdminString
_CfprVnicProfilePortProfileUuid_Object = MibTableColumn
cfprVnicProfilePortProfileUuid = _CfprVnicProfilePortProfileUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 20),
    _CfprVnicProfilePortProfileUuid_Type()
)
cfprVnicProfilePortProfileUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfilePortProfileUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfilePortProfileUuid.setDescription("Cisco Firepower vnic:Profile:portProfileUuid managed object property")
_CfprVnicProfilePrimaryVlanId_Type = Gauge32
_CfprVnicProfilePrimaryVlanId_Object = MibTableColumn
cfprVnicProfilePrimaryVlanId = _CfprVnicProfilePrimaryVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 21),
    _CfprVnicProfilePrimaryVlanId_Type()
)
cfprVnicProfilePrimaryVlanId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfilePrimaryVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfilePrimaryVlanId.setDescription("Cisco Firepower vnic:Profile:primaryVlanId managed object property")
_CfprVnicProfileQosPolicyDn_Type = SnmpAdminString
_CfprVnicProfileQosPolicyDn_Object = MibTableColumn
cfprVnicProfileQosPolicyDn = _CfprVnicProfileQosPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 22),
    _CfprVnicProfileQosPolicyDn_Type()
)
cfprVnicProfileQosPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileQosPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileQosPolicyDn.setDescription("Cisco Firepower vnic:Profile:qosPolicyDn managed object property")
_CfprVnicProfileQosPolicyId_Type = SnmpAdminString
_CfprVnicProfileQosPolicyId_Object = MibTableColumn
cfprVnicProfileQosPolicyId = _CfprVnicProfileQosPolicyId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 23),
    _CfprVnicProfileQosPolicyId_Type()
)
cfprVnicProfileQosPolicyId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileQosPolicyId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileQosPolicyId.setDescription("Cisco Firepower vnic:Profile:qosPolicyId managed object property")
_CfprVnicProfileQosPolicyName_Type = SnmpAdminString
_CfprVnicProfileQosPolicyName_Object = MibTableColumn
cfprVnicProfileQosPolicyName = _CfprVnicProfileQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 24),
    _CfprVnicProfileQosPolicyName_Type()
)
cfprVnicProfileQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileQosPolicyName.setDescription("Cisco Firepower vnic:Profile:qosPolicyName managed object property")
_CfprVnicProfileSwABorderAggrPort_Type = Gauge32
_CfprVnicProfileSwABorderAggrPort_Object = MibTableColumn
cfprVnicProfileSwABorderAggrPort = _CfprVnicProfileSwABorderAggrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 25),
    _CfprVnicProfileSwABorderAggrPort_Type()
)
cfprVnicProfileSwABorderAggrPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSwABorderAggrPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSwABorderAggrPort.setDescription("Cisco Firepower vnic:Profile:swABorderAggrPort managed object property")
_CfprVnicProfileSwABorderPort_Type = Gauge32
_CfprVnicProfileSwABorderPort_Object = MibTableColumn
cfprVnicProfileSwABorderPort = _CfprVnicProfileSwABorderPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 26),
    _CfprVnicProfileSwABorderPort_Type()
)
cfprVnicProfileSwABorderPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSwABorderPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSwABorderPort.setDescription("Cisco Firepower vnic:Profile:swABorderPort managed object property")
_CfprVnicProfileSwABorderSlot_Type = Gauge32
_CfprVnicProfileSwABorderSlot_Object = MibTableColumn
cfprVnicProfileSwABorderSlot = _CfprVnicProfileSwABorderSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 27),
    _CfprVnicProfileSwABorderSlot_Type()
)
cfprVnicProfileSwABorderSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSwABorderSlot.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSwABorderSlot.setDescription("Cisco Firepower vnic:Profile:swABorderSlot managed object property")
_CfprVnicProfileSwBBorderAggrPort_Type = Gauge32
_CfprVnicProfileSwBBorderAggrPort_Object = MibTableColumn
cfprVnicProfileSwBBorderAggrPort = _CfprVnicProfileSwBBorderAggrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 28),
    _CfprVnicProfileSwBBorderAggrPort_Type()
)
cfprVnicProfileSwBBorderAggrPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSwBBorderAggrPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSwBBorderAggrPort.setDescription("Cisco Firepower vnic:Profile:swBBorderAggrPort managed object property")
_CfprVnicProfileSwBBorderPort_Type = Gauge32
_CfprVnicProfileSwBBorderPort_Object = MibTableColumn
cfprVnicProfileSwBBorderPort = _CfprVnicProfileSwBBorderPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 29),
    _CfprVnicProfileSwBBorderPort_Type()
)
cfprVnicProfileSwBBorderPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSwBBorderPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSwBBorderPort.setDescription("Cisco Firepower vnic:Profile:swBBorderPort managed object property")
_CfprVnicProfileSwBBorderSlot_Type = Gauge32
_CfprVnicProfileSwBBorderSlot_Object = MibTableColumn
cfprVnicProfileSwBBorderSlot = _CfprVnicProfileSwBBorderSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 30),
    _CfprVnicProfileSwBBorderSlot_Type()
)
cfprVnicProfileSwBBorderSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSwBBorderSlot.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSwBBorderSlot.setDescription("Cisco Firepower vnic:Profile:swBBorderSlot managed object property")
_CfprVnicProfileType_Type = CfprVnicPortProfileType
_CfprVnicProfileType_Object = MibTableColumn
cfprVnicProfileType = _CfprVnicProfileType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 31),
    _CfprVnicProfileType_Type()
)
cfprVnicProfileType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileType.setDescription("Cisco Firepower vnic:Profile:type managed object property")
_CfprVnicProfileUplinkFailAction_Type = CfprNwctrlLinkFailAction
_CfprVnicProfileUplinkFailAction_Object = MibTableColumn
cfprVnicProfileUplinkFailAction = _CfprVnicProfileUplinkFailAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 53, 1, 32),
    _CfprVnicProfileUplinkFailAction_Type()
)
cfprVnicProfileUplinkFailAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileUplinkFailAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileUplinkFailAction.setDescription("Cisco Firepower vnic:Profile:uplinkFailAction managed object property")
_CfprVnicProfileAliasTable_Object = MibTable
cfprVnicProfileAliasTable = _CfprVnicProfileAliasTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 54)
)
if mibBuilder.loadTexts:
    cfprVnicProfileAliasTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasTable.setDescription("Cisco Firepower vnic:ProfileAlias managed object table")
_CfprVnicProfileAliasEntry_Object = MibTableRow
cfprVnicProfileAliasEntry = _CfprVnicProfileAliasEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 54, 1)
)
cfprVnicProfileAliasEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicProfileAliasInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicProfileAliasEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasEntry.setDescription("Entry for the cfprVnicProfileAliasTable table.")
_CfprVnicProfileAliasInstanceId_Type = CfprManagedObjectId
_CfprVnicProfileAliasInstanceId_Object = MibTableColumn
cfprVnicProfileAliasInstanceId = _CfprVnicProfileAliasInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 54, 1, 1),
    _CfprVnicProfileAliasInstanceId_Type()
)
cfprVnicProfileAliasInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicProfileAliasDn_Type = CfprManagedObjectDn
_CfprVnicProfileAliasDn_Object = MibTableColumn
cfprVnicProfileAliasDn = _CfprVnicProfileAliasDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 54, 1, 2),
    _CfprVnicProfileAliasDn_Type()
)
cfprVnicProfileAliasDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasDn.setDescription("Cisco Firepower vnic:ProfileAlias:dn managed object property")
_CfprVnicProfileAliasRn_Type = SnmpAdminString
_CfprVnicProfileAliasRn_Object = MibTableColumn
cfprVnicProfileAliasRn = _CfprVnicProfileAliasRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 54, 1, 3),
    _CfprVnicProfileAliasRn_Type()
)
cfprVnicProfileAliasRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasRn.setDescription("Cisco Firepower vnic:ProfileAlias:rn managed object property")
_CfprVnicProfileAliasAlias_Type = SnmpAdminString
_CfprVnicProfileAliasAlias_Object = MibTableColumn
cfprVnicProfileAliasAlias = _CfprVnicProfileAliasAlias_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 54, 1, 4),
    _CfprVnicProfileAliasAlias_Type()
)
cfprVnicProfileAliasAlias.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasAlias.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasAlias.setDescription("Cisco Firepower vnic:ProfileAlias:alias managed object property")
_CfprVnicProfileAliasSwUuid_Type = SnmpAdminString
_CfprVnicProfileAliasSwUuid_Object = MibTableColumn
cfprVnicProfileAliasSwUuid = _CfprVnicProfileAliasSwUuid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 54, 1, 5),
    _CfprVnicProfileAliasSwUuid_Type()
)
cfprVnicProfileAliasSwUuid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasSwUuid.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileAliasSwUuid.setDescription("Cisco Firepower vnic:ProfileAlias:swUuid managed object property")
_CfprVnicProfileRefTable_Object = MibTable
cfprVnicProfileRefTable = _CfprVnicProfileRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 55)
)
if mibBuilder.loadTexts:
    cfprVnicProfileRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRefTable.setDescription("Cisco Firepower vnic:ProfileRef managed object table")
_CfprVnicProfileRefEntry_Object = MibTableRow
cfprVnicProfileRefEntry = _CfprVnicProfileRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 55, 1)
)
cfprVnicProfileRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicProfileRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicProfileRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRefEntry.setDescription("Entry for the cfprVnicProfileRefTable table.")
_CfprVnicProfileRefInstanceId_Type = CfprManagedObjectId
_CfprVnicProfileRefInstanceId_Object = MibTableColumn
cfprVnicProfileRefInstanceId = _CfprVnicProfileRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 55, 1, 1),
    _CfprVnicProfileRefInstanceId_Type()
)
cfprVnicProfileRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicProfileRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicProfileRefDn_Type = CfprManagedObjectDn
_CfprVnicProfileRefDn_Object = MibTableColumn
cfprVnicProfileRefDn = _CfprVnicProfileRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 55, 1, 2),
    _CfprVnicProfileRefDn_Type()
)
cfprVnicProfileRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRefDn.setDescription("Cisco Firepower vnic:ProfileRef:dn managed object property")
_CfprVnicProfileRefRn_Type = SnmpAdminString
_CfprVnicProfileRefRn_Object = MibTableColumn
cfprVnicProfileRefRn = _CfprVnicProfileRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 55, 1, 3),
    _CfprVnicProfileRefRn_Type()
)
cfprVnicProfileRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRefRn.setDescription("Cisco Firepower vnic:ProfileRef:rn managed object property")
_CfprVnicProfileRefName_Type = SnmpAdminString
_CfprVnicProfileRefName_Object = MibTableColumn
cfprVnicProfileRefName = _CfprVnicProfileRefName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 55, 1, 4),
    _CfprVnicProfileRefName_Type()
)
cfprVnicProfileRefName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileRefName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRefName.setDescription("Cisco Firepower vnic:ProfileRef:name managed object property")
_CfprVnicProfileRefSourceDn_Type = SnmpAdminString
_CfprVnicProfileRefSourceDn_Object = MibTableColumn
cfprVnicProfileRefSourceDn = _CfprVnicProfileRefSourceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 55, 1, 5),
    _CfprVnicProfileRefSourceDn_Type()
)
cfprVnicProfileRefSourceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileRefSourceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileRefSourceDn.setDescription("Cisco Firepower vnic:ProfileRef:sourceDn managed object property")
_CfprVnicProfileSetTable_Object = MibTable
cfprVnicProfileSetTable = _CfprVnicProfileSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56)
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetTable.setDescription("Cisco Firepower vnic:ProfileSet managed object table")
_CfprVnicProfileSetEntry_Object = MibTableRow
cfprVnicProfileSetEntry = _CfprVnicProfileSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1)
)
cfprVnicProfileSetEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicProfileSetInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetEntry.setDescription("Entry for the cfprVnicProfileSetTable table.")
_CfprVnicProfileSetInstanceId_Type = CfprManagedObjectId
_CfprVnicProfileSetInstanceId_Object = MibTableColumn
cfprVnicProfileSetInstanceId = _CfprVnicProfileSetInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 1),
    _CfprVnicProfileSetInstanceId_Type()
)
cfprVnicProfileSetInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicProfileSetInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicProfileSetDn_Type = CfprManagedObjectDn
_CfprVnicProfileSetDn_Object = MibTableColumn
cfprVnicProfileSetDn = _CfprVnicProfileSetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 2),
    _CfprVnicProfileSetDn_Type()
)
cfprVnicProfileSetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetDn.setDescription("Cisco Firepower vnic:ProfileSet:dn managed object property")
_CfprVnicProfileSetRn_Type = SnmpAdminString
_CfprVnicProfileSetRn_Object = MibTableColumn
cfprVnicProfileSetRn = _CfprVnicProfileSetRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 3),
    _CfprVnicProfileSetRn_Type()
)
cfprVnicProfileSetRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetRn.setDescription("Cisco Firepower vnic:ProfileSet:rn managed object property")
_CfprVnicProfileSetFltAggr_Type = Unsigned64
_CfprVnicProfileSetFltAggr_Object = MibTableColumn
cfprVnicProfileSetFltAggr = _CfprVnicProfileSetFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 4),
    _CfprVnicProfileSetFltAggr_Type()
)
cfprVnicProfileSetFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFltAggr.setDescription("Cisco Firepower vnic:ProfileSet:fltAggr managed object property")
_CfprVnicProfileSetFsmDescr_Type = SnmpAdminString
_CfprVnicProfileSetFsmDescr_Object = MibTableColumn
cfprVnicProfileSetFsmDescr = _CfprVnicProfileSetFsmDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 5),
    _CfprVnicProfileSetFsmDescr_Type()
)
cfprVnicProfileSetFsmDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmDescr.setDescription("Cisco Firepower vnic:ProfileSet:fsmDescr managed object property")
_CfprVnicProfileSetFsmPrev_Type = SnmpAdminString
_CfprVnicProfileSetFsmPrev_Object = MibTableColumn
cfprVnicProfileSetFsmPrev = _CfprVnicProfileSetFsmPrev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 6),
    _CfprVnicProfileSetFsmPrev_Type()
)
cfprVnicProfileSetFsmPrev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmPrev.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmPrev.setDescription("Cisco Firepower vnic:ProfileSet:fsmPrev managed object property")
_CfprVnicProfileSetFsmProgr_Type = Gauge32
_CfprVnicProfileSetFsmProgr_Object = MibTableColumn
cfprVnicProfileSetFsmProgr = _CfprVnicProfileSetFsmProgr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 7),
    _CfprVnicProfileSetFsmProgr_Type()
)
cfprVnicProfileSetFsmProgr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmProgr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmProgr.setDescription("Cisco Firepower vnic:ProfileSet:fsmProgr managed object property")
_CfprVnicProfileSetFsmRmtInvErrCode_Type = Gauge32
_CfprVnicProfileSetFsmRmtInvErrCode_Object = MibTableColumn
cfprVnicProfileSetFsmRmtInvErrCode = _CfprVnicProfileSetFsmRmtInvErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 8),
    _CfprVnicProfileSetFsmRmtInvErrCode_Type()
)
cfprVnicProfileSetFsmRmtInvErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtInvErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtInvErrCode.setDescription("Cisco Firepower vnic:ProfileSet:fsmRmtInvErrCode managed object property")
_CfprVnicProfileSetFsmRmtInvErrDescr_Type = SnmpAdminString
_CfprVnicProfileSetFsmRmtInvErrDescr_Object = MibTableColumn
cfprVnicProfileSetFsmRmtInvErrDescr = _CfprVnicProfileSetFsmRmtInvErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 9),
    _CfprVnicProfileSetFsmRmtInvErrDescr_Type()
)
cfprVnicProfileSetFsmRmtInvErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtInvErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtInvErrDescr.setDescription("Cisco Firepower vnic:ProfileSet:fsmRmtInvErrDescr managed object property")
_CfprVnicProfileSetFsmRmtInvRslt_Type = CfprConditionRemoteInvRslt
_CfprVnicProfileSetFsmRmtInvRslt_Object = MibTableColumn
cfprVnicProfileSetFsmRmtInvRslt = _CfprVnicProfileSetFsmRmtInvRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 10),
    _CfprVnicProfileSetFsmRmtInvRslt_Type()
)
cfprVnicProfileSetFsmRmtInvRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtInvRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtInvRslt.setDescription("Cisco Firepower vnic:ProfileSet:fsmRmtInvRslt managed object property")
_CfprVnicProfileSetFsmStageDescr_Type = SnmpAdminString
_CfprVnicProfileSetFsmStageDescr_Object = MibTableColumn
cfprVnicProfileSetFsmStageDescr = _CfprVnicProfileSetFsmStageDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 11),
    _CfprVnicProfileSetFsmStageDescr_Type()
)
cfprVnicProfileSetFsmStageDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageDescr.setDescription("Cisco Firepower vnic:ProfileSet:fsmStageDescr managed object property")
_CfprVnicProfileSetFsmStamp_Type = DateAndTime
_CfprVnicProfileSetFsmStamp_Object = MibTableColumn
cfprVnicProfileSetFsmStamp = _CfprVnicProfileSetFsmStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 12),
    _CfprVnicProfileSetFsmStamp_Type()
)
cfprVnicProfileSetFsmStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStamp.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStamp.setDescription("Cisco Firepower vnic:ProfileSet:fsmStamp managed object property")
_CfprVnicProfileSetFsmStatus_Type = SnmpAdminString
_CfprVnicProfileSetFsmStatus_Object = MibTableColumn
cfprVnicProfileSetFsmStatus = _CfprVnicProfileSetFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 13),
    _CfprVnicProfileSetFsmStatus_Type()
)
cfprVnicProfileSetFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStatus.setDescription("Cisco Firepower vnic:ProfileSet:fsmStatus managed object property")
_CfprVnicProfileSetFsmTry_Type = Gauge32
_CfprVnicProfileSetFsmTry_Object = MibTableColumn
cfprVnicProfileSetFsmTry = _CfprVnicProfileSetFsmTry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 14),
    _CfprVnicProfileSetFsmTry_Type()
)
cfprVnicProfileSetFsmTry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTry.setDescription("Cisco Firepower vnic:ProfileSet:fsmTry managed object property")
_CfprVnicProfileSetGenNum_Type = Gauge32
_CfprVnicProfileSetGenNum_Object = MibTableColumn
cfprVnicProfileSetGenNum = _CfprVnicProfileSetGenNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 56, 1, 15),
    _CfprVnicProfileSetGenNum_Type()
)
cfprVnicProfileSetGenNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetGenNum.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetGenNum.setDescription("Cisco Firepower vnic:ProfileSet:genNum managed object property")
_CfprVnicProfileSetFsmTable_Object = MibTable
cfprVnicProfileSetFsmTable = _CfprVnicProfileSetFsmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57)
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTable.setDescription("Cisco Firepower vnic:ProfileSetFsm managed object table")
_CfprVnicProfileSetFsmEntry_Object = MibTableRow
cfprVnicProfileSetFsmEntry = _CfprVnicProfileSetFsmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1)
)
cfprVnicProfileSetFsmEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicProfileSetFsmInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmEntry.setDescription("Entry for the cfprVnicProfileSetFsmTable table.")
_CfprVnicProfileSetFsmInstanceId_Type = CfprManagedObjectId
_CfprVnicProfileSetFsmInstanceId_Object = MibTableColumn
cfprVnicProfileSetFsmInstanceId = _CfprVnicProfileSetFsmInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 1),
    _CfprVnicProfileSetFsmInstanceId_Type()
)
cfprVnicProfileSetFsmInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicProfileSetFsmDn_Type = CfprManagedObjectDn
_CfprVnicProfileSetFsmDn_Object = MibTableColumn
cfprVnicProfileSetFsmDn = _CfprVnicProfileSetFsmDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 2),
    _CfprVnicProfileSetFsmDn_Type()
)
cfprVnicProfileSetFsmDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmDn.setDescription("Cisco Firepower vnic:ProfileSetFsm:dn managed object property")
_CfprVnicProfileSetFsmRn_Type = SnmpAdminString
_CfprVnicProfileSetFsmRn_Object = MibTableColumn
cfprVnicProfileSetFsmRn = _CfprVnicProfileSetFsmRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 3),
    _CfprVnicProfileSetFsmRn_Type()
)
cfprVnicProfileSetFsmRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRn.setDescription("Cisco Firepower vnic:ProfileSetFsm:rn managed object property")
_CfprVnicProfileSetFsmCompletionTime_Type = DateAndTime
_CfprVnicProfileSetFsmCompletionTime_Object = MibTableColumn
cfprVnicProfileSetFsmCompletionTime = _CfprVnicProfileSetFsmCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 4),
    _CfprVnicProfileSetFsmCompletionTime_Type()
)
cfprVnicProfileSetFsmCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmCompletionTime.setDescription("Cisco Firepower vnic:ProfileSetFsm:completionTime managed object property")
_CfprVnicProfileSetFsmCurrentFsm_Type = CfprVnicProfileSetFsmCurrentFsm
_CfprVnicProfileSetFsmCurrentFsm_Object = MibTableColumn
cfprVnicProfileSetFsmCurrentFsm = _CfprVnicProfileSetFsmCurrentFsm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 5),
    _CfprVnicProfileSetFsmCurrentFsm_Type()
)
cfprVnicProfileSetFsmCurrentFsm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmCurrentFsm.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmCurrentFsm.setDescription("Cisco Firepower vnic:ProfileSetFsm:currentFsm managed object property")
_CfprVnicProfileSetFsmDescrData_Type = SnmpAdminString
_CfprVnicProfileSetFsmDescrData_Object = MibTableColumn
cfprVnicProfileSetFsmDescrData = _CfprVnicProfileSetFsmDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 6),
    _CfprVnicProfileSetFsmDescrData_Type()
)
cfprVnicProfileSetFsmDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmDescrData.setDescription("Cisco Firepower vnic:ProfileSetFsm:descr managed object property")
_CfprVnicProfileSetFsmFsmStatus_Type = CfprFsmFsmStageStatus
_CfprVnicProfileSetFsmFsmStatus_Object = MibTableColumn
cfprVnicProfileSetFsmFsmStatus = _CfprVnicProfileSetFsmFsmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 7),
    _CfprVnicProfileSetFsmFsmStatus_Type()
)
cfprVnicProfileSetFsmFsmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmFsmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmFsmStatus.setDescription("Cisco Firepower vnic:ProfileSetFsm:fsmStatus managed object property")
_CfprVnicProfileSetFsmProgress_Type = Gauge32
_CfprVnicProfileSetFsmProgress_Object = MibTableColumn
cfprVnicProfileSetFsmProgress = _CfprVnicProfileSetFsmProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 8),
    _CfprVnicProfileSetFsmProgress_Type()
)
cfprVnicProfileSetFsmProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmProgress.setDescription("Cisco Firepower vnic:ProfileSetFsm:progress managed object property")
_CfprVnicProfileSetFsmRmtErrCode_Type = Gauge32
_CfprVnicProfileSetFsmRmtErrCode_Object = MibTableColumn
cfprVnicProfileSetFsmRmtErrCode = _CfprVnicProfileSetFsmRmtErrCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 9),
    _CfprVnicProfileSetFsmRmtErrCode_Type()
)
cfprVnicProfileSetFsmRmtErrCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtErrCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtErrCode.setDescription("Cisco Firepower vnic:ProfileSetFsm:rmtErrCode managed object property")
_CfprVnicProfileSetFsmRmtErrDescr_Type = SnmpAdminString
_CfprVnicProfileSetFsmRmtErrDescr_Object = MibTableColumn
cfprVnicProfileSetFsmRmtErrDescr = _CfprVnicProfileSetFsmRmtErrDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 10),
    _CfprVnicProfileSetFsmRmtErrDescr_Type()
)
cfprVnicProfileSetFsmRmtErrDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtErrDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtErrDescr.setDescription("Cisco Firepower vnic:ProfileSetFsm:rmtErrDescr managed object property")
_CfprVnicProfileSetFsmRmtRslt_Type = CfprConditionRemoteInvRslt
_CfprVnicProfileSetFsmRmtRslt_Object = MibTableColumn
cfprVnicProfileSetFsmRmtRslt = _CfprVnicProfileSetFsmRmtRslt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 57, 1, 11),
    _CfprVnicProfileSetFsmRmtRslt_Type()
)
cfprVnicProfileSetFsmRmtRslt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtRslt.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmRmtRslt.setDescription("Cisco Firepower vnic:ProfileSetFsm:rmtRslt managed object property")
_CfprVnicProfileSetFsmStageTable_Object = MibTable
cfprVnicProfileSetFsmStageTable = _CfprVnicProfileSetFsmStageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58)
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageTable.setDescription("Cisco Firepower vnic:ProfileSetFsmStage managed object table")
_CfprVnicProfileSetFsmStageEntry_Object = MibTableRow
cfprVnicProfileSetFsmStageEntry = _CfprVnicProfileSetFsmStageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1)
)
cfprVnicProfileSetFsmStageEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicProfileSetFsmStageInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageEntry.setDescription("Entry for the cfprVnicProfileSetFsmStageTable table.")
_CfprVnicProfileSetFsmStageInstanceId_Type = CfprManagedObjectId
_CfprVnicProfileSetFsmStageInstanceId_Object = MibTableColumn
cfprVnicProfileSetFsmStageInstanceId = _CfprVnicProfileSetFsmStageInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 1),
    _CfprVnicProfileSetFsmStageInstanceId_Type()
)
cfprVnicProfileSetFsmStageInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicProfileSetFsmStageDn_Type = CfprManagedObjectDn
_CfprVnicProfileSetFsmStageDn_Object = MibTableColumn
cfprVnicProfileSetFsmStageDn = _CfprVnicProfileSetFsmStageDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 2),
    _CfprVnicProfileSetFsmStageDn_Type()
)
cfprVnicProfileSetFsmStageDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageDn.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:dn managed object property")
_CfprVnicProfileSetFsmStageRn_Type = SnmpAdminString
_CfprVnicProfileSetFsmStageRn_Object = MibTableColumn
cfprVnicProfileSetFsmStageRn = _CfprVnicProfileSetFsmStageRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 3),
    _CfprVnicProfileSetFsmStageRn_Type()
)
cfprVnicProfileSetFsmStageRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageRn.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:rn managed object property")
_CfprVnicProfileSetFsmStageDescrData_Type = SnmpAdminString
_CfprVnicProfileSetFsmStageDescrData_Object = MibTableColumn
cfprVnicProfileSetFsmStageDescrData = _CfprVnicProfileSetFsmStageDescrData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 4),
    _CfprVnicProfileSetFsmStageDescrData_Type()
)
cfprVnicProfileSetFsmStageDescrData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageDescrData.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageDescrData.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:descr managed object property")
_CfprVnicProfileSetFsmStageLastUpdateTime_Type = DateAndTime
_CfprVnicProfileSetFsmStageLastUpdateTime_Object = MibTableColumn
cfprVnicProfileSetFsmStageLastUpdateTime = _CfprVnicProfileSetFsmStageLastUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 5),
    _CfprVnicProfileSetFsmStageLastUpdateTime_Type()
)
cfprVnicProfileSetFsmStageLastUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageLastUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageLastUpdateTime.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:lastUpdateTime managed object property")
_CfprVnicProfileSetFsmStageName_Type = CfprVnicProfileSetFsmStageName
_CfprVnicProfileSetFsmStageName_Object = MibTableColumn
cfprVnicProfileSetFsmStageName = _CfprVnicProfileSetFsmStageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 6),
    _CfprVnicProfileSetFsmStageName_Type()
)
cfprVnicProfileSetFsmStageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageName.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:name managed object property")
_CfprVnicProfileSetFsmStageOrder_Type = Gauge32
_CfprVnicProfileSetFsmStageOrder_Object = MibTableColumn
cfprVnicProfileSetFsmStageOrder = _CfprVnicProfileSetFsmStageOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 7),
    _CfprVnicProfileSetFsmStageOrder_Type()
)
cfprVnicProfileSetFsmStageOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageOrder.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:order managed object property")
_CfprVnicProfileSetFsmStageRetry_Type = Gauge32
_CfprVnicProfileSetFsmStageRetry_Object = MibTableColumn
cfprVnicProfileSetFsmStageRetry = _CfprVnicProfileSetFsmStageRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 8),
    _CfprVnicProfileSetFsmStageRetry_Type()
)
cfprVnicProfileSetFsmStageRetry.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageRetry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageRetry.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:retry managed object property")
_CfprVnicProfileSetFsmStageStageStatus_Type = CfprFsmFsmStageStatus
_CfprVnicProfileSetFsmStageStageStatus_Object = MibTableColumn
cfprVnicProfileSetFsmStageStageStatus = _CfprVnicProfileSetFsmStageStageStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 58, 1, 9),
    _CfprVnicProfileSetFsmStageStageStatus_Type()
)
cfprVnicProfileSetFsmStageStageStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageStageStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmStageStageStatus.setDescription("Cisco Firepower vnic:ProfileSetFsmStage:stageStatus managed object property")
_CfprVnicProfileSetFsmTaskTable_Object = MibTable
cfprVnicProfileSetFsmTaskTable = _CfprVnicProfileSetFsmTaskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59)
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskTable.setDescription("Cisco Firepower vnic:ProfileSetFsmTask managed object table")
_CfprVnicProfileSetFsmTaskEntry_Object = MibTableRow
cfprVnicProfileSetFsmTaskEntry = _CfprVnicProfileSetFsmTaskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1)
)
cfprVnicProfileSetFsmTaskEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicProfileSetFsmTaskInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskEntry.setDescription("Entry for the cfprVnicProfileSetFsmTaskTable table.")
_CfprVnicProfileSetFsmTaskInstanceId_Type = CfprManagedObjectId
_CfprVnicProfileSetFsmTaskInstanceId_Object = MibTableColumn
cfprVnicProfileSetFsmTaskInstanceId = _CfprVnicProfileSetFsmTaskInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1, 1),
    _CfprVnicProfileSetFsmTaskInstanceId_Type()
)
cfprVnicProfileSetFsmTaskInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicProfileSetFsmTaskDn_Type = CfprManagedObjectDn
_CfprVnicProfileSetFsmTaskDn_Object = MibTableColumn
cfprVnicProfileSetFsmTaskDn = _CfprVnicProfileSetFsmTaskDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1, 2),
    _CfprVnicProfileSetFsmTaskDn_Type()
)
cfprVnicProfileSetFsmTaskDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskDn.setDescription("Cisco Firepower vnic:ProfileSetFsmTask:dn managed object property")
_CfprVnicProfileSetFsmTaskRn_Type = SnmpAdminString
_CfprVnicProfileSetFsmTaskRn_Object = MibTableColumn
cfprVnicProfileSetFsmTaskRn = _CfprVnicProfileSetFsmTaskRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1, 3),
    _CfprVnicProfileSetFsmTaskRn_Type()
)
cfprVnicProfileSetFsmTaskRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskRn.setDescription("Cisco Firepower vnic:ProfileSetFsmTask:rn managed object property")
_CfprVnicProfileSetFsmTaskCompletion_Type = CfprFsmCompletion
_CfprVnicProfileSetFsmTaskCompletion_Object = MibTableColumn
cfprVnicProfileSetFsmTaskCompletion = _CfprVnicProfileSetFsmTaskCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1, 4),
    _CfprVnicProfileSetFsmTaskCompletion_Type()
)
cfprVnicProfileSetFsmTaskCompletion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskCompletion.setDescription("Cisco Firepower vnic:ProfileSetFsmTask:completion managed object property")
_CfprVnicProfileSetFsmTaskFlags_Type = CfprFsmFlags
_CfprVnicProfileSetFsmTaskFlags_Object = MibTableColumn
cfprVnicProfileSetFsmTaskFlags = _CfprVnicProfileSetFsmTaskFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1, 5),
    _CfprVnicProfileSetFsmTaskFlags_Type()
)
cfprVnicProfileSetFsmTaskFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskFlags.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskFlags.setDescription("Cisco Firepower vnic:ProfileSetFsmTask:flags managed object property")
_CfprVnicProfileSetFsmTaskItem_Type = CfprVnicProfileSetFsmTaskItem
_CfprVnicProfileSetFsmTaskItem_Object = MibTableColumn
cfprVnicProfileSetFsmTaskItem = _CfprVnicProfileSetFsmTaskItem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1, 6),
    _CfprVnicProfileSetFsmTaskItem_Type()
)
cfprVnicProfileSetFsmTaskItem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskItem.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskItem.setDescription("Cisco Firepower vnic:ProfileSetFsmTask:item managed object property")
_CfprVnicProfileSetFsmTaskSeqId_Type = Gauge32
_CfprVnicProfileSetFsmTaskSeqId_Object = MibTableColumn
cfprVnicProfileSetFsmTaskSeqId = _CfprVnicProfileSetFsmTaskSeqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 59, 1, 7),
    _CfprVnicProfileSetFsmTaskSeqId_Type()
)
cfprVnicProfileSetFsmTaskSeqId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskSeqId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicProfileSetFsmTaskSeqId.setDescription("Cisco Firepower vnic:ProfileSetFsmTask:seqId managed object property")
_CfprVnicRackServerDiscoveryProfileTable_Object = MibTable
cfprVnicRackServerDiscoveryProfileTable = _CfprVnicRackServerDiscoveryProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60)
)
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileTable.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile managed object table")
_CfprVnicRackServerDiscoveryProfileEntry_Object = MibTableRow
cfprVnicRackServerDiscoveryProfileEntry = _CfprVnicRackServerDiscoveryProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1)
)
cfprVnicRackServerDiscoveryProfileEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicRackServerDiscoveryProfileInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileEntry.setDescription("Entry for the cfprVnicRackServerDiscoveryProfileTable table.")
_CfprVnicRackServerDiscoveryProfileInstanceId_Type = CfprManagedObjectId
_CfprVnicRackServerDiscoveryProfileInstanceId_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfileInstanceId = _CfprVnicRackServerDiscoveryProfileInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 1),
    _CfprVnicRackServerDiscoveryProfileInstanceId_Type()
)
cfprVnicRackServerDiscoveryProfileInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicRackServerDiscoveryProfileDn_Type = CfprManagedObjectDn
_CfprVnicRackServerDiscoveryProfileDn_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfileDn = _CfprVnicRackServerDiscoveryProfileDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 2),
    _CfprVnicRackServerDiscoveryProfileDn_Type()
)
cfprVnicRackServerDiscoveryProfileDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileDn.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:dn managed object property")
_CfprVnicRackServerDiscoveryProfileRn_Type = SnmpAdminString
_CfprVnicRackServerDiscoveryProfileRn_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfileRn = _CfprVnicRackServerDiscoveryProfileRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 3),
    _CfprVnicRackServerDiscoveryProfileRn_Type()
)
cfprVnicRackServerDiscoveryProfileRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileRn.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:rn managed object property")
_CfprVnicRackServerDiscoveryProfileDescr_Type = SnmpAdminString
_CfprVnicRackServerDiscoveryProfileDescr_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfileDescr = _CfprVnicRackServerDiscoveryProfileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 4),
    _CfprVnicRackServerDiscoveryProfileDescr_Type()
)
cfprVnicRackServerDiscoveryProfileDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileDescr.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:descr managed object property")
_CfprVnicRackServerDiscoveryProfileIntId_Type = SnmpAdminString
_CfprVnicRackServerDiscoveryProfileIntId_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfileIntId = _CfprVnicRackServerDiscoveryProfileIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 5),
    _CfprVnicRackServerDiscoveryProfileIntId_Type()
)
cfprVnicRackServerDiscoveryProfileIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileIntId.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:intId managed object property")
_CfprVnicRackServerDiscoveryProfileMaxPorts_Type = Gauge32
_CfprVnicRackServerDiscoveryProfileMaxPorts_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfileMaxPorts = _CfprVnicRackServerDiscoveryProfileMaxPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 6),
    _CfprVnicRackServerDiscoveryProfileMaxPorts_Type()
)
cfprVnicRackServerDiscoveryProfileMaxPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileMaxPorts.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileMaxPorts.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:maxPorts managed object property")
_CfprVnicRackServerDiscoveryProfileName_Type = SnmpAdminString
_CfprVnicRackServerDiscoveryProfileName_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfileName = _CfprVnicRackServerDiscoveryProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 7),
    _CfprVnicRackServerDiscoveryProfileName_Type()
)
cfprVnicRackServerDiscoveryProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfileName.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:name managed object property")
_CfprVnicRackServerDiscoveryProfilePolicyLevel_Type = Gauge32
_CfprVnicRackServerDiscoveryProfilePolicyLevel_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfilePolicyLevel = _CfprVnicRackServerDiscoveryProfilePolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 8),
    _CfprVnicRackServerDiscoveryProfilePolicyLevel_Type()
)
cfprVnicRackServerDiscoveryProfilePolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfilePolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfilePolicyLevel.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:policyLevel managed object property")
_CfprVnicRackServerDiscoveryProfilePolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicRackServerDiscoveryProfilePolicyOwner_Object = MibTableColumn
cfprVnicRackServerDiscoveryProfilePolicyOwner = _CfprVnicRackServerDiscoveryProfilePolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 60, 1, 9),
    _CfprVnicRackServerDiscoveryProfilePolicyOwner_Type()
)
cfprVnicRackServerDiscoveryProfilePolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfilePolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicRackServerDiscoveryProfilePolicyOwner.setDescription("Cisco Firepower vnic:RackServerDiscoveryProfile:policyOwner managed object property")
_CfprVnicSanConnPolicyTable_Object = MibTable
cfprVnicSanConnPolicyTable = _CfprVnicSanConnPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61)
)
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyTable.setDescription("Cisco Firepower vnic:SanConnPolicy managed object table")
_CfprVnicSanConnPolicyEntry_Object = MibTableRow
cfprVnicSanConnPolicyEntry = _CfprVnicSanConnPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1)
)
cfprVnicSanConnPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicSanConnPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyEntry.setDescription("Entry for the cfprVnicSanConnPolicyTable table.")
_CfprVnicSanConnPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicSanConnPolicyInstanceId_Object = MibTableColumn
cfprVnicSanConnPolicyInstanceId = _CfprVnicSanConnPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 1),
    _CfprVnicSanConnPolicyInstanceId_Type()
)
cfprVnicSanConnPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicSanConnPolicyDn_Type = CfprManagedObjectDn
_CfprVnicSanConnPolicyDn_Object = MibTableColumn
cfprVnicSanConnPolicyDn = _CfprVnicSanConnPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 2),
    _CfprVnicSanConnPolicyDn_Type()
)
cfprVnicSanConnPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyDn.setDescription("Cisco Firepower vnic:SanConnPolicy:dn managed object property")
_CfprVnicSanConnPolicyRn_Type = SnmpAdminString
_CfprVnicSanConnPolicyRn_Object = MibTableColumn
cfprVnicSanConnPolicyRn = _CfprVnicSanConnPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 3),
    _CfprVnicSanConnPolicyRn_Type()
)
cfprVnicSanConnPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyRn.setDescription("Cisco Firepower vnic:SanConnPolicy:rn managed object property")
_CfprVnicSanConnPolicyDescr_Type = SnmpAdminString
_CfprVnicSanConnPolicyDescr_Object = MibTableColumn
cfprVnicSanConnPolicyDescr = _CfprVnicSanConnPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 4),
    _CfprVnicSanConnPolicyDescr_Type()
)
cfprVnicSanConnPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyDescr.setDescription("Cisco Firepower vnic:SanConnPolicy:descr managed object property")
_CfprVnicSanConnPolicyFltAggr_Type = Unsigned64
_CfprVnicSanConnPolicyFltAggr_Object = MibTableColumn
cfprVnicSanConnPolicyFltAggr = _CfprVnicSanConnPolicyFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 5),
    _CfprVnicSanConnPolicyFltAggr_Type()
)
cfprVnicSanConnPolicyFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyFltAggr.setDescription("Cisco Firepower vnic:SanConnPolicy:fltAggr managed object property")
_CfprVnicSanConnPolicyIntId_Type = SnmpAdminString
_CfprVnicSanConnPolicyIntId_Object = MibTableColumn
cfprVnicSanConnPolicyIntId = _CfprVnicSanConnPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 6),
    _CfprVnicSanConnPolicyIntId_Type()
)
cfprVnicSanConnPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyIntId.setDescription("Cisco Firepower vnic:SanConnPolicy:intId managed object property")
_CfprVnicSanConnPolicyName_Type = SnmpAdminString
_CfprVnicSanConnPolicyName_Object = MibTableColumn
cfprVnicSanConnPolicyName = _CfprVnicSanConnPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 7),
    _CfprVnicSanConnPolicyName_Type()
)
cfprVnicSanConnPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyName.setDescription("Cisco Firepower vnic:SanConnPolicy:name managed object property")
_CfprVnicSanConnPolicyPolicyLevel_Type = Gauge32
_CfprVnicSanConnPolicyPolicyLevel_Object = MibTableColumn
cfprVnicSanConnPolicyPolicyLevel = _CfprVnicSanConnPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 8),
    _CfprVnicSanConnPolicyPolicyLevel_Type()
)
cfprVnicSanConnPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyPolicyLevel.setDescription("Cisco Firepower vnic:SanConnPolicy:policyLevel managed object property")
_CfprVnicSanConnPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicSanConnPolicyPolicyOwner_Object = MibTableColumn
cfprVnicSanConnPolicyPolicyOwner = _CfprVnicSanConnPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 61, 1, 9),
    _CfprVnicSanConnPolicyPolicyOwner_Type()
)
cfprVnicSanConnPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnPolicyPolicyOwner.setDescription("Cisco Firepower vnic:SanConnPolicy:policyOwner managed object property")
_CfprVnicSanConnTemplTable_Object = MibTable
cfprVnicSanConnTemplTable = _CfprVnicSanConnTemplTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62)
)
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplTable.setDescription("Cisco Firepower vnic:SanConnTempl managed object table")
_CfprVnicSanConnTemplEntry_Object = MibTableRow
cfprVnicSanConnTemplEntry = _CfprVnicSanConnTemplEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1)
)
cfprVnicSanConnTemplEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicSanConnTemplInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplEntry.setDescription("Entry for the cfprVnicSanConnTemplTable table.")
_CfprVnicSanConnTemplInstanceId_Type = CfprManagedObjectId
_CfprVnicSanConnTemplInstanceId_Object = MibTableColumn
cfprVnicSanConnTemplInstanceId = _CfprVnicSanConnTemplInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 1),
    _CfprVnicSanConnTemplInstanceId_Type()
)
cfprVnicSanConnTemplInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicSanConnTemplDn_Type = CfprManagedObjectDn
_CfprVnicSanConnTemplDn_Object = MibTableColumn
cfprVnicSanConnTemplDn = _CfprVnicSanConnTemplDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 2),
    _CfprVnicSanConnTemplDn_Type()
)
cfprVnicSanConnTemplDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplDn.setDescription("Cisco Firepower vnic:SanConnTempl:dn managed object property")
_CfprVnicSanConnTemplRn_Type = SnmpAdminString
_CfprVnicSanConnTemplRn_Object = MibTableColumn
cfprVnicSanConnTemplRn = _CfprVnicSanConnTemplRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 3),
    _CfprVnicSanConnTemplRn_Type()
)
cfprVnicSanConnTemplRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplRn.setDescription("Cisco Firepower vnic:SanConnTempl:rn managed object property")
_CfprVnicSanConnTemplDescr_Type = SnmpAdminString
_CfprVnicSanConnTemplDescr_Object = MibTableColumn
cfprVnicSanConnTemplDescr = _CfprVnicSanConnTemplDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 4),
    _CfprVnicSanConnTemplDescr_Type()
)
cfprVnicSanConnTemplDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplDescr.setDescription("Cisco Firepower vnic:SanConnTempl:descr managed object property")
_CfprVnicSanConnTemplIdentPoolName_Type = SnmpAdminString
_CfprVnicSanConnTemplIdentPoolName_Object = MibTableColumn
cfprVnicSanConnTemplIdentPoolName = _CfprVnicSanConnTemplIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 5),
    _CfprVnicSanConnTemplIdentPoolName_Type()
)
cfprVnicSanConnTemplIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplIdentPoolName.setDescription("Cisco Firepower vnic:SanConnTempl:identPoolName managed object property")
_CfprVnicSanConnTemplIntId_Type = SnmpAdminString
_CfprVnicSanConnTemplIntId_Object = MibTableColumn
cfprVnicSanConnTemplIntId = _CfprVnicSanConnTemplIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 6),
    _CfprVnicSanConnTemplIntId_Type()
)
cfprVnicSanConnTemplIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplIntId.setDescription("Cisco Firepower vnic:SanConnTempl:intId managed object property")
_CfprVnicSanConnTemplMaxDataFieldSize_Type = Gauge32
_CfprVnicSanConnTemplMaxDataFieldSize_Object = MibTableColumn
cfprVnicSanConnTemplMaxDataFieldSize = _CfprVnicSanConnTemplMaxDataFieldSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 7),
    _CfprVnicSanConnTemplMaxDataFieldSize_Type()
)
cfprVnicSanConnTemplMaxDataFieldSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplMaxDataFieldSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplMaxDataFieldSize.setDescription("Cisco Firepower vnic:SanConnTempl:maxDataFieldSize managed object property")
_CfprVnicSanConnTemplName_Type = SnmpAdminString
_CfprVnicSanConnTemplName_Object = MibTableColumn
cfprVnicSanConnTemplName = _CfprVnicSanConnTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 8),
    _CfprVnicSanConnTemplName_Type()
)
cfprVnicSanConnTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplName.setDescription("Cisco Firepower vnic:SanConnTempl:name managed object property")
_CfprVnicSanConnTemplNwCtrlPolicyName_Type = SnmpAdminString
_CfprVnicSanConnTemplNwCtrlPolicyName_Object = MibTableColumn
cfprVnicSanConnTemplNwCtrlPolicyName = _CfprVnicSanConnTemplNwCtrlPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 9),
    _CfprVnicSanConnTemplNwCtrlPolicyName_Type()
)
cfprVnicSanConnTemplNwCtrlPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplNwCtrlPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplNwCtrlPolicyName.setDescription("Cisco Firepower vnic:SanConnTempl:nwCtrlPolicyName managed object property")
_CfprVnicSanConnTemplOperIdentPoolName_Type = SnmpAdminString
_CfprVnicSanConnTemplOperIdentPoolName_Object = MibTableColumn
cfprVnicSanConnTemplOperIdentPoolName = _CfprVnicSanConnTemplOperIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 10),
    _CfprVnicSanConnTemplOperIdentPoolName_Type()
)
cfprVnicSanConnTemplOperIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplOperIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplOperIdentPoolName.setDescription("Cisco Firepower vnic:SanConnTempl:operIdentPoolName managed object property")
_CfprVnicSanConnTemplOperQosPolicyName_Type = SnmpAdminString
_CfprVnicSanConnTemplOperQosPolicyName_Object = MibTableColumn
cfprVnicSanConnTemplOperQosPolicyName = _CfprVnicSanConnTemplOperQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 11),
    _CfprVnicSanConnTemplOperQosPolicyName_Type()
)
cfprVnicSanConnTemplOperQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplOperQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplOperQosPolicyName.setDescription("Cisco Firepower vnic:SanConnTempl:operQosPolicyName managed object property")
_CfprVnicSanConnTemplOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicSanConnTemplOperStatsPolicyName_Object = MibTableColumn
cfprVnicSanConnTemplOperStatsPolicyName = _CfprVnicSanConnTemplOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 12),
    _CfprVnicSanConnTemplOperStatsPolicyName_Type()
)
cfprVnicSanConnTemplOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplOperStatsPolicyName.setDescription("Cisco Firepower vnic:SanConnTempl:operStatsPolicyName managed object property")
_CfprVnicSanConnTemplPinToGroupName_Type = SnmpAdminString
_CfprVnicSanConnTemplPinToGroupName_Object = MibTableColumn
cfprVnicSanConnTemplPinToGroupName = _CfprVnicSanConnTemplPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 13),
    _CfprVnicSanConnTemplPinToGroupName_Type()
)
cfprVnicSanConnTemplPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplPinToGroupName.setDescription("Cisco Firepower vnic:SanConnTempl:pinToGroupName managed object property")
_CfprVnicSanConnTemplPolicyLevel_Type = Gauge32
_CfprVnicSanConnTemplPolicyLevel_Object = MibTableColumn
cfprVnicSanConnTemplPolicyLevel = _CfprVnicSanConnTemplPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 14),
    _CfprVnicSanConnTemplPolicyLevel_Type()
)
cfprVnicSanConnTemplPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplPolicyLevel.setDescription("Cisco Firepower vnic:SanConnTempl:policyLevel managed object property")
_CfprVnicSanConnTemplPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicSanConnTemplPolicyOwner_Object = MibTableColumn
cfprVnicSanConnTemplPolicyOwner = _CfprVnicSanConnTemplPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 15),
    _CfprVnicSanConnTemplPolicyOwner_Type()
)
cfprVnicSanConnTemplPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplPolicyOwner.setDescription("Cisco Firepower vnic:SanConnTempl:policyOwner managed object property")
_CfprVnicSanConnTemplQosPolicyName_Type = SnmpAdminString
_CfprVnicSanConnTemplQosPolicyName_Object = MibTableColumn
cfprVnicSanConnTemplQosPolicyName = _CfprVnicSanConnTemplQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 16),
    _CfprVnicSanConnTemplQosPolicyName_Type()
)
cfprVnicSanConnTemplQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplQosPolicyName.setDescription("Cisco Firepower vnic:SanConnTempl:qosPolicyName managed object property")
_CfprVnicSanConnTemplStatsPolicyName_Type = SnmpAdminString
_CfprVnicSanConnTemplStatsPolicyName_Object = MibTableColumn
cfprVnicSanConnTemplStatsPolicyName = _CfprVnicSanConnTemplStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 17),
    _CfprVnicSanConnTemplStatsPolicyName_Type()
)
cfprVnicSanConnTemplStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplStatsPolicyName.setDescription("Cisco Firepower vnic:SanConnTempl:statsPolicyName managed object property")
_CfprVnicSanConnTemplSwitchId_Type = CfprNetworkSwitchId
_CfprVnicSanConnTemplSwitchId_Object = MibTableColumn
cfprVnicSanConnTemplSwitchId = _CfprVnicSanConnTemplSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 18),
    _CfprVnicSanConnTemplSwitchId_Type()
)
cfprVnicSanConnTemplSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplSwitchId.setDescription("Cisco Firepower vnic:SanConnTempl:switchId managed object property")
_CfprVnicSanConnTemplTarget_Type = CfprVnicSanConnTemplTarget
_CfprVnicSanConnTemplTarget_Object = MibTableColumn
cfprVnicSanConnTemplTarget = _CfprVnicSanConnTemplTarget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 19),
    _CfprVnicSanConnTemplTarget_Type()
)
cfprVnicSanConnTemplTarget.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplTarget.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplTarget.setDescription("Cisco Firepower vnic:SanConnTempl:target managed object property")
_CfprVnicSanConnTemplTemplType_Type = CfprVnicTemplateType
_CfprVnicSanConnTemplTemplType_Object = MibTableColumn
cfprVnicSanConnTemplTemplType = _CfprVnicSanConnTemplTemplType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 62, 1, 20),
    _CfprVnicSanConnTemplTemplType_Type()
)
cfprVnicSanConnTemplTemplType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplTemplType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicSanConnTemplTemplType.setDescription("Cisco Firepower vnic:SanConnTempl:templType managed object property")
_CfprVnicScsiTable_Object = MibTable
cfprVnicScsiTable = _CfprVnicScsiTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63)
)
if mibBuilder.loadTexts:
    cfprVnicScsiTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiTable.setDescription("Cisco Firepower vnic:Scsi managed object table")
_CfprVnicScsiEntry_Object = MibTableRow
cfprVnicScsiEntry = _CfprVnicScsiEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1)
)
cfprVnicScsiEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicScsiInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicScsiEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiEntry.setDescription("Entry for the cfprVnicScsiTable table.")
_CfprVnicScsiInstanceId_Type = CfprManagedObjectId
_CfprVnicScsiInstanceId_Object = MibTableColumn
cfprVnicScsiInstanceId = _CfprVnicScsiInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 1),
    _CfprVnicScsiInstanceId_Type()
)
cfprVnicScsiInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicScsiInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicScsiDn_Type = CfprManagedObjectDn
_CfprVnicScsiDn_Object = MibTableColumn
cfprVnicScsiDn = _CfprVnicScsiDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 2),
    _CfprVnicScsiDn_Type()
)
cfprVnicScsiDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiDn.setDescription("Cisco Firepower vnic:Scsi:dn managed object property")
_CfprVnicScsiRn_Type = SnmpAdminString
_CfprVnicScsiRn_Object = MibTableColumn
cfprVnicScsiRn = _CfprVnicScsiRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 3),
    _CfprVnicScsiRn_Type()
)
cfprVnicScsiRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiRn.setDescription("Cisco Firepower vnic:Scsi:rn managed object property")
_CfprVnicScsiAdaptorProfileName_Type = SnmpAdminString
_CfprVnicScsiAdaptorProfileName_Object = MibTableColumn
cfprVnicScsiAdaptorProfileName = _CfprVnicScsiAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 4),
    _CfprVnicScsiAdaptorProfileName_Type()
)
cfprVnicScsiAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiAdaptorProfileName.setDescription("Cisco Firepower vnic:Scsi:adaptorProfileName managed object property")
_CfprVnicScsiAdminHostPort_Type = CfprFabricHostPortId
_CfprVnicScsiAdminHostPort_Object = MibTableColumn
cfprVnicScsiAdminHostPort = _CfprVnicScsiAdminHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 5),
    _CfprVnicScsiAdminHostPort_Type()
)
cfprVnicScsiAdminHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiAdminHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiAdminHostPort.setDescription("Cisco Firepower vnic:Scsi:adminHostPort managed object property")
_CfprVnicScsiAdminVcon_Type = SnmpAdminString
_CfprVnicScsiAdminVcon_Object = MibTableColumn
cfprVnicScsiAdminVcon = _CfprVnicScsiAdminVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 6),
    _CfprVnicScsiAdminVcon_Type()
)
cfprVnicScsiAdminVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiAdminVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiAdminVcon.setDescription("Cisco Firepower vnic:Scsi:adminVcon managed object property")
_CfprVnicScsiAppRole_Type = CfprVnicAppRole
_CfprVnicScsiAppRole_Object = MibTableColumn
cfprVnicScsiAppRole = _CfprVnicScsiAppRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 7),
    _CfprVnicScsiAppRole_Type()
)
cfprVnicScsiAppRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiAppRole.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiAppRole.setDescription("Cisco Firepower vnic:Scsi:appRole managed object property")
_CfprVnicScsiBootDev_Type = CfprVnicVnicBootDev
_CfprVnicScsiBootDev_Object = MibTableColumn
cfprVnicScsiBootDev = _CfprVnicScsiBootDev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 8),
    _CfprVnicScsiBootDev_Type()
)
cfprVnicScsiBootDev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiBootDev.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiBootDev.setDescription("Cisco Firepower vnic:Scsi:bootDev managed object property")
_CfprVnicScsiConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicScsiConfigQualifier_Object = MibTableColumn
cfprVnicScsiConfigQualifier = _CfprVnicScsiConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 9),
    _CfprVnicScsiConfigQualifier_Type()
)
cfprVnicScsiConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiConfigQualifier.setDescription("Cisco Firepower vnic:Scsi:configQualifier managed object property")
_CfprVnicScsiConfigState_Type = CfprLsConfigState
_CfprVnicScsiConfigState_Object = MibTableColumn
cfprVnicScsiConfigState = _CfprVnicScsiConfigState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 10),
    _CfprVnicScsiConfigState_Type()
)
cfprVnicScsiConfigState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiConfigState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiConfigState.setDescription("Cisco Firepower vnic:Scsi:configState managed object property")
_CfprVnicScsiEquipmentDn_Type = SnmpAdminString
_CfprVnicScsiEquipmentDn_Object = MibTableColumn
cfprVnicScsiEquipmentDn = _CfprVnicScsiEquipmentDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 11),
    _CfprVnicScsiEquipmentDn_Type()
)
cfprVnicScsiEquipmentDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiEquipmentDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiEquipmentDn.setDescription("Cisco Firepower vnic:Scsi:equipmentDn managed object property")
_CfprVnicScsiIdentPoolName_Type = SnmpAdminString
_CfprVnicScsiIdentPoolName_Object = MibTableColumn
cfprVnicScsiIdentPoolName = _CfprVnicScsiIdentPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 12),
    _CfprVnicScsiIdentPoolName_Type()
)
cfprVnicScsiIdentPoolName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIdentPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIdentPoolName.setDescription("Cisco Firepower vnic:Scsi:identPoolName managed object property")
_CfprVnicScsiInstType_Type = CfprVnicInstantiation
_CfprVnicScsiInstType_Object = MibTableColumn
cfprVnicScsiInstType = _CfprVnicScsiInstType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 13),
    _CfprVnicScsiInstType_Type()
)
cfprVnicScsiInstType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiInstType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiInstType.setDescription("Cisco Firepower vnic:Scsi:instType managed object property")
_CfprVnicScsiName_Type = SnmpAdminString
_CfprVnicScsiName_Object = MibTableColumn
cfprVnicScsiName = _CfprVnicScsiName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 14),
    _CfprVnicScsiName_Type()
)
cfprVnicScsiName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiName.setDescription("Cisco Firepower vnic:Scsi:name managed object property")
_CfprVnicScsiNwTemplName_Type = SnmpAdminString
_CfprVnicScsiNwTemplName_Object = MibTableColumn
cfprVnicScsiNwTemplName = _CfprVnicScsiNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 15),
    _CfprVnicScsiNwTemplName_Type()
)
cfprVnicScsiNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiNwTemplName.setDescription("Cisco Firepower vnic:Scsi:nwTemplName managed object property")
_CfprVnicScsiOperHostPort_Type = CfprVnicVnicOperHostPort
_CfprVnicScsiOperHostPort_Object = MibTableColumn
cfprVnicScsiOperHostPort = _CfprVnicScsiOperHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 16),
    _CfprVnicScsiOperHostPort_Type()
)
cfprVnicScsiOperHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiOperHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiOperHostPort.setDescription("Cisco Firepower vnic:Scsi:operHostPort managed object property")
_CfprVnicScsiOperOrder_Type = Gauge32
_CfprVnicScsiOperOrder_Object = MibTableColumn
cfprVnicScsiOperOrder = _CfprVnicScsiOperOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 17),
    _CfprVnicScsiOperOrder_Type()
)
cfprVnicScsiOperOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiOperOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiOperOrder.setDescription("Cisco Firepower vnic:Scsi:operOrder managed object property")
_CfprVnicScsiOperSpeed_Type = Gauge32
_CfprVnicScsiOperSpeed_Object = MibTableColumn
cfprVnicScsiOperSpeed = _CfprVnicScsiOperSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 18),
    _CfprVnicScsiOperSpeed_Type()
)
cfprVnicScsiOperSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiOperSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiOperSpeed.setDescription("Cisco Firepower vnic:Scsi:operSpeed managed object property")
_CfprVnicScsiOperStatsPolicyName_Type = SnmpAdminString
_CfprVnicScsiOperStatsPolicyName_Object = MibTableColumn
cfprVnicScsiOperStatsPolicyName = _CfprVnicScsiOperStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 19),
    _CfprVnicScsiOperStatsPolicyName_Type()
)
cfprVnicScsiOperStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiOperStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiOperStatsPolicyName.setDescription("Cisco Firepower vnic:Scsi:operStatsPolicyName managed object property")
_CfprVnicScsiOperVcon_Type = SnmpAdminString
_CfprVnicScsiOperVcon_Object = MibTableColumn
cfprVnicScsiOperVcon = _CfprVnicScsiOperVcon_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 20),
    _CfprVnicScsiOperVcon_Type()
)
cfprVnicScsiOperVcon.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiOperVcon.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiOperVcon.setDescription("Cisco Firepower vnic:Scsi:operVcon managed object property")
_CfprVnicScsiOrder_Type = Gauge32
_CfprVnicScsiOrder_Object = MibTableColumn
cfprVnicScsiOrder = _CfprVnicScsiOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 21),
    _CfprVnicScsiOrder_Type()
)
cfprVnicScsiOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiOrder.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiOrder.setDescription("Cisco Firepower vnic:Scsi:order managed object property")
_CfprVnicScsiOwner_Type = CfprVnicConnectionOwner
_CfprVnicScsiOwner_Object = MibTableColumn
cfprVnicScsiOwner = _CfprVnicScsiOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 22),
    _CfprVnicScsiOwner_Type()
)
cfprVnicScsiOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiOwner.setDescription("Cisco Firepower vnic:Scsi:owner managed object property")
_CfprVnicScsiPinToGroupName_Type = SnmpAdminString
_CfprVnicScsiPinToGroupName_Object = MibTableColumn
cfprVnicScsiPinToGroupName = _CfprVnicScsiPinToGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 23),
    _CfprVnicScsiPinToGroupName_Type()
)
cfprVnicScsiPinToGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiPinToGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiPinToGroupName.setDescription("Cisco Firepower vnic:Scsi:pinToGroupName managed object property")
_CfprVnicScsiQosPolicyName_Type = SnmpAdminString
_CfprVnicScsiQosPolicyName_Object = MibTableColumn
cfprVnicScsiQosPolicyName = _CfprVnicScsiQosPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 24),
    _CfprVnicScsiQosPolicyName_Type()
)
cfprVnicScsiQosPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiQosPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiQosPolicyName.setDescription("Cisco Firepower vnic:Scsi:qosPolicyName managed object property")
_CfprVnicScsiStatsPolicyName_Type = SnmpAdminString
_CfprVnicScsiStatsPolicyName_Object = MibTableColumn
cfprVnicScsiStatsPolicyName = _CfprVnicScsiStatsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 25),
    _CfprVnicScsiStatsPolicyName_Type()
)
cfprVnicScsiStatsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiStatsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiStatsPolicyName.setDescription("Cisco Firepower vnic:Scsi:statsPolicyName managed object property")
_CfprVnicScsiSwitchId_Type = CfprNetworkSwitchId
_CfprVnicScsiSwitchId_Object = MibTableColumn
cfprVnicScsiSwitchId = _CfprVnicScsiSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 26),
    _CfprVnicScsiSwitchId_Type()
)
cfprVnicScsiSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiSwitchId.setDescription("Cisco Firepower vnic:Scsi:switchId managed object property")
_CfprVnicScsiType_Type = CfprVnicScsiType
_CfprVnicScsiType_Object = MibTableColumn
cfprVnicScsiType = _CfprVnicScsiType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 63, 1, 27),
    _CfprVnicScsiType_Type()
)
cfprVnicScsiType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiType.setDescription("Cisco Firepower vnic:Scsi:type managed object property")
_CfprVnicScsiIfTable_Object = MibTable
cfprVnicScsiIfTable = _CfprVnicScsiIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64)
)
if mibBuilder.loadTexts:
    cfprVnicScsiIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfTable.setDescription("Cisco Firepower vnic:ScsiIf managed object table")
_CfprVnicScsiIfEntry_Object = MibTableRow
cfprVnicScsiIfEntry = _CfprVnicScsiIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1)
)
cfprVnicScsiIfEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicScsiIfInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicScsiIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfEntry.setDescription("Entry for the cfprVnicScsiIfTable table.")
_CfprVnicScsiIfInstanceId_Type = CfprManagedObjectId
_CfprVnicScsiIfInstanceId_Object = MibTableColumn
cfprVnicScsiIfInstanceId = _CfprVnicScsiIfInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 1),
    _CfprVnicScsiIfInstanceId_Type()
)
cfprVnicScsiIfInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicScsiIfInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicScsiIfDn_Type = CfprManagedObjectDn
_CfprVnicScsiIfDn_Object = MibTableColumn
cfprVnicScsiIfDn = _CfprVnicScsiIfDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 2),
    _CfprVnicScsiIfDn_Type()
)
cfprVnicScsiIfDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfDn.setDescription("Cisco Firepower vnic:ScsiIf:dn managed object property")
_CfprVnicScsiIfRn_Type = SnmpAdminString
_CfprVnicScsiIfRn_Object = MibTableColumn
cfprVnicScsiIfRn = _CfprVnicScsiIfRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 3),
    _CfprVnicScsiIfRn_Type()
)
cfprVnicScsiIfRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfRn.setDescription("Cisco Firepower vnic:ScsiIf:rn managed object property")
_CfprVnicScsiIfAddr_Type = Unsigned64
_CfprVnicScsiIfAddr_Object = MibTableColumn
cfprVnicScsiIfAddr = _CfprVnicScsiIfAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 4),
    _CfprVnicScsiIfAddr_Type()
)
cfprVnicScsiIfAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfAddr.setDescription("Cisco Firepower vnic:ScsiIf:addr managed object property")
_CfprVnicScsiIfConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicScsiIfConfigQualifier_Object = MibTableColumn
cfprVnicScsiIfConfigQualifier = _CfprVnicScsiIfConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 5),
    _CfprVnicScsiIfConfigQualifier_Type()
)
cfprVnicScsiIfConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfConfigQualifier.setDescription("Cisco Firepower vnic:ScsiIf:configQualifier managed object property")
_CfprVnicScsiIfName_Type = SnmpAdminString
_CfprVnicScsiIfName_Object = MibTableColumn
cfprVnicScsiIfName = _CfprVnicScsiIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 6),
    _CfprVnicScsiIfName_Type()
)
cfprVnicScsiIfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfName.setDescription("Cisco Firepower vnic:ScsiIf:name managed object property")
_CfprVnicScsiIfOperState_Type = CfprVnicIfOperState
_CfprVnicScsiIfOperState_Object = MibTableColumn
cfprVnicScsiIfOperState = _CfprVnicScsiIfOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 7),
    _CfprVnicScsiIfOperState_Type()
)
cfprVnicScsiIfOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOperState.setDescription("Cisco Firepower vnic:ScsiIf:operState managed object property")
_CfprVnicScsiIfOperVnetDn_Type = SnmpAdminString
_CfprVnicScsiIfOperVnetDn_Object = MibTableColumn
cfprVnicScsiIfOperVnetDn = _CfprVnicScsiIfOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 8),
    _CfprVnicScsiIfOperVnetDn_Type()
)
cfprVnicScsiIfOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOperVnetDn.setDescription("Cisco Firepower vnic:ScsiIf:operVnetDn managed object property")
_CfprVnicScsiIfOperVnetName_Type = SnmpAdminString
_CfprVnicScsiIfOperVnetName_Object = MibTableColumn
cfprVnicScsiIfOperVnetName = _CfprVnicScsiIfOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 9),
    _CfprVnicScsiIfOperVnetName_Type()
)
cfprVnicScsiIfOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOperVnetName.setDescription("Cisco Firepower vnic:ScsiIf:operVnetName managed object property")
_CfprVnicScsiIfOwner_Type = CfprVnicConnectionOwner
_CfprVnicScsiIfOwner_Object = MibTableColumn
cfprVnicScsiIfOwner = _CfprVnicScsiIfOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 10),
    _CfprVnicScsiIfOwner_Type()
)
cfprVnicScsiIfOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfOwner.setDescription("Cisco Firepower vnic:ScsiIf:owner managed object property")
_CfprVnicScsiIfPubNwId_Type = Gauge32
_CfprVnicScsiIfPubNwId_Object = MibTableColumn
cfprVnicScsiIfPubNwId = _CfprVnicScsiIfPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 11),
    _CfprVnicScsiIfPubNwId_Type()
)
cfprVnicScsiIfPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfPubNwId.setDescription("Cisco Firepower vnic:ScsiIf:pubNwId managed object property")
_CfprVnicScsiIfSharing_Type = CfprFabricVlanSharingType
_CfprVnicScsiIfSharing_Object = MibTableColumn
cfprVnicScsiIfSharing = _CfprVnicScsiIfSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 12),
    _CfprVnicScsiIfSharing_Type()
)
cfprVnicScsiIfSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfSharing.setDescription("Cisco Firepower vnic:ScsiIf:sharing managed object property")
_CfprVnicScsiIfSwitchId_Type = CfprNetworkSwitchId
_CfprVnicScsiIfSwitchId_Object = MibTableColumn
cfprVnicScsiIfSwitchId = _CfprVnicScsiIfSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 13),
    _CfprVnicScsiIfSwitchId_Type()
)
cfprVnicScsiIfSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfSwitchId.setDescription("Cisco Firepower vnic:ScsiIf:switchId managed object property")
_CfprVnicScsiIfType_Type = CfprVnicAScsiIfType
_CfprVnicScsiIfType_Object = MibTableColumn
cfprVnicScsiIfType = _CfprVnicScsiIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 14),
    _CfprVnicScsiIfType_Type()
)
cfprVnicScsiIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfType.setDescription("Cisco Firepower vnic:ScsiIf:type managed object property")
_CfprVnicScsiIfVnet_Type = Gauge32
_CfprVnicScsiIfVnet_Object = MibTableColumn
cfprVnicScsiIfVnet = _CfprVnicScsiIfVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 64, 1, 15),
    _CfprVnicScsiIfVnet_Type()
)
cfprVnicScsiIfVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicScsiIfVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicScsiIfVnet.setDescription("Cisco Firepower vnic:ScsiIf:vnet managed object property")
_CfprVnicUsnicConPolicyTable_Object = MibTable
cfprVnicUsnicConPolicyTable = _CfprVnicUsnicConPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65)
)
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyTable.setDescription("Cisco Firepower vnic:UsnicConPolicy managed object table")
_CfprVnicUsnicConPolicyEntry_Object = MibTableRow
cfprVnicUsnicConPolicyEntry = _CfprVnicUsnicConPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1)
)
cfprVnicUsnicConPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicUsnicConPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyEntry.setDescription("Entry for the cfprVnicUsnicConPolicyTable table.")
_CfprVnicUsnicConPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicUsnicConPolicyInstanceId_Object = MibTableColumn
cfprVnicUsnicConPolicyInstanceId = _CfprVnicUsnicConPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 1),
    _CfprVnicUsnicConPolicyInstanceId_Type()
)
cfprVnicUsnicConPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicUsnicConPolicyDn_Type = CfprManagedObjectDn
_CfprVnicUsnicConPolicyDn_Object = MibTableColumn
cfprVnicUsnicConPolicyDn = _CfprVnicUsnicConPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 2),
    _CfprVnicUsnicConPolicyDn_Type()
)
cfprVnicUsnicConPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyDn.setDescription("Cisco Firepower vnic:UsnicConPolicy:dn managed object property")
_CfprVnicUsnicConPolicyRn_Type = SnmpAdminString
_CfprVnicUsnicConPolicyRn_Object = MibTableColumn
cfprVnicUsnicConPolicyRn = _CfprVnicUsnicConPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 3),
    _CfprVnicUsnicConPolicyRn_Type()
)
cfprVnicUsnicConPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRn.setDescription("Cisco Firepower vnic:UsnicConPolicy:rn managed object property")
_CfprVnicUsnicConPolicyAdaptorProfileName_Type = SnmpAdminString
_CfprVnicUsnicConPolicyAdaptorProfileName_Object = MibTableColumn
cfprVnicUsnicConPolicyAdaptorProfileName = _CfprVnicUsnicConPolicyAdaptorProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 4),
    _CfprVnicUsnicConPolicyAdaptorProfileName_Type()
)
cfprVnicUsnicConPolicyAdaptorProfileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyAdaptorProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyAdaptorProfileName.setDescription("Cisco Firepower vnic:UsnicConPolicy:adaptorProfileName managed object property")
_CfprVnicUsnicConPolicyDescr_Type = SnmpAdminString
_CfprVnicUsnicConPolicyDescr_Object = MibTableColumn
cfprVnicUsnicConPolicyDescr = _CfprVnicUsnicConPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 5),
    _CfprVnicUsnicConPolicyDescr_Type()
)
cfprVnicUsnicConPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyDescr.setDescription("Cisco Firepower vnic:UsnicConPolicy:descr managed object property")
_CfprVnicUsnicConPolicyIntId_Type = SnmpAdminString
_CfprVnicUsnicConPolicyIntId_Object = MibTableColumn
cfprVnicUsnicConPolicyIntId = _CfprVnicUsnicConPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 6),
    _CfprVnicUsnicConPolicyIntId_Type()
)
cfprVnicUsnicConPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyIntId.setDescription("Cisco Firepower vnic:UsnicConPolicy:intId managed object property")
_CfprVnicUsnicConPolicyName_Type = SnmpAdminString
_CfprVnicUsnicConPolicyName_Object = MibTableColumn
cfprVnicUsnicConPolicyName = _CfprVnicUsnicConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 7),
    _CfprVnicUsnicConPolicyName_Type()
)
cfprVnicUsnicConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyName.setDescription("Cisco Firepower vnic:UsnicConPolicy:name managed object property")
_CfprVnicUsnicConPolicyPolicyLevel_Type = Gauge32
_CfprVnicUsnicConPolicyPolicyLevel_Object = MibTableColumn
cfprVnicUsnicConPolicyPolicyLevel = _CfprVnicUsnicConPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 8),
    _CfprVnicUsnicConPolicyPolicyLevel_Type()
)
cfprVnicUsnicConPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyPolicyLevel.setDescription("Cisco Firepower vnic:UsnicConPolicy:policyLevel managed object property")
_CfprVnicUsnicConPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicUsnicConPolicyPolicyOwner_Object = MibTableColumn
cfprVnicUsnicConPolicyPolicyOwner = _CfprVnicUsnicConPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 9),
    _CfprVnicUsnicConPolicyPolicyOwner_Type()
)
cfprVnicUsnicConPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyPolicyOwner.setDescription("Cisco Firepower vnic:UsnicConPolicy:policyOwner managed object property")
_CfprVnicUsnicConPolicyUsnicCount_Type = Gauge32
_CfprVnicUsnicConPolicyUsnicCount_Object = MibTableColumn
cfprVnicUsnicConPolicyUsnicCount = _CfprVnicUsnicConPolicyUsnicCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 65, 1, 10),
    _CfprVnicUsnicConPolicyUsnicCount_Type()
)
cfprVnicUsnicConPolicyUsnicCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyUsnicCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyUsnicCount.setDescription("Cisco Firepower vnic:UsnicConPolicy:usnicCount managed object property")
_CfprVnicUsnicConPolicyRefTable_Object = MibTable
cfprVnicUsnicConPolicyRefTable = _CfprVnicUsnicConPolicyRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 66)
)
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefTable.setDescription("Cisco Firepower vnic:UsnicConPolicyRef managed object table")
_CfprVnicUsnicConPolicyRefEntry_Object = MibTableRow
cfprVnicUsnicConPolicyRefEntry = _CfprVnicUsnicConPolicyRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 66, 1)
)
cfprVnicUsnicConPolicyRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicUsnicConPolicyRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefEntry.setDescription("Entry for the cfprVnicUsnicConPolicyRefTable table.")
_CfprVnicUsnicConPolicyRefInstanceId_Type = CfprManagedObjectId
_CfprVnicUsnicConPolicyRefInstanceId_Object = MibTableColumn
cfprVnicUsnicConPolicyRefInstanceId = _CfprVnicUsnicConPolicyRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 66, 1, 1),
    _CfprVnicUsnicConPolicyRefInstanceId_Type()
)
cfprVnicUsnicConPolicyRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicUsnicConPolicyRefDn_Type = CfprManagedObjectDn
_CfprVnicUsnicConPolicyRefDn_Object = MibTableColumn
cfprVnicUsnicConPolicyRefDn = _CfprVnicUsnicConPolicyRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 66, 1, 2),
    _CfprVnicUsnicConPolicyRefDn_Type()
)
cfprVnicUsnicConPolicyRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefDn.setDescription("Cisco Firepower vnic:UsnicConPolicyRef:dn managed object property")
_CfprVnicUsnicConPolicyRefRn_Type = SnmpAdminString
_CfprVnicUsnicConPolicyRefRn_Object = MibTableColumn
cfprVnicUsnicConPolicyRefRn = _CfprVnicUsnicConPolicyRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 66, 1, 3),
    _CfprVnicUsnicConPolicyRefRn_Type()
)
cfprVnicUsnicConPolicyRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefRn.setDescription("Cisco Firepower vnic:UsnicConPolicyRef:rn managed object property")
_CfprVnicUsnicConPolicyRefConPolicyName_Type = SnmpAdminString
_CfprVnicUsnicConPolicyRefConPolicyName_Object = MibTableColumn
cfprVnicUsnicConPolicyRefConPolicyName = _CfprVnicUsnicConPolicyRefConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 66, 1, 4),
    _CfprVnicUsnicConPolicyRefConPolicyName_Type()
)
cfprVnicUsnicConPolicyRefConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefConPolicyName.setDescription("Cisco Firepower vnic:UsnicConPolicyRef:conPolicyName managed object property")
_CfprVnicUsnicConPolicyRefOperConPolicyName_Type = SnmpAdminString
_CfprVnicUsnicConPolicyRefOperConPolicyName_Object = MibTableColumn
cfprVnicUsnicConPolicyRefOperConPolicyName = _CfprVnicUsnicConPolicyRefOperConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 66, 1, 5),
    _CfprVnicUsnicConPolicyRefOperConPolicyName_Type()
)
cfprVnicUsnicConPolicyRefOperConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefOperConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicUsnicConPolicyRefOperConPolicyName.setDescription("Cisco Firepower vnic:UsnicConPolicyRef:operConPolicyName managed object property")
_CfprVnicVhbaBehPolicyTable_Object = MibTable
cfprVnicVhbaBehPolicyTable = _CfprVnicVhbaBehPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67)
)
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyTable.setDescription("Cisco Firepower vnic:VhbaBehPolicy managed object table")
_CfprVnicVhbaBehPolicyEntry_Object = MibTableRow
cfprVnicVhbaBehPolicyEntry = _CfprVnicVhbaBehPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1)
)
cfprVnicVhbaBehPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicVhbaBehPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyEntry.setDescription("Entry for the cfprVnicVhbaBehPolicyTable table.")
_CfprVnicVhbaBehPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicVhbaBehPolicyInstanceId_Object = MibTableColumn
cfprVnicVhbaBehPolicyInstanceId = _CfprVnicVhbaBehPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 1),
    _CfprVnicVhbaBehPolicyInstanceId_Type()
)
cfprVnicVhbaBehPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicVhbaBehPolicyDn_Type = CfprManagedObjectDn
_CfprVnicVhbaBehPolicyDn_Object = MibTableColumn
cfprVnicVhbaBehPolicyDn = _CfprVnicVhbaBehPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 2),
    _CfprVnicVhbaBehPolicyDn_Type()
)
cfprVnicVhbaBehPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyDn.setDescription("Cisco Firepower vnic:VhbaBehPolicy:dn managed object property")
_CfprVnicVhbaBehPolicyRn_Type = SnmpAdminString
_CfprVnicVhbaBehPolicyRn_Object = MibTableColumn
cfprVnicVhbaBehPolicyRn = _CfprVnicVhbaBehPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 3),
    _CfprVnicVhbaBehPolicyRn_Type()
)
cfprVnicVhbaBehPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyRn.setDescription("Cisco Firepower vnic:VhbaBehPolicy:rn managed object property")
_CfprVnicVhbaBehPolicyAction_Type = CfprVnicDefaultAction
_CfprVnicVhbaBehPolicyAction_Object = MibTableColumn
cfprVnicVhbaBehPolicyAction = _CfprVnicVhbaBehPolicyAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 4),
    _CfprVnicVhbaBehPolicyAction_Type()
)
cfprVnicVhbaBehPolicyAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyAction.setDescription("Cisco Firepower vnic:VhbaBehPolicy:action managed object property")
_CfprVnicVhbaBehPolicyDescr_Type = SnmpAdminString
_CfprVnicVhbaBehPolicyDescr_Object = MibTableColumn
cfprVnicVhbaBehPolicyDescr = _CfprVnicVhbaBehPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 5),
    _CfprVnicVhbaBehPolicyDescr_Type()
)
cfprVnicVhbaBehPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyDescr.setDescription("Cisco Firepower vnic:VhbaBehPolicy:descr managed object property")
_CfprVnicVhbaBehPolicyIntId_Type = SnmpAdminString
_CfprVnicVhbaBehPolicyIntId_Object = MibTableColumn
cfprVnicVhbaBehPolicyIntId = _CfprVnicVhbaBehPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 6),
    _CfprVnicVhbaBehPolicyIntId_Type()
)
cfprVnicVhbaBehPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyIntId.setDescription("Cisco Firepower vnic:VhbaBehPolicy:intId managed object property")
_CfprVnicVhbaBehPolicyName_Type = SnmpAdminString
_CfprVnicVhbaBehPolicyName_Object = MibTableColumn
cfprVnicVhbaBehPolicyName = _CfprVnicVhbaBehPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 7),
    _CfprVnicVhbaBehPolicyName_Type()
)
cfprVnicVhbaBehPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyName.setDescription("Cisco Firepower vnic:VhbaBehPolicy:name managed object property")
_CfprVnicVhbaBehPolicyNwTemplName_Type = SnmpAdminString
_CfprVnicVhbaBehPolicyNwTemplName_Object = MibTableColumn
cfprVnicVhbaBehPolicyNwTemplName = _CfprVnicVhbaBehPolicyNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 8),
    _CfprVnicVhbaBehPolicyNwTemplName_Type()
)
cfprVnicVhbaBehPolicyNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyNwTemplName.setDescription("Cisco Firepower vnic:VhbaBehPolicy:nwTemplName managed object property")
_CfprVnicVhbaBehPolicyPolicyLevel_Type = Gauge32
_CfprVnicVhbaBehPolicyPolicyLevel_Object = MibTableColumn
cfprVnicVhbaBehPolicyPolicyLevel = _CfprVnicVhbaBehPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 9),
    _CfprVnicVhbaBehPolicyPolicyLevel_Type()
)
cfprVnicVhbaBehPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyPolicyLevel.setDescription("Cisco Firepower vnic:VhbaBehPolicy:policyLevel managed object property")
_CfprVnicVhbaBehPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicVhbaBehPolicyPolicyOwner_Object = MibTableColumn
cfprVnicVhbaBehPolicyPolicyOwner = _CfprVnicVhbaBehPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 10),
    _CfprVnicVhbaBehPolicyPolicyOwner_Type()
)
cfprVnicVhbaBehPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyPolicyOwner.setDescription("Cisco Firepower vnic:VhbaBehPolicy:policyOwner managed object property")
_CfprVnicVhbaBehPolicyType_Type = CfprVnicVhbaBehPolicyType
_CfprVnicVhbaBehPolicyType_Object = MibTableColumn
cfprVnicVhbaBehPolicyType = _CfprVnicVhbaBehPolicyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 67, 1, 11),
    _CfprVnicVhbaBehPolicyType_Type()
)
cfprVnicVhbaBehPolicyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVhbaBehPolicyType.setDescription("Cisco Firepower vnic:VhbaBehPolicy:type managed object property")
_CfprVnicVlanTable_Object = MibTable
cfprVnicVlanTable = _CfprVnicVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68)
)
if mibBuilder.loadTexts:
    cfprVnicVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanTable.setDescription("Cisco Firepower vnic:Vlan managed object table")
_CfprVnicVlanEntry_Object = MibTableRow
cfprVnicVlanEntry = _CfprVnicVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1)
)
cfprVnicVlanEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicVlanInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanEntry.setDescription("Entry for the cfprVnicVlanTable table.")
_CfprVnicVlanInstanceId_Type = CfprManagedObjectId
_CfprVnicVlanInstanceId_Object = MibTableColumn
cfprVnicVlanInstanceId = _CfprVnicVlanInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 1),
    _CfprVnicVlanInstanceId_Type()
)
cfprVnicVlanInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicVlanInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicVlanDn_Type = CfprManagedObjectDn
_CfprVnicVlanDn_Object = MibTableColumn
cfprVnicVlanDn = _CfprVnicVlanDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 2),
    _CfprVnicVlanDn_Type()
)
cfprVnicVlanDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanDn.setDescription("Cisco Firepower vnic:Vlan:dn managed object property")
_CfprVnicVlanRn_Type = SnmpAdminString
_CfprVnicVlanRn_Object = MibTableColumn
cfprVnicVlanRn = _CfprVnicVlanRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 3),
    _CfprVnicVlanRn_Type()
)
cfprVnicVlanRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanRn.setDescription("Cisco Firepower vnic:Vlan:rn managed object property")
_CfprVnicVlanConfigQualifier_Type = CfprVnicConfigIssues
_CfprVnicVlanConfigQualifier_Object = MibTableColumn
cfprVnicVlanConfigQualifier = _CfprVnicVlanConfigQualifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 4),
    _CfprVnicVlanConfigQualifier_Type()
)
cfprVnicVlanConfigQualifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanConfigQualifier.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanConfigQualifier.setDescription("Cisco Firepower vnic:Vlan:configQualifier managed object property")
_CfprVnicVlanFltAggr_Type = Unsigned64
_CfprVnicVlanFltAggr_Object = MibTableColumn
cfprVnicVlanFltAggr = _CfprVnicVlanFltAggr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 5),
    _CfprVnicVlanFltAggr_Type()
)
cfprVnicVlanFltAggr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanFltAggr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanFltAggr.setDescription("Cisco Firepower vnic:Vlan:fltAggr managed object property")
_CfprVnicVlanName_Type = SnmpAdminString
_CfprVnicVlanName_Object = MibTableColumn
cfprVnicVlanName = _CfprVnicVlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 6),
    _CfprVnicVlanName_Type()
)
cfprVnicVlanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanName.setDescription("Cisco Firepower vnic:Vlan:name managed object property")
_CfprVnicVlanOperState_Type = CfprVnicIfOperState
_CfprVnicVlanOperState_Object = MibTableColumn
cfprVnicVlanOperState = _CfprVnicVlanOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 7),
    _CfprVnicVlanOperState_Type()
)
cfprVnicVlanOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanOperState.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanOperState.setDescription("Cisco Firepower vnic:Vlan:operState managed object property")
_CfprVnicVlanOperVnetDn_Type = SnmpAdminString
_CfprVnicVlanOperVnetDn_Object = MibTableColumn
cfprVnicVlanOperVnetDn = _CfprVnicVlanOperVnetDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 8),
    _CfprVnicVlanOperVnetDn_Type()
)
cfprVnicVlanOperVnetDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanOperVnetDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanOperVnetDn.setDescription("Cisco Firepower vnic:Vlan:operVnetDn managed object property")
_CfprVnicVlanOperVnetName_Type = SnmpAdminString
_CfprVnicVlanOperVnetName_Object = MibTableColumn
cfprVnicVlanOperVnetName = _CfprVnicVlanOperVnetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 9),
    _CfprVnicVlanOperVnetName_Type()
)
cfprVnicVlanOperVnetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanOperVnetName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanOperVnetName.setDescription("Cisco Firepower vnic:Vlan:operVnetName managed object property")
_CfprVnicVlanOwner_Type = CfprVnicConnectionOwner
_CfprVnicVlanOwner_Object = MibTableColumn
cfprVnicVlanOwner = _CfprVnicVlanOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 10),
    _CfprVnicVlanOwner_Type()
)
cfprVnicVlanOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanOwner.setDescription("Cisco Firepower vnic:Vlan:owner managed object property")
_CfprVnicVlanPubNwId_Type = Gauge32
_CfprVnicVlanPubNwId_Object = MibTableColumn
cfprVnicVlanPubNwId = _CfprVnicVlanPubNwId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 11),
    _CfprVnicVlanPubNwId_Type()
)
cfprVnicVlanPubNwId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanPubNwId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanPubNwId.setDescription("Cisco Firepower vnic:Vlan:pubNwId managed object property")
_CfprVnicVlanSharing_Type = CfprFabricVlanSharingType
_CfprVnicVlanSharing_Object = MibTableColumn
cfprVnicVlanSharing = _CfprVnicVlanSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 12),
    _CfprVnicVlanSharing_Type()
)
cfprVnicVlanSharing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanSharing.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanSharing.setDescription("Cisco Firepower vnic:Vlan:sharing managed object property")
_CfprVnicVlanSwitchId_Type = CfprNetworkSwitchId
_CfprVnicVlanSwitchId_Object = MibTableColumn
cfprVnicVlanSwitchId = _CfprVnicVlanSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 13),
    _CfprVnicVlanSwitchId_Type()
)
cfprVnicVlanSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanSwitchId.setDescription("Cisco Firepower vnic:Vlan:switchId managed object property")
_CfprVnicVlanType_Type = CfprVnicConnectionType
_CfprVnicVlanType_Object = MibTableColumn
cfprVnicVlanType = _CfprVnicVlanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 14),
    _CfprVnicVlanType_Type()
)
cfprVnicVlanType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanType.setDescription("Cisco Firepower vnic:Vlan:type managed object property")
_CfprVnicVlanVlanName_Type = SnmpAdminString
_CfprVnicVlanVlanName_Object = MibTableColumn
cfprVnicVlanVlanName = _CfprVnicVlanVlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 15),
    _CfprVnicVlanVlanName_Type()
)
cfprVnicVlanVlanName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanVlanName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanVlanName.setDescription("Cisco Firepower vnic:Vlan:vlanName managed object property")
_CfprVnicVlanVnet_Type = Gauge32
_CfprVnicVlanVnet_Object = MibTableColumn
cfprVnicVlanVnet = _CfprVnicVlanVnet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 68, 1, 16),
    _CfprVnicVlanVnet_Type()
)
cfprVnicVlanVnet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVlanVnet.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVlanVnet.setDescription("Cisco Firepower vnic:Vlan:vnet managed object property")
_CfprVnicVmqConPolicyTable_Object = MibTable
cfprVnicVmqConPolicyTable = _CfprVnicVmqConPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69)
)
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyTable.setDescription("Cisco Firepower vnic:VmqConPolicy managed object table")
_CfprVnicVmqConPolicyEntry_Object = MibTableRow
cfprVnicVmqConPolicyEntry = _CfprVnicVmqConPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1)
)
cfprVnicVmqConPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicVmqConPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyEntry.setDescription("Entry for the cfprVnicVmqConPolicyTable table.")
_CfprVnicVmqConPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicVmqConPolicyInstanceId_Object = MibTableColumn
cfprVnicVmqConPolicyInstanceId = _CfprVnicVmqConPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 1),
    _CfprVnicVmqConPolicyInstanceId_Type()
)
cfprVnicVmqConPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicVmqConPolicyDn_Type = CfprManagedObjectDn
_CfprVnicVmqConPolicyDn_Object = MibTableColumn
cfprVnicVmqConPolicyDn = _CfprVnicVmqConPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 2),
    _CfprVnicVmqConPolicyDn_Type()
)
cfprVnicVmqConPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyDn.setDescription("Cisco Firepower vnic:VmqConPolicy:dn managed object property")
_CfprVnicVmqConPolicyRn_Type = SnmpAdminString
_CfprVnicVmqConPolicyRn_Object = MibTableColumn
cfprVnicVmqConPolicyRn = _CfprVnicVmqConPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 3),
    _CfprVnicVmqConPolicyRn_Type()
)
cfprVnicVmqConPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRn.setDescription("Cisco Firepower vnic:VmqConPolicy:rn managed object property")
_CfprVnicVmqConPolicyDescr_Type = SnmpAdminString
_CfprVnicVmqConPolicyDescr_Object = MibTableColumn
cfprVnicVmqConPolicyDescr = _CfprVnicVmqConPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 4),
    _CfprVnicVmqConPolicyDescr_Type()
)
cfprVnicVmqConPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyDescr.setDescription("Cisco Firepower vnic:VmqConPolicy:descr managed object property")
_CfprVnicVmqConPolicyIntId_Type = SnmpAdminString
_CfprVnicVmqConPolicyIntId_Object = MibTableColumn
cfprVnicVmqConPolicyIntId = _CfprVnicVmqConPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 5),
    _CfprVnicVmqConPolicyIntId_Type()
)
cfprVnicVmqConPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyIntId.setDescription("Cisco Firepower vnic:VmqConPolicy:intId managed object property")
_CfprVnicVmqConPolicyIntrCount_Type = Gauge32
_CfprVnicVmqConPolicyIntrCount_Object = MibTableColumn
cfprVnicVmqConPolicyIntrCount = _CfprVnicVmqConPolicyIntrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 6),
    _CfprVnicVmqConPolicyIntrCount_Type()
)
cfprVnicVmqConPolicyIntrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyIntrCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyIntrCount.setDescription("Cisco Firepower vnic:VmqConPolicy:intrCount managed object property")
_CfprVnicVmqConPolicyName_Type = SnmpAdminString
_CfprVnicVmqConPolicyName_Object = MibTableColumn
cfprVnicVmqConPolicyName = _CfprVnicVmqConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 7),
    _CfprVnicVmqConPolicyName_Type()
)
cfprVnicVmqConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyName.setDescription("Cisco Firepower vnic:VmqConPolicy:name managed object property")
_CfprVnicVmqConPolicyPolicyLevel_Type = Gauge32
_CfprVnicVmqConPolicyPolicyLevel_Object = MibTableColumn
cfprVnicVmqConPolicyPolicyLevel = _CfprVnicVmqConPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 8),
    _CfprVnicVmqConPolicyPolicyLevel_Type()
)
cfprVnicVmqConPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyPolicyLevel.setDescription("Cisco Firepower vnic:VmqConPolicy:policyLevel managed object property")
_CfprVnicVmqConPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicVmqConPolicyPolicyOwner_Object = MibTableColumn
cfprVnicVmqConPolicyPolicyOwner = _CfprVnicVmqConPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 9),
    _CfprVnicVmqConPolicyPolicyOwner_Type()
)
cfprVnicVmqConPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyPolicyOwner.setDescription("Cisco Firepower vnic:VmqConPolicy:policyOwner managed object property")
_CfprVnicVmqConPolicyVmqCount_Type = Gauge32
_CfprVnicVmqConPolicyVmqCount_Object = MibTableColumn
cfprVnicVmqConPolicyVmqCount = _CfprVnicVmqConPolicyVmqCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 69, 1, 10),
    _CfprVnicVmqConPolicyVmqCount_Type()
)
cfprVnicVmqConPolicyVmqCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyVmqCount.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyVmqCount.setDescription("Cisco Firepower vnic:VmqConPolicy:vmqCount managed object property")
_CfprVnicVmqConPolicyRefTable_Object = MibTable
cfprVnicVmqConPolicyRefTable = _CfprVnicVmqConPolicyRefTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 70)
)
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefTable.setDescription("Cisco Firepower vnic:VmqConPolicyRef managed object table")
_CfprVnicVmqConPolicyRefEntry_Object = MibTableRow
cfprVnicVmqConPolicyRefEntry = _CfprVnicVmqConPolicyRefEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 70, 1)
)
cfprVnicVmqConPolicyRefEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicVmqConPolicyRefInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefEntry.setDescription("Entry for the cfprVnicVmqConPolicyRefTable table.")
_CfprVnicVmqConPolicyRefInstanceId_Type = CfprManagedObjectId
_CfprVnicVmqConPolicyRefInstanceId_Object = MibTableColumn
cfprVnicVmqConPolicyRefInstanceId = _CfprVnicVmqConPolicyRefInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 70, 1, 1),
    _CfprVnicVmqConPolicyRefInstanceId_Type()
)
cfprVnicVmqConPolicyRefInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicVmqConPolicyRefDn_Type = CfprManagedObjectDn
_CfprVnicVmqConPolicyRefDn_Object = MibTableColumn
cfprVnicVmqConPolicyRefDn = _CfprVnicVmqConPolicyRefDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 70, 1, 2),
    _CfprVnicVmqConPolicyRefDn_Type()
)
cfprVnicVmqConPolicyRefDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefDn.setDescription("Cisco Firepower vnic:VmqConPolicyRef:dn managed object property")
_CfprVnicVmqConPolicyRefRn_Type = SnmpAdminString
_CfprVnicVmqConPolicyRefRn_Object = MibTableColumn
cfprVnicVmqConPolicyRefRn = _CfprVnicVmqConPolicyRefRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 70, 1, 3),
    _CfprVnicVmqConPolicyRefRn_Type()
)
cfprVnicVmqConPolicyRefRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefRn.setDescription("Cisco Firepower vnic:VmqConPolicyRef:rn managed object property")
_CfprVnicVmqConPolicyRefConPolicyName_Type = SnmpAdminString
_CfprVnicVmqConPolicyRefConPolicyName_Object = MibTableColumn
cfprVnicVmqConPolicyRefConPolicyName = _CfprVnicVmqConPolicyRefConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 70, 1, 4),
    _CfprVnicVmqConPolicyRefConPolicyName_Type()
)
cfprVnicVmqConPolicyRefConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefConPolicyName.setDescription("Cisco Firepower vnic:VmqConPolicyRef:conPolicyName managed object property")
_CfprVnicVmqConPolicyRefOperConPolicyName_Type = SnmpAdminString
_CfprVnicVmqConPolicyRefOperConPolicyName_Object = MibTableColumn
cfprVnicVmqConPolicyRefOperConPolicyName = _CfprVnicVmqConPolicyRefOperConPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 70, 1, 5),
    _CfprVnicVmqConPolicyRefOperConPolicyName_Type()
)
cfprVnicVmqConPolicyRefOperConPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefOperConPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVmqConPolicyRefOperConPolicyName.setDescription("Cisco Firepower vnic:VmqConPolicyRef:operConPolicyName managed object property")
_CfprVnicVnicBehPolicyTable_Object = MibTable
cfprVnicVnicBehPolicyTable = _CfprVnicVnicBehPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71)
)
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyTable.setDescription("Cisco Firepower vnic:VnicBehPolicy managed object table")
_CfprVnicVnicBehPolicyEntry_Object = MibTableRow
cfprVnicVnicBehPolicyEntry = _CfprVnicVnicBehPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1)
)
cfprVnicVnicBehPolicyEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicVnicBehPolicyInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyEntry.setDescription("Entry for the cfprVnicVnicBehPolicyTable table.")
_CfprVnicVnicBehPolicyInstanceId_Type = CfprManagedObjectId
_CfprVnicVnicBehPolicyInstanceId_Object = MibTableColumn
cfprVnicVnicBehPolicyInstanceId = _CfprVnicVnicBehPolicyInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 1),
    _CfprVnicVnicBehPolicyInstanceId_Type()
)
cfprVnicVnicBehPolicyInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicVnicBehPolicyDn_Type = CfprManagedObjectDn
_CfprVnicVnicBehPolicyDn_Object = MibTableColumn
cfprVnicVnicBehPolicyDn = _CfprVnicVnicBehPolicyDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 2),
    _CfprVnicVnicBehPolicyDn_Type()
)
cfprVnicVnicBehPolicyDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyDn.setDescription("Cisco Firepower vnic:VnicBehPolicy:dn managed object property")
_CfprVnicVnicBehPolicyRn_Type = SnmpAdminString
_CfprVnicVnicBehPolicyRn_Object = MibTableColumn
cfprVnicVnicBehPolicyRn = _CfprVnicVnicBehPolicyRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 3),
    _CfprVnicVnicBehPolicyRn_Type()
)
cfprVnicVnicBehPolicyRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyRn.setDescription("Cisco Firepower vnic:VnicBehPolicy:rn managed object property")
_CfprVnicVnicBehPolicyAction_Type = CfprVnicDefaultAction
_CfprVnicVnicBehPolicyAction_Object = MibTableColumn
cfprVnicVnicBehPolicyAction = _CfprVnicVnicBehPolicyAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 4),
    _CfprVnicVnicBehPolicyAction_Type()
)
cfprVnicVnicBehPolicyAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyAction.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyAction.setDescription("Cisco Firepower vnic:VnicBehPolicy:action managed object property")
_CfprVnicVnicBehPolicyDescr_Type = SnmpAdminString
_CfprVnicVnicBehPolicyDescr_Object = MibTableColumn
cfprVnicVnicBehPolicyDescr = _CfprVnicVnicBehPolicyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 5),
    _CfprVnicVnicBehPolicyDescr_Type()
)
cfprVnicVnicBehPolicyDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyDescr.setDescription("Cisco Firepower vnic:VnicBehPolicy:descr managed object property")
_CfprVnicVnicBehPolicyIntId_Type = SnmpAdminString
_CfprVnicVnicBehPolicyIntId_Object = MibTableColumn
cfprVnicVnicBehPolicyIntId = _CfprVnicVnicBehPolicyIntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 6),
    _CfprVnicVnicBehPolicyIntId_Type()
)
cfprVnicVnicBehPolicyIntId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyIntId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyIntId.setDescription("Cisco Firepower vnic:VnicBehPolicy:intId managed object property")
_CfprVnicVnicBehPolicyName_Type = SnmpAdminString
_CfprVnicVnicBehPolicyName_Object = MibTableColumn
cfprVnicVnicBehPolicyName = _CfprVnicVnicBehPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 7),
    _CfprVnicVnicBehPolicyName_Type()
)
cfprVnicVnicBehPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyName.setDescription("Cisco Firepower vnic:VnicBehPolicy:name managed object property")
_CfprVnicVnicBehPolicyNwTemplName_Type = SnmpAdminString
_CfprVnicVnicBehPolicyNwTemplName_Object = MibTableColumn
cfprVnicVnicBehPolicyNwTemplName = _CfprVnicVnicBehPolicyNwTemplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 8),
    _CfprVnicVnicBehPolicyNwTemplName_Type()
)
cfprVnicVnicBehPolicyNwTemplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyNwTemplName.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyNwTemplName.setDescription("Cisco Firepower vnic:VnicBehPolicy:nwTemplName managed object property")
_CfprVnicVnicBehPolicyPolicyLevel_Type = Gauge32
_CfprVnicVnicBehPolicyPolicyLevel_Object = MibTableColumn
cfprVnicVnicBehPolicyPolicyLevel = _CfprVnicVnicBehPolicyPolicyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 9),
    _CfprVnicVnicBehPolicyPolicyLevel_Type()
)
cfprVnicVnicBehPolicyPolicyLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyPolicyLevel.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyPolicyLevel.setDescription("Cisco Firepower vnic:VnicBehPolicy:policyLevel managed object property")
_CfprVnicVnicBehPolicyPolicyOwner_Type = CfprPolicyPolicyOwner
_CfprVnicVnicBehPolicyPolicyOwner_Object = MibTableColumn
cfprVnicVnicBehPolicyPolicyOwner = _CfprVnicVnicBehPolicyPolicyOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 10),
    _CfprVnicVnicBehPolicyPolicyOwner_Type()
)
cfprVnicVnicBehPolicyPolicyOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyPolicyOwner.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyPolicyOwner.setDescription("Cisco Firepower vnic:VnicBehPolicy:policyOwner managed object property")
_CfprVnicVnicBehPolicyType_Type = CfprVnicVnicBehPolicyType
_CfprVnicVnicBehPolicyType_Object = MibTableColumn
cfprVnicVnicBehPolicyType = _CfprVnicVnicBehPolicyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 71, 1, 11),
    _CfprVnicVnicBehPolicyType_Type()
)
cfprVnicVnicBehPolicyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyType.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicVnicBehPolicyType.setDescription("Cisco Firepower vnic:VnicBehPolicy:type managed object property")
_CfprVnicWwnnHistoryTable_Object = MibTable
cfprVnicWwnnHistoryTable = _CfprVnicWwnnHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 72)
)
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryTable.setDescription("Cisco Firepower vnic:WwnnHistory managed object table")
_CfprVnicWwnnHistoryEntry_Object = MibTableRow
cfprVnicWwnnHistoryEntry = _CfprVnicWwnnHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 72, 1)
)
cfprVnicWwnnHistoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicWwnnHistoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryEntry.setDescription("Entry for the cfprVnicWwnnHistoryTable table.")
_CfprVnicWwnnHistoryInstanceId_Type = CfprManagedObjectId
_CfprVnicWwnnHistoryInstanceId_Object = MibTableColumn
cfprVnicWwnnHistoryInstanceId = _CfprVnicWwnnHistoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 72, 1, 1),
    _CfprVnicWwnnHistoryInstanceId_Type()
)
cfprVnicWwnnHistoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicWwnnHistoryDn_Type = CfprManagedObjectDn
_CfprVnicWwnnHistoryDn_Object = MibTableColumn
cfprVnicWwnnHistoryDn = _CfprVnicWwnnHistoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 72, 1, 2),
    _CfprVnicWwnnHistoryDn_Type()
)
cfprVnicWwnnHistoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryDn.setDescription("Cisco Firepower vnic:WwnnHistory:dn managed object property")
_CfprVnicWwnnHistoryRn_Type = SnmpAdminString
_CfprVnicWwnnHistoryRn_Object = MibTableColumn
cfprVnicWwnnHistoryRn = _CfprVnicWwnnHistoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 72, 1, 3),
    _CfprVnicWwnnHistoryRn_Type()
)
cfprVnicWwnnHistoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryRn.setDescription("Cisco Firepower vnic:WwnnHistory:rn managed object property")
_CfprVnicWwnnHistoryOldwwnn_Type = Unsigned64
_CfprVnicWwnnHistoryOldwwnn_Object = MibTableColumn
cfprVnicWwnnHistoryOldwwnn = _CfprVnicWwnnHistoryOldwwnn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 72, 1, 4),
    _CfprVnicWwnnHistoryOldwwnn_Type()
)
cfprVnicWwnnHistoryOldwwnn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryOldwwnn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwnnHistoryOldwwnn.setDescription("Cisco Firepower vnic:WwnnHistory:oldwwnn managed object property")
_CfprVnicWwpnHistoryTable_Object = MibTable
cfprVnicWwpnHistoryTable = _CfprVnicWwpnHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 73)
)
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryTable.setDescription("Cisco Firepower vnic:WwpnHistory managed object table")
_CfprVnicWwpnHistoryEntry_Object = MibTableRow
cfprVnicWwpnHistoryEntry = _CfprVnicWwpnHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 73, 1)
)
cfprVnicWwpnHistoryEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-VNIC-MIB", "cfprVnicWwpnHistoryInstanceId"),
)
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryEntry.setDescription("Entry for the cfprVnicWwpnHistoryTable table.")
_CfprVnicWwpnHistoryInstanceId_Type = CfprManagedObjectId
_CfprVnicWwpnHistoryInstanceId_Object = MibTableColumn
cfprVnicWwpnHistoryInstanceId = _CfprVnicWwpnHistoryInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 73, 1, 1),
    _CfprVnicWwpnHistoryInstanceId_Type()
)
cfprVnicWwpnHistoryInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryInstanceId.setDescription("Instance identifier of the managed object.")
_CfprVnicWwpnHistoryDn_Type = CfprManagedObjectDn
_CfprVnicWwpnHistoryDn_Object = MibTableColumn
cfprVnicWwpnHistoryDn = _CfprVnicWwpnHistoryDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 73, 1, 2),
    _CfprVnicWwpnHistoryDn_Type()
)
cfprVnicWwpnHistoryDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryDn.setDescription("Cisco Firepower vnic:WwpnHistory:dn managed object property")
_CfprVnicWwpnHistoryRn_Type = SnmpAdminString
_CfprVnicWwpnHistoryRn_Object = MibTableColumn
cfprVnicWwpnHistoryRn = _CfprVnicWwpnHistoryRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 73, 1, 3),
    _CfprVnicWwpnHistoryRn_Type()
)
cfprVnicWwpnHistoryRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryRn.setDescription("Cisco Firepower vnic:WwpnHistory:rn managed object property")
_CfprVnicWwpnHistoryOldaddr_Type = Unsigned64
_CfprVnicWwpnHistoryOldaddr_Object = MibTableColumn
cfprVnicWwpnHistoryOldaddr = _CfprVnicWwpnHistoryOldaddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 1, 83, 73, 1, 4),
    _CfprVnicWwpnHistoryOldaddr_Type()
)
cfprVnicWwpnHistoryOldaddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryOldaddr.setStatus("current")
if mibBuilder.loadTexts:
    cfprVnicWwpnHistoryOldaddr.setDescription("Cisco Firepower vnic:WwpnHistory:oldaddr managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-VNIC-MIB",
    **{"cfprVnicObjects": cfprVnicObjects,
       "cfprVnicBootIpPolicyTable": cfprVnicBootIpPolicyTable,
       "cfprVnicBootIpPolicyEntry": cfprVnicBootIpPolicyEntry,
       "cfprVnicBootIpPolicyInstanceId": cfprVnicBootIpPolicyInstanceId,
       "cfprVnicBootIpPolicyDn": cfprVnicBootIpPolicyDn,
       "cfprVnicBootIpPolicyRn": cfprVnicBootIpPolicyRn,
       "cfprVnicBootIpPolicyDescr": cfprVnicBootIpPolicyDescr,
       "cfprVnicBootIpPolicyIntId": cfprVnicBootIpPolicyIntId,
       "cfprVnicBootIpPolicyName": cfprVnicBootIpPolicyName,
       "cfprVnicBootIpPolicyPolicyLevel": cfprVnicBootIpPolicyPolicyLevel,
       "cfprVnicBootIpPolicyPolicyOwner": cfprVnicBootIpPolicyPolicyOwner,
       "cfprVnicBootIpPolicyPoolName": cfprVnicBootIpPolicyPoolName,
       "cfprVnicBootTargetTable": cfprVnicBootTargetTable,
       "cfprVnicBootTargetEntry": cfprVnicBootTargetEntry,
       "cfprVnicBootTargetInstanceId": cfprVnicBootTargetInstanceId,
       "cfprVnicBootTargetDn": cfprVnicBootTargetDn,
       "cfprVnicBootTargetRn": cfprVnicBootTargetRn,
       "cfprVnicBootTargetLun": cfprVnicBootTargetLun,
       "cfprVnicBootTargetWwn": cfprVnicBootTargetWwn,
       "cfprVnicConnDefTable": cfprVnicConnDefTable,
       "cfprVnicConnDefEntry": cfprVnicConnDefEntry,
       "cfprVnicConnDefInstanceId": cfprVnicConnDefInstanceId,
       "cfprVnicConnDefDn": cfprVnicConnDefDn,
       "cfprVnicConnDefRn": cfprVnicConnDefRn,
       "cfprVnicConnDefFltAggr": cfprVnicConnDefFltAggr,
       "cfprVnicConnDefLanConnPolicyName": cfprVnicConnDefLanConnPolicyName,
       "cfprVnicConnDefOperLanConnPolicyName": cfprVnicConnDefOperLanConnPolicyName,
       "cfprVnicConnDefOperSanConnPolicyName": cfprVnicConnDefOperSanConnPolicyName,
       "cfprVnicConnDefSanConnPolicyName": cfprVnicConnDefSanConnPolicyName,
       "cfprVnicDefBehTable": cfprVnicDefBehTable,
       "cfprVnicDefBehEntry": cfprVnicDefBehEntry,
       "cfprVnicDefBehInstanceId": cfprVnicDefBehInstanceId,
       "cfprVnicDefBehDn": cfprVnicDefBehDn,
       "cfprVnicDefBehRn": cfprVnicDefBehRn,
       "cfprVnicDefBehAction": cfprVnicDefBehAction,
       "cfprVnicDefBehDescr": cfprVnicDefBehDescr,
       "cfprVnicDefBehIntId": cfprVnicDefBehIntId,
       "cfprVnicDefBehName": cfprVnicDefBehName,
       "cfprVnicDefBehNwTemplName": cfprVnicDefBehNwTemplName,
       "cfprVnicDefBehPolicyLevel": cfprVnicDefBehPolicyLevel,
       "cfprVnicDefBehPolicyOwner": cfprVnicDefBehPolicyOwner,
       "cfprVnicDefBehType": cfprVnicDefBehType,
       "cfprVnicDynamicConTable": cfprVnicDynamicConTable,
       "cfprVnicDynamicConEntry": cfprVnicDynamicConEntry,
       "cfprVnicDynamicConInstanceId": cfprVnicDynamicConInstanceId,
       "cfprVnicDynamicConDn": cfprVnicDynamicConDn,
       "cfprVnicDynamicConRn": cfprVnicDynamicConRn,
       "cfprVnicDynamicConAdaptorProfileName": cfprVnicDynamicConAdaptorProfileName,
       "cfprVnicDynamicConDescr": cfprVnicDynamicConDescr,
       "cfprVnicDynamicConDynamicEth": cfprVnicDynamicConDynamicEth,
       "cfprVnicDynamicConIntId": cfprVnicDynamicConIntId,
       "cfprVnicDynamicConMtu": cfprVnicDynamicConMtu,
       "cfprVnicDynamicConName": cfprVnicDynamicConName,
       "cfprVnicDynamicConNamingPrefix": cfprVnicDynamicConNamingPrefix,
       "cfprVnicDynamicConPolicyLevel": cfprVnicDynamicConPolicyLevel,
       "cfprVnicDynamicConPolicyOwner": cfprVnicDynamicConPolicyOwner,
       "cfprVnicDynamicConProtection": cfprVnicDynamicConProtection,
       "cfprVnicDynamicConPolicyTable": cfprVnicDynamicConPolicyTable,
       "cfprVnicDynamicConPolicyEntry": cfprVnicDynamicConPolicyEntry,
       "cfprVnicDynamicConPolicyInstanceId": cfprVnicDynamicConPolicyInstanceId,
       "cfprVnicDynamicConPolicyDn": cfprVnicDynamicConPolicyDn,
       "cfprVnicDynamicConPolicyRn": cfprVnicDynamicConPolicyRn,
       "cfprVnicDynamicConPolicyAdaptorProfileName": cfprVnicDynamicConPolicyAdaptorProfileName,
       "cfprVnicDynamicConPolicyDescr": cfprVnicDynamicConPolicyDescr,
       "cfprVnicDynamicConPolicyDynamicEth": cfprVnicDynamicConPolicyDynamicEth,
       "cfprVnicDynamicConPolicyIntId": cfprVnicDynamicConPolicyIntId,
       "cfprVnicDynamicConPolicyMtu": cfprVnicDynamicConPolicyMtu,
       "cfprVnicDynamicConPolicyName": cfprVnicDynamicConPolicyName,
       "cfprVnicDynamicConPolicyNamingPrefix": cfprVnicDynamicConPolicyNamingPrefix,
       "cfprVnicDynamicConPolicyPolicyLevel": cfprVnicDynamicConPolicyPolicyLevel,
       "cfprVnicDynamicConPolicyPolicyOwner": cfprVnicDynamicConPolicyPolicyOwner,
       "cfprVnicDynamicConPolicyProtection": cfprVnicDynamicConPolicyProtection,
       "cfprVnicDynamicConPolicyRefTable": cfprVnicDynamicConPolicyRefTable,
       "cfprVnicDynamicConPolicyRefEntry": cfprVnicDynamicConPolicyRefEntry,
       "cfprVnicDynamicConPolicyRefInstanceId": cfprVnicDynamicConPolicyRefInstanceId,
       "cfprVnicDynamicConPolicyRefDn": cfprVnicDynamicConPolicyRefDn,
       "cfprVnicDynamicConPolicyRefRn": cfprVnicDynamicConPolicyRefRn,
       "cfprVnicDynamicConPolicyRefConPolicyName": cfprVnicDynamicConPolicyRefConPolicyName,
       "cfprVnicDynamicConPolicyRefOperConPolicyName": cfprVnicDynamicConPolicyRefOperConPolicyName,
       "cfprVnicDynamicIdUniverseTable": cfprVnicDynamicIdUniverseTable,
       "cfprVnicDynamicIdUniverseEntry": cfprVnicDynamicIdUniverseEntry,
       "cfprVnicDynamicIdUniverseInstanceId": cfprVnicDynamicIdUniverseInstanceId,
       "cfprVnicDynamicIdUniverseDn": cfprVnicDynamicIdUniverseDn,
       "cfprVnicDynamicIdUniverseRn": cfprVnicDynamicIdUniverseRn,
       "cfprVnicDynamicIdUniverseDescr": cfprVnicDynamicIdUniverseDescr,
       "cfprVnicDynamicIdUniverseIntId": cfprVnicDynamicIdUniverseIntId,
       "cfprVnicDynamicIdUniverseName": cfprVnicDynamicIdUniverseName,
       "cfprVnicDynamicIdUniversePolicyLevel": cfprVnicDynamicIdUniversePolicyLevel,
       "cfprVnicDynamicIdUniversePolicyOwner": cfprVnicDynamicIdUniversePolicyOwner,
       "cfprVnicDynamicProviderTable": cfprVnicDynamicProviderTable,
       "cfprVnicDynamicProviderEntry": cfprVnicDynamicProviderEntry,
       "cfprVnicDynamicProviderInstanceId": cfprVnicDynamicProviderInstanceId,
       "cfprVnicDynamicProviderDn": cfprVnicDynamicProviderDn,
       "cfprVnicDynamicProviderRn": cfprVnicDynamicProviderRn,
       "cfprVnicDynamicProviderName": cfprVnicDynamicProviderName,
       "cfprVnicDynamicProviderEpTable": cfprVnicDynamicProviderEpTable,
       "cfprVnicDynamicProviderEpEntry": cfprVnicDynamicProviderEpEntry,
       "cfprVnicDynamicProviderEpInstanceId": cfprVnicDynamicProviderEpInstanceId,
       "cfprVnicDynamicProviderEpDn": cfprVnicDynamicProviderEpDn,
       "cfprVnicDynamicProviderEpRn": cfprVnicDynamicProviderEpRn,
       "cfprVnicDynamicProviderEpChassisId": cfprVnicDynamicProviderEpChassisId,
       "cfprVnicDynamicProviderEpPortId": cfprVnicDynamicProviderEpPortId,
       "cfprVnicDynamicProviderEpSlotId": cfprVnicDynamicProviderEpSlotId,
       "cfprVnicDynamicProviderEpSwitchId": cfprVnicDynamicProviderEpSwitchId,
       "cfprVnicEthLifTable": cfprVnicEthLifTable,
       "cfprVnicEthLifEntry": cfprVnicEthLifEntry,
       "cfprVnicEthLifInstanceId": cfprVnicEthLifInstanceId,
       "cfprVnicEthLifDn": cfprVnicEthLifDn,
       "cfprVnicEthLifRn": cfprVnicEthLifRn,
       "cfprVnicEthLifAddr": cfprVnicEthLifAddr,
       "cfprVnicEthLifName": cfprVnicEthLifName,
       "cfprVnicEthLifNicDn": cfprVnicEthLifNicDn,
       "cfprVnicEthLifOwner": cfprVnicEthLifOwner,
       "cfprVnicEthLifSwitchId": cfprVnicEthLifSwitchId,
       "cfprVnicEthLifType": cfprVnicEthLifType,
       "cfprVnicEthLifVnicDn": cfprVnicEthLifVnicDn,
       "cfprVnicEtherTable": cfprVnicEtherTable,
       "cfprVnicEtherEntry": cfprVnicEtherEntry,
       "cfprVnicEtherInstanceId": cfprVnicEtherInstanceId,
       "cfprVnicEtherDn": cfprVnicEtherDn,
       "cfprVnicEtherRn": cfprVnicEtherRn,
       "cfprVnicEtherAdaptorProfileName": cfprVnicEtherAdaptorProfileName,
       "cfprVnicEtherAddr": cfprVnicEtherAddr,
       "cfprVnicEtherAdminHostPort": cfprVnicEtherAdminHostPort,
       "cfprVnicEtherAdminVcon": cfprVnicEtherAdminVcon,
       "cfprVnicEtherAppInstId": cfprVnicEtherAppInstId,
       "cfprVnicEtherAppRole": cfprVnicEtherAppRole,
       "cfprVnicEtherBootDev": cfprVnicEtherBootDev,
       "cfprVnicEtherConfigQualifier": cfprVnicEtherConfigQualifier,
       "cfprVnicEtherConfigState": cfprVnicEtherConfigState,
       "cfprVnicEtherDynamicId": cfprVnicEtherDynamicId,
       "cfprVnicEtherEquipmentDn": cfprVnicEtherEquipmentDn,
       "cfprVnicEtherFltAggr": cfprVnicEtherFltAggr,
       "cfprVnicEtherIdentPoolName": cfprVnicEtherIdentPoolName,
       "cfprVnicEtherInstType": cfprVnicEtherInstType,
       "cfprVnicEtherIsAllocated": cfprVnicEtherIsAllocated,
       "cfprVnicEtherMtu": cfprVnicEtherMtu,
       "cfprVnicEtherName": cfprVnicEtherName,
       "cfprVnicEtherNwCtrlPolicyName": cfprVnicEtherNwCtrlPolicyName,
       "cfprVnicEtherNwTemplName": cfprVnicEtherNwTemplName,
       "cfprVnicEtherOperAdaptorProfileName": cfprVnicEtherOperAdaptorProfileName,
       "cfprVnicEtherOperHostPort": cfprVnicEtherOperHostPort,
       "cfprVnicEtherOperIdentPoolName": cfprVnicEtherOperIdentPoolName,
       "cfprVnicEtherOperNwCtrlPolicyName": cfprVnicEtherOperNwCtrlPolicyName,
       "cfprVnicEtherOperNwTemplName": cfprVnicEtherOperNwTemplName,
       "cfprVnicEtherOperOrder": cfprVnicEtherOperOrder,
       "cfprVnicEtherOperPinToGroupName": cfprVnicEtherOperPinToGroupName,
       "cfprVnicEtherOperQosPolicyName": cfprVnicEtherOperQosPolicyName,
       "cfprVnicEtherOperSpeed": cfprVnicEtherOperSpeed,
       "cfprVnicEtherOperStatsPolicyName": cfprVnicEtherOperStatsPolicyName,
       "cfprVnicEtherOperVcon": cfprVnicEtherOperVcon,
       "cfprVnicEtherOrder": cfprVnicEtherOrder,
       "cfprVnicEtherOwner": cfprVnicEtherOwner,
       "cfprVnicEtherPfDn": cfprVnicEtherPfDn,
       "cfprVnicEtherPinToGroupName": cfprVnicEtherPinToGroupName,
       "cfprVnicEtherQosPolicyName": cfprVnicEtherQosPolicyName,
       "cfprVnicEtherStatsPolicyName": cfprVnicEtherStatsPolicyName,
       "cfprVnicEtherSwitchId": cfprVnicEtherSwitchId,
       "cfprVnicEtherType": cfprVnicEtherType,
       "cfprVnicEtherVirtualizationPreference": cfprVnicEtherVirtualizationPreference,
       "cfprVnicEtherPortType": cfprVnicEtherPortType,
       "cfprVnicEtherIfTable": cfprVnicEtherIfTable,
       "cfprVnicEtherIfEntry": cfprVnicEtherIfEntry,
       "cfprVnicEtherIfInstanceId": cfprVnicEtherIfInstanceId,
       "cfprVnicEtherIfDn": cfprVnicEtherIfDn,
       "cfprVnicEtherIfRn": cfprVnicEtherIfRn,
       "cfprVnicEtherIfAddr": cfprVnicEtherIfAddr,
       "cfprVnicEtherIfConfigQualifier": cfprVnicEtherIfConfigQualifier,
       "cfprVnicEtherIfDefaultNet": cfprVnicEtherIfDefaultNet,
       "cfprVnicEtherIfFltAggr": cfprVnicEtherIfFltAggr,
       "cfprVnicEtherIfName": cfprVnicEtherIfName,
       "cfprVnicEtherIfOperState": cfprVnicEtherIfOperState,
       "cfprVnicEtherIfOperVnetDn": cfprVnicEtherIfOperVnetDn,
       "cfprVnicEtherIfOperVnetName": cfprVnicEtherIfOperVnetName,
       "cfprVnicEtherIfOwner": cfprVnicEtherIfOwner,
       "cfprVnicEtherIfPubNwId": cfprVnicEtherIfPubNwId,
       "cfprVnicEtherIfSharing": cfprVnicEtherIfSharing,
       "cfprVnicEtherIfSwitchId": cfprVnicEtherIfSwitchId,
       "cfprVnicEtherIfType": cfprVnicEtherIfType,
       "cfprVnicEtherIfVnet": cfprVnicEtherIfVnet,
       "cfprVnicFcTable": cfprVnicFcTable,
       "cfprVnicFcEntry": cfprVnicFcEntry,
       "cfprVnicFcInstanceId": cfprVnicFcInstanceId,
       "cfprVnicFcDn": cfprVnicFcDn,
       "cfprVnicFcRn": cfprVnicFcRn,
       "cfprVnicFcAdaptorProfileName": cfprVnicFcAdaptorProfileName,
       "cfprVnicFcAddr": cfprVnicFcAddr,
       "cfprVnicFcAdminHostPort": cfprVnicFcAdminHostPort,
       "cfprVnicFcAdminVcon": cfprVnicFcAdminVcon,
       "cfprVnicFcAppRole": cfprVnicFcAppRole,
       "cfprVnicFcBootDev": cfprVnicFcBootDev,
       "cfprVnicFcConfigQualifier": cfprVnicFcConfigQualifier,
       "cfprVnicFcConfigState": cfprVnicFcConfigState,
       "cfprVnicFcEquipmentDn": cfprVnicFcEquipmentDn,
       "cfprVnicFcFltAggr": cfprVnicFcFltAggr,
       "cfprVnicFcIdentPoolName": cfprVnicFcIdentPoolName,
       "cfprVnicFcInstType": cfprVnicFcInstType,
       "cfprVnicFcMaxDataFieldSize": cfprVnicFcMaxDataFieldSize,
       "cfprVnicFcName": cfprVnicFcName,
       "cfprVnicFcNodeAddr": cfprVnicFcNodeAddr,
       "cfprVnicFcNwTemplName": cfprVnicFcNwTemplName,
       "cfprVnicFcOperAdaptorProfileName": cfprVnicFcOperAdaptorProfileName,
       "cfprVnicFcOperHostPort": cfprVnicFcOperHostPort,
       "cfprVnicFcOperIdentPoolName": cfprVnicFcOperIdentPoolName,
       "cfprVnicFcOperNwTemplName": cfprVnicFcOperNwTemplName,
       "cfprVnicFcOperOrder": cfprVnicFcOperOrder,
       "cfprVnicFcOperPinToGroupName": cfprVnicFcOperPinToGroupName,
       "cfprVnicFcOperQosPolicyName": cfprVnicFcOperQosPolicyName,
       "cfprVnicFcOperSpeed": cfprVnicFcOperSpeed,
       "cfprVnicFcOperStatsPolicyName": cfprVnicFcOperStatsPolicyName,
       "cfprVnicFcOperVcon": cfprVnicFcOperVcon,
       "cfprVnicFcOrder": cfprVnicFcOrder,
       "cfprVnicFcOwner": cfprVnicFcOwner,
       "cfprVnicFcPersBind": cfprVnicFcPersBind,
       "cfprVnicFcPersBindClear": cfprVnicFcPersBindClear,
       "cfprVnicFcPinToGroupName": cfprVnicFcPinToGroupName,
       "cfprVnicFcQosPolicyName": cfprVnicFcQosPolicyName,
       "cfprVnicFcStatsPolicyName": cfprVnicFcStatsPolicyName,
       "cfprVnicFcSwitchId": cfprVnicFcSwitchId,
       "cfprVnicFcType": cfprVnicFcType,
       "cfprVnicFcGroupDefTable": cfprVnicFcGroupDefTable,
       "cfprVnicFcGroupDefEntry": cfprVnicFcGroupDefEntry,
       "cfprVnicFcGroupDefInstanceId": cfprVnicFcGroupDefInstanceId,
       "cfprVnicFcGroupDefDn": cfprVnicFcGroupDefDn,
       "cfprVnicFcGroupDefRn": cfprVnicFcGroupDefRn,
       "cfprVnicFcGroupDefAdaptorProfileName": cfprVnicFcGroupDefAdaptorProfileName,
       "cfprVnicFcGroupDefDescr": cfprVnicFcGroupDefDescr,
       "cfprVnicFcGroupDefIdentPoolName": cfprVnicFcGroupDefIdentPoolName,
       "cfprVnicFcGroupDefIntId": cfprVnicFcGroupDefIntId,
       "cfprVnicFcGroupDefMaxDataFieldSize": cfprVnicFcGroupDefMaxDataFieldSize,
       "cfprVnicFcGroupDefName": cfprVnicFcGroupDefName,
       "cfprVnicFcGroupDefNwTemplName": cfprVnicFcGroupDefNwTemplName,
       "cfprVnicFcGroupDefOperStatsPolicyName": cfprVnicFcGroupDefOperStatsPolicyName,
       "cfprVnicFcGroupDefOperStorageConnPolicyName": cfprVnicFcGroupDefOperStorageConnPolicyName,
       "cfprVnicFcGroupDefPolicyLevel": cfprVnicFcGroupDefPolicyLevel,
       "cfprVnicFcGroupDefPolicyOwner": cfprVnicFcGroupDefPolicyOwner,
       "cfprVnicFcGroupDefQosPolicyName": cfprVnicFcGroupDefQosPolicyName,
       "cfprVnicFcGroupDefStatsPolicyName": cfprVnicFcGroupDefStatsPolicyName,
       "cfprVnicFcGroupDefStorageConnPolicyName": cfprVnicFcGroupDefStorageConnPolicyName,
       "cfprVnicFcGroupTemplTable": cfprVnicFcGroupTemplTable,
       "cfprVnicFcGroupTemplEntry": cfprVnicFcGroupTemplEntry,
       "cfprVnicFcGroupTemplInstanceId": cfprVnicFcGroupTemplInstanceId,
       "cfprVnicFcGroupTemplDn": cfprVnicFcGroupTemplDn,
       "cfprVnicFcGroupTemplRn": cfprVnicFcGroupTemplRn,
       "cfprVnicFcGroupTemplAdaptorProfileName": cfprVnicFcGroupTemplAdaptorProfileName,
       "cfprVnicFcGroupTemplDescr": cfprVnicFcGroupTemplDescr,
       "cfprVnicFcGroupTemplIdentPoolName": cfprVnicFcGroupTemplIdentPoolName,
       "cfprVnicFcGroupTemplIntId": cfprVnicFcGroupTemplIntId,
       "cfprVnicFcGroupTemplMaxDataFieldSize": cfprVnicFcGroupTemplMaxDataFieldSize,
       "cfprVnicFcGroupTemplName": cfprVnicFcGroupTemplName,
       "cfprVnicFcGroupTemplNwTemplName": cfprVnicFcGroupTemplNwTemplName,
       "cfprVnicFcGroupTemplOperStatsPolicyName": cfprVnicFcGroupTemplOperStatsPolicyName,
       "cfprVnicFcGroupTemplOperStorageConnPolicyName": cfprVnicFcGroupTemplOperStorageConnPolicyName,
       "cfprVnicFcGroupTemplPolicyLevel": cfprVnicFcGroupTemplPolicyLevel,
       "cfprVnicFcGroupTemplPolicyOwner": cfprVnicFcGroupTemplPolicyOwner,
       "cfprVnicFcGroupTemplQosPolicyName": cfprVnicFcGroupTemplQosPolicyName,
       "cfprVnicFcGroupTemplStatsPolicyName": cfprVnicFcGroupTemplStatsPolicyName,
       "cfprVnicFcGroupTemplStorageConnPolicyName": cfprVnicFcGroupTemplStorageConnPolicyName,
       "cfprVnicFcGroupTemplTemplType": cfprVnicFcGroupTemplTemplType,
       "cfprVnicFcIfTable": cfprVnicFcIfTable,
       "cfprVnicFcIfEntry": cfprVnicFcIfEntry,
       "cfprVnicFcIfInstanceId": cfprVnicFcIfInstanceId,
       "cfprVnicFcIfDn": cfprVnicFcIfDn,
       "cfprVnicFcIfRn": cfprVnicFcIfRn,
       "cfprVnicFcIfConfigQualifier": cfprVnicFcIfConfigQualifier,
       "cfprVnicFcIfInitiator": cfprVnicFcIfInitiator,
       "cfprVnicFcIfName": cfprVnicFcIfName,
       "cfprVnicFcIfOperState": cfprVnicFcIfOperState,
       "cfprVnicFcIfOperVnetDn": cfprVnicFcIfOperVnetDn,
       "cfprVnicFcIfOperVnetName": cfprVnicFcIfOperVnetName,
       "cfprVnicFcIfOwner": cfprVnicFcIfOwner,
       "cfprVnicFcIfPubNwId": cfprVnicFcIfPubNwId,
       "cfprVnicFcIfSharing": cfprVnicFcIfSharing,
       "cfprVnicFcIfSwitchId": cfprVnicFcIfSwitchId,
       "cfprVnicFcIfType": cfprVnicFcIfType,
       "cfprVnicFcIfVnet": cfprVnicFcIfVnet,
       "cfprVnicFcLifTable": cfprVnicFcLifTable,
       "cfprVnicFcLifEntry": cfprVnicFcLifEntry,
       "cfprVnicFcLifInstanceId": cfprVnicFcLifInstanceId,
       "cfprVnicFcLifDn": cfprVnicFcLifDn,
       "cfprVnicFcLifRn": cfprVnicFcLifRn,
       "cfprVnicFcLifAddr": cfprVnicFcLifAddr,
       "cfprVnicFcLifName": cfprVnicFcLifName,
       "cfprVnicFcLifNicDn": cfprVnicFcLifNicDn,
       "cfprVnicFcLifOwner": cfprVnicFcLifOwner,
       "cfprVnicFcLifSwitchId": cfprVnicFcLifSwitchId,
       "cfprVnicFcLifType": cfprVnicFcLifType,
       "cfprVnicFcLifVnicDn": cfprVnicFcLifVnicDn,
       "cfprVnicFcNodeTable": cfprVnicFcNodeTable,
       "cfprVnicFcNodeEntry": cfprVnicFcNodeEntry,
       "cfprVnicFcNodeInstanceId": cfprVnicFcNodeInstanceId,
       "cfprVnicFcNodeDn": cfprVnicFcNodeDn,
       "cfprVnicFcNodeRn": cfprVnicFcNodeRn,
       "cfprVnicFcNodeAddrData": cfprVnicFcNodeAddrData,
       "cfprVnicFcNodeFltAggr": cfprVnicFcNodeFltAggr,
       "cfprVnicFcNodeIdentPoolName": cfprVnicFcNodeIdentPoolName,
       "cfprVnicFcNodeMaxDerivableWWPN": cfprVnicFcNodeMaxDerivableWWPN,
       "cfprVnicFcNodeOperIdentPoolName": cfprVnicFcNodeOperIdentPoolName,
       "cfprVnicFcNodeOwner": cfprVnicFcNodeOwner,
       "cfprVnicFcOEIfTable": cfprVnicFcOEIfTable,
       "cfprVnicFcOEIfEntry": cfprVnicFcOEIfEntry,
       "cfprVnicFcOEIfInstanceId": cfprVnicFcOEIfInstanceId,
       "cfprVnicFcOEIfDn": cfprVnicFcOEIfDn,
       "cfprVnicFcOEIfRn": cfprVnicFcOEIfRn,
       "cfprVnicFcOEIfConfigQualifier": cfprVnicFcOEIfConfigQualifier,
       "cfprVnicFcOEIfInitiator": cfprVnicFcOEIfInitiator,
       "cfprVnicFcOEIfName": cfprVnicFcOEIfName,
       "cfprVnicFcOEIfOperState": cfprVnicFcOEIfOperState,
       "cfprVnicFcOEIfOperVnetDn": cfprVnicFcOEIfOperVnetDn,
       "cfprVnicFcOEIfOperVnetName": cfprVnicFcOEIfOperVnetName,
       "cfprVnicFcOEIfOwner": cfprVnicFcOEIfOwner,
       "cfprVnicFcOEIfPubNwId": cfprVnicFcOEIfPubNwId,
       "cfprVnicFcOEIfSharing": cfprVnicFcOEIfSharing,
       "cfprVnicFcOEIfSwitchId": cfprVnicFcOEIfSwitchId,
       "cfprVnicFcOEIfType": cfprVnicFcOEIfType,
       "cfprVnicFcOEIfVnet": cfprVnicFcOEIfVnet,
       "cfprVnicIPv4DhcpTable": cfprVnicIPv4DhcpTable,
       "cfprVnicIPv4DhcpEntry": cfprVnicIPv4DhcpEntry,
       "cfprVnicIPv4DhcpInstanceId": cfprVnicIPv4DhcpInstanceId,
       "cfprVnicIPv4DhcpDn": cfprVnicIPv4DhcpDn,
       "cfprVnicIPv4DhcpRn": cfprVnicIPv4DhcpRn,
       "cfprVnicIPv4DhcpAddr": cfprVnicIPv4DhcpAddr,
       "cfprVnicIPv4DhcpDefGw": cfprVnicIPv4DhcpDefGw,
       "cfprVnicIPv4DhcpSubnet": cfprVnicIPv4DhcpSubnet,
       "cfprVnicIPv4DnsTable": cfprVnicIPv4DnsTable,
       "cfprVnicIPv4DnsEntry": cfprVnicIPv4DnsEntry,
       "cfprVnicIPv4DnsInstanceId": cfprVnicIPv4DnsInstanceId,
       "cfprVnicIPv4DnsDn": cfprVnicIPv4DnsDn,
       "cfprVnicIPv4DnsRn": cfprVnicIPv4DnsRn,
       "cfprVnicIPv4DnsAddr": cfprVnicIPv4DnsAddr,
       "cfprVnicIPv4DnsDefGw": cfprVnicIPv4DnsDefGw,
       "cfprVnicIPv4DnsPref": cfprVnicIPv4DnsPref,
       "cfprVnicIPv4DnsSubnet": cfprVnicIPv4DnsSubnet,
       "cfprVnicIPv4IfTable": cfprVnicIPv4IfTable,
       "cfprVnicIPv4IfEntry": cfprVnicIPv4IfEntry,
       "cfprVnicIPv4IfInstanceId": cfprVnicIPv4IfInstanceId,
       "cfprVnicIPv4IfDn": cfprVnicIPv4IfDn,
       "cfprVnicIPv4IfRn": cfprVnicIPv4IfRn,
       "cfprVnicIPv4IfAddr": cfprVnicIPv4IfAddr,
       "cfprVnicIPv4IfConfigQualifier": cfprVnicIPv4IfConfigQualifier,
       "cfprVnicIPv4IfName": cfprVnicIPv4IfName,
       "cfprVnicIPv4IfOperState": cfprVnicIPv4IfOperState,
       "cfprVnicIPv4IfOperVnetDn": cfprVnicIPv4IfOperVnetDn,
       "cfprVnicIPv4IfOperVnetName": cfprVnicIPv4IfOperVnetName,
       "cfprVnicIPv4IfOwner": cfprVnicIPv4IfOwner,
       "cfprVnicIPv4IfPubNwId": cfprVnicIPv4IfPubNwId,
       "cfprVnicIPv4IfSharing": cfprVnicIPv4IfSharing,
       "cfprVnicIPv4IfSwitchId": cfprVnicIPv4IfSwitchId,
       "cfprVnicIPv4IfType": cfprVnicIPv4IfType,
       "cfprVnicIPv4IfVnet": cfprVnicIPv4IfVnet,
       "cfprVnicIPv4IscsiAddrTable": cfprVnicIPv4IscsiAddrTable,
       "cfprVnicIPv4IscsiAddrEntry": cfprVnicIPv4IscsiAddrEntry,
       "cfprVnicIPv4IscsiAddrInstanceId": cfprVnicIPv4IscsiAddrInstanceId,
       "cfprVnicIPv4IscsiAddrDn": cfprVnicIPv4IscsiAddrDn,
       "cfprVnicIPv4IscsiAddrRn": cfprVnicIPv4IscsiAddrRn,
       "cfprVnicIPv4IscsiAddrAddr": cfprVnicIPv4IscsiAddrAddr,
       "cfprVnicIPv4IscsiAddrDefGw": cfprVnicIPv4IscsiAddrDefGw,
       "cfprVnicIPv4IscsiAddrPrimDns": cfprVnicIPv4IscsiAddrPrimDns,
       "cfprVnicIPv4IscsiAddrSecDns": cfprVnicIPv4IscsiAddrSecDns,
       "cfprVnicIPv4IscsiAddrSubnet": cfprVnicIPv4IscsiAddrSubnet,
       "cfprVnicIPv4PooledIscsiAddrTable": cfprVnicIPv4PooledIscsiAddrTable,
       "cfprVnicIPv4PooledIscsiAddrEntry": cfprVnicIPv4PooledIscsiAddrEntry,
       "cfprVnicIPv4PooledIscsiAddrInstanceId": cfprVnicIPv4PooledIscsiAddrInstanceId,
       "cfprVnicIPv4PooledIscsiAddrDn": cfprVnicIPv4PooledIscsiAddrDn,
       "cfprVnicIPv4PooledIscsiAddrRn": cfprVnicIPv4PooledIscsiAddrRn,
       "cfprVnicIPv4PooledIscsiAddrAddr": cfprVnicIPv4PooledIscsiAddrAddr,
       "cfprVnicIPv4PooledIscsiAddrDefGw": cfprVnicIPv4PooledIscsiAddrDefGw,
       "cfprVnicIPv4PooledIscsiAddrIdentPoolName": cfprVnicIPv4PooledIscsiAddrIdentPoolName,
       "cfprVnicIPv4PooledIscsiAddrOperIdentPoolName": cfprVnicIPv4PooledIscsiAddrOperIdentPoolName,
       "cfprVnicIPv4PooledIscsiAddrPrimDns": cfprVnicIPv4PooledIscsiAddrPrimDns,
       "cfprVnicIPv4PooledIscsiAddrSecDns": cfprVnicIPv4PooledIscsiAddrSecDns,
       "cfprVnicIPv4PooledIscsiAddrSubnet": cfprVnicIPv4PooledIscsiAddrSubnet,
       "cfprVnicIPv4StaticRouteTable": cfprVnicIPv4StaticRouteTable,
       "cfprVnicIPv4StaticRouteEntry": cfprVnicIPv4StaticRouteEntry,
       "cfprVnicIPv4StaticRouteInstanceId": cfprVnicIPv4StaticRouteInstanceId,
       "cfprVnicIPv4StaticRouteDn": cfprVnicIPv4StaticRouteDn,
       "cfprVnicIPv4StaticRouteRn": cfprVnicIPv4StaticRouteRn,
       "cfprVnicIPv4StaticRouteAddr": cfprVnicIPv4StaticRouteAddr,
       "cfprVnicIPv4StaticRouteDefGw": cfprVnicIPv4StaticRouteDefGw,
       "cfprVnicIPv4StaticRouteGwAddr": cfprVnicIPv4StaticRouteGwAddr,
       "cfprVnicIPv4StaticRouteGwSubnet": cfprVnicIPv4StaticRouteGwSubnet,
       "cfprVnicIPv4StaticRouteSubnet": cfprVnicIPv4StaticRouteSubnet,
       "cfprVnicIScsiTable": cfprVnicIScsiTable,
       "cfprVnicIScsiEntry": cfprVnicIScsiEntry,
       "cfprVnicIScsiInstanceId": cfprVnicIScsiInstanceId,
       "cfprVnicIScsiDn": cfprVnicIScsiDn,
       "cfprVnicIScsiRn": cfprVnicIScsiRn,
       "cfprVnicIScsiAdaptorProfileName": cfprVnicIScsiAdaptorProfileName,
       "cfprVnicIScsiAddr": cfprVnicIScsiAddr,
       "cfprVnicIScsiAdminHostPort": cfprVnicIScsiAdminHostPort,
       "cfprVnicIScsiAdminVcon": cfprVnicIScsiAdminVcon,
       "cfprVnicIScsiAppRole": cfprVnicIScsiAppRole,
       "cfprVnicIScsiAuthProfileName": cfprVnicIScsiAuthProfileName,
       "cfprVnicIScsiBootDev": cfprVnicIScsiBootDev,
       "cfprVnicIScsiConfigQualifier": cfprVnicIScsiConfigQualifier,
       "cfprVnicIScsiConfigState": cfprVnicIScsiConfigState,
       "cfprVnicIScsiEquipmentDn": cfprVnicIScsiEquipmentDn,
       "cfprVnicIScsiEthEpDn": cfprVnicIScsiEthEpDn,
       "cfprVnicIScsiExtIPState": cfprVnicIScsiExtIPState,
       "cfprVnicIScsiFltAggr": cfprVnicIScsiFltAggr,
       "cfprVnicIScsiIdentPoolName": cfprVnicIScsiIdentPoolName,
       "cfprVnicIScsiInitNameSuffix": cfprVnicIScsiInitNameSuffix,
       "cfprVnicIScsiInitiatorName": cfprVnicIScsiInitiatorName,
       "cfprVnicIScsiInstType": cfprVnicIScsiInstType,
       "cfprVnicIScsiIqnIdentPoolName": cfprVnicIScsiIqnIdentPoolName,
       "cfprVnicIScsiName": cfprVnicIScsiName,
       "cfprVnicIScsiNwTemplName": cfprVnicIScsiNwTemplName,
       "cfprVnicIScsiOperAdaptorProfileName": cfprVnicIScsiOperAdaptorProfileName,
       "cfprVnicIScsiOperAuthProfileName": cfprVnicIScsiOperAuthProfileName,
       "cfprVnicIScsiOperHostPort": cfprVnicIScsiOperHostPort,
       "cfprVnicIScsiOperIdentPoolName": cfprVnicIScsiOperIdentPoolName,
       "cfprVnicIScsiOperIqnIdentPoolName": cfprVnicIScsiOperIqnIdentPoolName,
       "cfprVnicIScsiOperOrder": cfprVnicIScsiOperOrder,
       "cfprVnicIScsiOperSpeed": cfprVnicIScsiOperSpeed,
       "cfprVnicIScsiOperStatsPolicyName": cfprVnicIScsiOperStatsPolicyName,
       "cfprVnicIScsiOperVcon": cfprVnicIScsiOperVcon,
       "cfprVnicIScsiOrder": cfprVnicIScsiOrder,
       "cfprVnicIScsiOwner": cfprVnicIScsiOwner,
       "cfprVnicIScsiPinToGroupName": cfprVnicIScsiPinToGroupName,
       "cfprVnicIScsiQosPolicyName": cfprVnicIScsiQosPolicyName,
       "cfprVnicIScsiStatsPolicyName": cfprVnicIScsiStatsPolicyName,
       "cfprVnicIScsiSwitchId": cfprVnicIScsiSwitchId,
       "cfprVnicIScsiType": cfprVnicIScsiType,
       "cfprVnicIScsiVnicDefType": cfprVnicIScsiVnicDefType,
       "cfprVnicIScsiVnicName": cfprVnicIScsiVnicName,
       "cfprVnicIScsiAutoTargetIfTable": cfprVnicIScsiAutoTargetIfTable,
       "cfprVnicIScsiAutoTargetIfEntry": cfprVnicIScsiAutoTargetIfEntry,
       "cfprVnicIScsiAutoTargetIfInstanceId": cfprVnicIScsiAutoTargetIfInstanceId,
       "cfprVnicIScsiAutoTargetIfDn": cfprVnicIScsiAutoTargetIfDn,
       "cfprVnicIScsiAutoTargetIfRn": cfprVnicIScsiAutoTargetIfRn,
       "cfprVnicIScsiAutoTargetIfDhcpVendorId": cfprVnicIScsiAutoTargetIfDhcpVendorId,
       "cfprVnicIScsiBootParamsTable": cfprVnicIScsiBootParamsTable,
       "cfprVnicIScsiBootParamsEntry": cfprVnicIScsiBootParamsEntry,
       "cfprVnicIScsiBootParamsInstanceId": cfprVnicIScsiBootParamsInstanceId,
       "cfprVnicIScsiBootParamsDn": cfprVnicIScsiBootParamsDn,
       "cfprVnicIScsiBootParamsRn": cfprVnicIScsiBootParamsRn,
       "cfprVnicIScsiBootParamsDescr": cfprVnicIScsiBootParamsDescr,
       "cfprVnicIScsiBootParamsIntId": cfprVnicIScsiBootParamsIntId,
       "cfprVnicIScsiBootParamsName": cfprVnicIScsiBootParamsName,
       "cfprVnicIScsiBootParamsPolicyLevel": cfprVnicIScsiBootParamsPolicyLevel,
       "cfprVnicIScsiBootParamsPolicyOwner": cfprVnicIScsiBootParamsPolicyOwner,
       "cfprVnicIScsiBootVnicTable": cfprVnicIScsiBootVnicTable,
       "cfprVnicIScsiBootVnicEntry": cfprVnicIScsiBootVnicEntry,
       "cfprVnicIScsiBootVnicInstanceId": cfprVnicIScsiBootVnicInstanceId,
       "cfprVnicIScsiBootVnicDn": cfprVnicIScsiBootVnicDn,
       "cfprVnicIScsiBootVnicRn": cfprVnicIScsiBootVnicRn,
       "cfprVnicIScsiBootVnicAuthProfileName": cfprVnicIScsiBootVnicAuthProfileName,
       "cfprVnicIScsiBootVnicDescr": cfprVnicIScsiBootVnicDescr,
       "cfprVnicIScsiBootVnicInitiatorName": cfprVnicIScsiBootVnicInitiatorName,
       "cfprVnicIScsiBootVnicIntId": cfprVnicIScsiBootVnicIntId,
       "cfprVnicIScsiBootVnicIqnIdentPoolName": cfprVnicIScsiBootVnicIqnIdentPoolName,
       "cfprVnicIScsiBootVnicName": cfprVnicIScsiBootVnicName,
       "cfprVnicIScsiBootVnicOperAuthProfileName": cfprVnicIScsiBootVnicOperAuthProfileName,
       "cfprVnicIScsiBootVnicOperIqnIdentPoolName": cfprVnicIScsiBootVnicOperIqnIdentPoolName,
       "cfprVnicIScsiBootVnicPolicyLevel": cfprVnicIScsiBootVnicPolicyLevel,
       "cfprVnicIScsiBootVnicPolicyOwner": cfprVnicIScsiBootVnicPolicyOwner,
       "cfprVnicIScsiLCPTable": cfprVnicIScsiLCPTable,
       "cfprVnicIScsiLCPEntry": cfprVnicIScsiLCPEntry,
       "cfprVnicIScsiLCPInstanceId": cfprVnicIScsiLCPInstanceId,
       "cfprVnicIScsiLCPDn": cfprVnicIScsiLCPDn,
       "cfprVnicIScsiLCPRn": cfprVnicIScsiLCPRn,
       "cfprVnicIScsiLCPAdaptorProfileName": cfprVnicIScsiLCPAdaptorProfileName,
       "cfprVnicIScsiLCPAddr": cfprVnicIScsiLCPAddr,
       "cfprVnicIScsiLCPAdminHostPort": cfprVnicIScsiLCPAdminHostPort,
       "cfprVnicIScsiLCPAdminVcon": cfprVnicIScsiLCPAdminVcon,
       "cfprVnicIScsiLCPAppRole": cfprVnicIScsiLCPAppRole,
       "cfprVnicIScsiLCPBootDev": cfprVnicIScsiLCPBootDev,
       "cfprVnicIScsiLCPConfigQualifier": cfprVnicIScsiLCPConfigQualifier,
       "cfprVnicIScsiLCPConfigState": cfprVnicIScsiLCPConfigState,
       "cfprVnicIScsiLCPEquipmentDn": cfprVnicIScsiLCPEquipmentDn,
       "cfprVnicIScsiLCPFltAggr": cfprVnicIScsiLCPFltAggr,
       "cfprVnicIScsiLCPIdentPoolName": cfprVnicIScsiLCPIdentPoolName,
       "cfprVnicIScsiLCPInstType": cfprVnicIScsiLCPInstType,
       "cfprVnicIScsiLCPName": cfprVnicIScsiLCPName,
       "cfprVnicIScsiLCPNwTemplName": cfprVnicIScsiLCPNwTemplName,
       "cfprVnicIScsiLCPOperAdaptorProfileName": cfprVnicIScsiLCPOperAdaptorProfileName,
       "cfprVnicIScsiLCPOperHostPort": cfprVnicIScsiLCPOperHostPort,
       "cfprVnicIScsiLCPOperIdentPoolName": cfprVnicIScsiLCPOperIdentPoolName,
       "cfprVnicIScsiLCPOperOrder": cfprVnicIScsiLCPOperOrder,
       "cfprVnicIScsiLCPOperSpeed": cfprVnicIScsiLCPOperSpeed,
       "cfprVnicIScsiLCPOperStatsPolicyName": cfprVnicIScsiLCPOperStatsPolicyName,
       "cfprVnicIScsiLCPOperVcon": cfprVnicIScsiLCPOperVcon,
       "cfprVnicIScsiLCPOrder": cfprVnicIScsiLCPOrder,
       "cfprVnicIScsiLCPOwner": cfprVnicIScsiLCPOwner,
       "cfprVnicIScsiLCPPinToGroupName": cfprVnicIScsiLCPPinToGroupName,
       "cfprVnicIScsiLCPQosPolicyName": cfprVnicIScsiLCPQosPolicyName,
       "cfprVnicIScsiLCPStatsPolicyName": cfprVnicIScsiLCPStatsPolicyName,
       "cfprVnicIScsiLCPSwitchId": cfprVnicIScsiLCPSwitchId,
       "cfprVnicIScsiLCPType": cfprVnicIScsiLCPType,
       "cfprVnicIScsiLCPVnicName": cfprVnicIScsiLCPVnicName,
       "cfprVnicIScsiNodeTable": cfprVnicIScsiNodeTable,
       "cfprVnicIScsiNodeEntry": cfprVnicIScsiNodeEntry,
       "cfprVnicIScsiNodeInstanceId": cfprVnicIScsiNodeInstanceId,
       "cfprVnicIScsiNodeDn": cfprVnicIScsiNodeDn,
       "cfprVnicIScsiNodeRn": cfprVnicIScsiNodeRn,
       "cfprVnicIScsiNodeFltAggr": cfprVnicIScsiNodeFltAggr,
       "cfprVnicIScsiNodeInitNameSuffix": cfprVnicIScsiNodeInitNameSuffix,
       "cfprVnicIScsiNodeInitiatorName": cfprVnicIScsiNodeInitiatorName,
       "cfprVnicIScsiNodeIqnIdentPoolName": cfprVnicIScsiNodeIqnIdentPoolName,
       "cfprVnicIScsiNodeOperIqnIdentPoolName": cfprVnicIScsiNodeOperIqnIdentPoolName,
       "cfprVnicIScsiNodeOwner": cfprVnicIScsiNodeOwner,
       "cfprVnicIScsiStaticTargetIfTable": cfprVnicIScsiStaticTargetIfTable,
       "cfprVnicIScsiStaticTargetIfEntry": cfprVnicIScsiStaticTargetIfEntry,
       "cfprVnicIScsiStaticTargetIfInstanceId": cfprVnicIScsiStaticTargetIfInstanceId,
       "cfprVnicIScsiStaticTargetIfDn": cfprVnicIScsiStaticTargetIfDn,
       "cfprVnicIScsiStaticTargetIfRn": cfprVnicIScsiStaticTargetIfRn,
       "cfprVnicIScsiStaticTargetIfAuthProfileName": cfprVnicIScsiStaticTargetIfAuthProfileName,
       "cfprVnicIScsiStaticTargetIfIpAddress": cfprVnicIScsiStaticTargetIfIpAddress,
       "cfprVnicIScsiStaticTargetIfName": cfprVnicIScsiStaticTargetIfName,
       "cfprVnicIScsiStaticTargetIfOperAuthProfileName": cfprVnicIScsiStaticTargetIfOperAuthProfileName,
       "cfprVnicIScsiStaticTargetIfPort": cfprVnicIScsiStaticTargetIfPort,
       "cfprVnicIScsiStaticTargetIfPriority": cfprVnicIScsiStaticTargetIfPriority,
       "cfprVnicInternalProfileTable": cfprVnicInternalProfileTable,
       "cfprVnicInternalProfileEntry": cfprVnicInternalProfileEntry,
       "cfprVnicInternalProfileInstanceId": cfprVnicInternalProfileInstanceId,
       "cfprVnicInternalProfileDn": cfprVnicInternalProfileDn,
       "cfprVnicInternalProfileRn": cfprVnicInternalProfileRn,
       "cfprVnicInternalProfileDescr": cfprVnicInternalProfileDescr,
       "cfprVnicInternalProfileIntId": cfprVnicInternalProfileIntId,
       "cfprVnicInternalProfileMaxPorts": cfprVnicInternalProfileMaxPorts,
       "cfprVnicInternalProfileName": cfprVnicInternalProfileName,
       "cfprVnicInternalProfilePolicyLevel": cfprVnicInternalProfilePolicyLevel,
       "cfprVnicInternalProfilePolicyOwner": cfprVnicInternalProfilePolicyOwner,
       "cfprVnicIpV4HistoryTable": cfprVnicIpV4HistoryTable,
       "cfprVnicIpV4HistoryEntry": cfprVnicIpV4HistoryEntry,
       "cfprVnicIpV4HistoryInstanceId": cfprVnicIpV4HistoryInstanceId,
       "cfprVnicIpV4HistoryDn": cfprVnicIpV4HistoryDn,
       "cfprVnicIpV4HistoryRn": cfprVnicIpV4HistoryRn,
       "cfprVnicIpV4HistoryOldIpV4Addr": cfprVnicIpV4HistoryOldIpV4Addr,
       "cfprVnicIpV4MgmtPooledAddrTable": cfprVnicIpV4MgmtPooledAddrTable,
       "cfprVnicIpV4MgmtPooledAddrEntry": cfprVnicIpV4MgmtPooledAddrEntry,
       "cfprVnicIpV4MgmtPooledAddrInstanceId": cfprVnicIpV4MgmtPooledAddrInstanceId,
       "cfprVnicIpV4MgmtPooledAddrDn": cfprVnicIpV4MgmtPooledAddrDn,
       "cfprVnicIpV4MgmtPooledAddrRn": cfprVnicIpV4MgmtPooledAddrRn,
       "cfprVnicIpV4MgmtPooledAddrAddr": cfprVnicIpV4MgmtPooledAddrAddr,
       "cfprVnicIpV4MgmtPooledAddrDefGw": cfprVnicIpV4MgmtPooledAddrDefGw,
       "cfprVnicIpV4MgmtPooledAddrName": cfprVnicIpV4MgmtPooledAddrName,
       "cfprVnicIpV4MgmtPooledAddrOperName": cfprVnicIpV4MgmtPooledAddrOperName,
       "cfprVnicIpV4MgmtPooledAddrPrimDns": cfprVnicIpV4MgmtPooledAddrPrimDns,
       "cfprVnicIpV4MgmtPooledAddrSecDns": cfprVnicIpV4MgmtPooledAddrSecDns,
       "cfprVnicIpV4MgmtPooledAddrSubnet": cfprVnicIpV4MgmtPooledAddrSubnet,
       "cfprVnicIpV4PooledAddrTable": cfprVnicIpV4PooledAddrTable,
       "cfprVnicIpV4PooledAddrEntry": cfprVnicIpV4PooledAddrEntry,
       "cfprVnicIpV4PooledAddrInstanceId": cfprVnicIpV4PooledAddrInstanceId,
       "cfprVnicIpV4PooledAddrDn": cfprVnicIpV4PooledAddrDn,
       "cfprVnicIpV4PooledAddrRn": cfprVnicIpV4PooledAddrRn,
       "cfprVnicIpV4PooledAddrAddr": cfprVnicIpV4PooledAddrAddr,
       "cfprVnicIpV4PooledAddrDefGw": cfprVnicIpV4PooledAddrDefGw,
       "cfprVnicIpV4PooledAddrName": cfprVnicIpV4PooledAddrName,
       "cfprVnicIpV4PooledAddrOperName": cfprVnicIpV4PooledAddrOperName,
       "cfprVnicIpV4PooledAddrPrimDns": cfprVnicIpV4PooledAddrPrimDns,
       "cfprVnicIpV4PooledAddrSecDns": cfprVnicIpV4PooledAddrSecDns,
       "cfprVnicIpV4PooledAddrSubnet": cfprVnicIpV4PooledAddrSubnet,
       "cfprVnicIpV4ProfDerivedAddrTable": cfprVnicIpV4ProfDerivedAddrTable,
       "cfprVnicIpV4ProfDerivedAddrEntry": cfprVnicIpV4ProfDerivedAddrEntry,
       "cfprVnicIpV4ProfDerivedAddrInstanceId": cfprVnicIpV4ProfDerivedAddrInstanceId,
       "cfprVnicIpV4ProfDerivedAddrDn": cfprVnicIpV4ProfDerivedAddrDn,
       "cfprVnicIpV4ProfDerivedAddrRn": cfprVnicIpV4ProfDerivedAddrRn,
       "cfprVnicIpV4ProfDerivedAddrAddr": cfprVnicIpV4ProfDerivedAddrAddr,
       "cfprVnicIpV4ProfDerivedAddrDefGw": cfprVnicIpV4ProfDerivedAddrDefGw,
       "cfprVnicIpV4ProfDerivedAddrSubnet": cfprVnicIpV4ProfDerivedAddrSubnet,
       "cfprVnicIpV4StaticAddrTable": cfprVnicIpV4StaticAddrTable,
       "cfprVnicIpV4StaticAddrEntry": cfprVnicIpV4StaticAddrEntry,
       "cfprVnicIpV4StaticAddrInstanceId": cfprVnicIpV4StaticAddrInstanceId,
       "cfprVnicIpV4StaticAddrDn": cfprVnicIpV4StaticAddrDn,
       "cfprVnicIpV4StaticAddrRn": cfprVnicIpV4StaticAddrRn,
       "cfprVnicIpV4StaticAddrAddr": cfprVnicIpV4StaticAddrAddr,
       "cfprVnicIpV4StaticAddrDefGw": cfprVnicIpV4StaticAddrDefGw,
       "cfprVnicIpV4StaticAddrPrimDns": cfprVnicIpV4StaticAddrPrimDns,
       "cfprVnicIpV4StaticAddrSecDns": cfprVnicIpV4StaticAddrSecDns,
       "cfprVnicIpV4StaticAddrSubnet": cfprVnicIpV4StaticAddrSubnet,
       "cfprVnicIpV6HistoryTable": cfprVnicIpV6HistoryTable,
       "cfprVnicIpV6HistoryEntry": cfprVnicIpV6HistoryEntry,
       "cfprVnicIpV6HistoryInstanceId": cfprVnicIpV6HistoryInstanceId,
       "cfprVnicIpV6HistoryDn": cfprVnicIpV6HistoryDn,
       "cfprVnicIpV6HistoryRn": cfprVnicIpV6HistoryRn,
       "cfprVnicIpV6HistoryOldIpV6Addr": cfprVnicIpV6HistoryOldIpV6Addr,
       "cfprVnicIpV6MgmtPooledAddrTable": cfprVnicIpV6MgmtPooledAddrTable,
       "cfprVnicIpV6MgmtPooledAddrEntry": cfprVnicIpV6MgmtPooledAddrEntry,
       "cfprVnicIpV6MgmtPooledAddrInstanceId": cfprVnicIpV6MgmtPooledAddrInstanceId,
       "cfprVnicIpV6MgmtPooledAddrDn": cfprVnicIpV6MgmtPooledAddrDn,
       "cfprVnicIpV6MgmtPooledAddrRn": cfprVnicIpV6MgmtPooledAddrRn,
       "cfprVnicIpV6MgmtPooledAddrAddr": cfprVnicIpV6MgmtPooledAddrAddr,
       "cfprVnicIpV6MgmtPooledAddrDefGw": cfprVnicIpV6MgmtPooledAddrDefGw,
       "cfprVnicIpV6MgmtPooledAddrName": cfprVnicIpV6MgmtPooledAddrName,
       "cfprVnicIpV6MgmtPooledAddrOperName": cfprVnicIpV6MgmtPooledAddrOperName,
       "cfprVnicIpV6MgmtPooledAddrPrefix": cfprVnicIpV6MgmtPooledAddrPrefix,
       "cfprVnicIpV6MgmtPooledAddrPrimDns": cfprVnicIpV6MgmtPooledAddrPrimDns,
       "cfprVnicIpV6MgmtPooledAddrSecDns": cfprVnicIpV6MgmtPooledAddrSecDns,
       "cfprVnicIpV6StaticAddrTable": cfprVnicIpV6StaticAddrTable,
       "cfprVnicIpV6StaticAddrEntry": cfprVnicIpV6StaticAddrEntry,
       "cfprVnicIpV6StaticAddrInstanceId": cfprVnicIpV6StaticAddrInstanceId,
       "cfprVnicIpV6StaticAddrDn": cfprVnicIpV6StaticAddrDn,
       "cfprVnicIpV6StaticAddrRn": cfprVnicIpV6StaticAddrRn,
       "cfprVnicIpV6StaticAddrAddr": cfprVnicIpV6StaticAddrAddr,
       "cfprVnicIpV6StaticAddrDefGw": cfprVnicIpV6StaticAddrDefGw,
       "cfprVnicIpV6StaticAddrPrefix": cfprVnicIpV6StaticAddrPrefix,
       "cfprVnicIpV6StaticAddrPrimDns": cfprVnicIpV6StaticAddrPrimDns,
       "cfprVnicIpV6StaticAddrSecDns": cfprVnicIpV6StaticAddrSecDns,
       "cfprVnicIpcTable": cfprVnicIpcTable,
       "cfprVnicIpcEntry": cfprVnicIpcEntry,
       "cfprVnicIpcInstanceId": cfprVnicIpcInstanceId,
       "cfprVnicIpcDn": cfprVnicIpcDn,
       "cfprVnicIpcRn": cfprVnicIpcRn,
       "cfprVnicIpcAdaptorProfileName": cfprVnicIpcAdaptorProfileName,
       "cfprVnicIpcAddr": cfprVnicIpcAddr,
       "cfprVnicIpcAdminHostPort": cfprVnicIpcAdminHostPort,
       "cfprVnicIpcAdminVcon": cfprVnicIpcAdminVcon,
       "cfprVnicIpcAppRole": cfprVnicIpcAppRole,
       "cfprVnicIpcBootDev": cfprVnicIpcBootDev,
       "cfprVnicIpcConfigQualifier": cfprVnicIpcConfigQualifier,
       "cfprVnicIpcConfigState": cfprVnicIpcConfigState,
       "cfprVnicIpcEquipmentDn": cfprVnicIpcEquipmentDn,
       "cfprVnicIpcIdentPoolName": cfprVnicIpcIdentPoolName,
       "cfprVnicIpcInstType": cfprVnicIpcInstType,
       "cfprVnicIpcMtu": cfprVnicIpcMtu,
       "cfprVnicIpcName": cfprVnicIpcName,
       "cfprVnicIpcNwCtrlPolicyName": cfprVnicIpcNwCtrlPolicyName,
       "cfprVnicIpcNwTemplName": cfprVnicIpcNwTemplName,
       "cfprVnicIpcOperAdaptorProfileName": cfprVnicIpcOperAdaptorProfileName,
       "cfprVnicIpcOperHostPort": cfprVnicIpcOperHostPort,
       "cfprVnicIpcOperIdentPoolName": cfprVnicIpcOperIdentPoolName,
       "cfprVnicIpcOperNwCtrlPolicyName": cfprVnicIpcOperNwCtrlPolicyName,
       "cfprVnicIpcOperNwTemplName": cfprVnicIpcOperNwTemplName,
       "cfprVnicIpcOperOrder": cfprVnicIpcOperOrder,
       "cfprVnicIpcOperPinToGroupName": cfprVnicIpcOperPinToGroupName,
       "cfprVnicIpcOperQosPolicyName": cfprVnicIpcOperQosPolicyName,
       "cfprVnicIpcOperSpeed": cfprVnicIpcOperSpeed,
       "cfprVnicIpcOperStatsPolicyName": cfprVnicIpcOperStatsPolicyName,
       "cfprVnicIpcOperVcon": cfprVnicIpcOperVcon,
       "cfprVnicIpcOrder": cfprVnicIpcOrder,
       "cfprVnicIpcOwner": cfprVnicIpcOwner,
       "cfprVnicIpcPinToGroupName": cfprVnicIpcPinToGroupName,
       "cfprVnicIpcQosPolicyName": cfprVnicIpcQosPolicyName,
       "cfprVnicIpcStatsPolicyName": cfprVnicIpcStatsPolicyName,
       "cfprVnicIpcSwitchId": cfprVnicIpcSwitchId,
       "cfprVnicIpcType": cfprVnicIpcType,
       "cfprVnicIpcIfTable": cfprVnicIpcIfTable,
       "cfprVnicIpcIfEntry": cfprVnicIpcIfEntry,
       "cfprVnicIpcIfInstanceId": cfprVnicIpcIfInstanceId,
       "cfprVnicIpcIfDn": cfprVnicIpcIfDn,
       "cfprVnicIpcIfRn": cfprVnicIpcIfRn,
       "cfprVnicIpcIfAddr": cfprVnicIpcIfAddr,
       "cfprVnicIpcIfConfigQualifier": cfprVnicIpcIfConfigQualifier,
       "cfprVnicIpcIfDefaultNet": cfprVnicIpcIfDefaultNet,
       "cfprVnicIpcIfName": cfprVnicIpcIfName,
       "cfprVnicIpcIfOperState": cfprVnicIpcIfOperState,
       "cfprVnicIpcIfOperVnetDn": cfprVnicIpcIfOperVnetDn,
       "cfprVnicIpcIfOperVnetName": cfprVnicIpcIfOperVnetName,
       "cfprVnicIpcIfOwner": cfprVnicIpcIfOwner,
       "cfprVnicIpcIfPubNwId": cfprVnicIpcIfPubNwId,
       "cfprVnicIpcIfSharing": cfprVnicIpcIfSharing,
       "cfprVnicIpcIfSwitchId": cfprVnicIpcIfSwitchId,
       "cfprVnicIpcIfType": cfprVnicIpcIfType,
       "cfprVnicIpcIfVnet": cfprVnicIpcIfVnet,
       "cfprVnicIqnHistoryTable": cfprVnicIqnHistoryTable,
       "cfprVnicIqnHistoryEntry": cfprVnicIqnHistoryEntry,
       "cfprVnicIqnHistoryInstanceId": cfprVnicIqnHistoryInstanceId,
       "cfprVnicIqnHistoryDn": cfprVnicIqnHistoryDn,
       "cfprVnicIqnHistoryRn": cfprVnicIqnHistoryRn,
       "cfprVnicIqnHistoryOldInitiatorName": cfprVnicIqnHistoryOldInitiatorName,
       "cfprVnicLanConnPolicyTable": cfprVnicLanConnPolicyTable,
       "cfprVnicLanConnPolicyEntry": cfprVnicLanConnPolicyEntry,
       "cfprVnicLanConnPolicyInstanceId": cfprVnicLanConnPolicyInstanceId,
       "cfprVnicLanConnPolicyDn": cfprVnicLanConnPolicyDn,
       "cfprVnicLanConnPolicyRn": cfprVnicLanConnPolicyRn,
       "cfprVnicLanConnPolicyDescr": cfprVnicLanConnPolicyDescr,
       "cfprVnicLanConnPolicyFltAggr": cfprVnicLanConnPolicyFltAggr,
       "cfprVnicLanConnPolicyIntId": cfprVnicLanConnPolicyIntId,
       "cfprVnicLanConnPolicyName": cfprVnicLanConnPolicyName,
       "cfprVnicLanConnPolicyPolicyLevel": cfprVnicLanConnPolicyPolicyLevel,
       "cfprVnicLanConnPolicyPolicyOwner": cfprVnicLanConnPolicyPolicyOwner,
       "cfprVnicLanConnTemplTable": cfprVnicLanConnTemplTable,
       "cfprVnicLanConnTemplEntry": cfprVnicLanConnTemplEntry,
       "cfprVnicLanConnTemplInstanceId": cfprVnicLanConnTemplInstanceId,
       "cfprVnicLanConnTemplDn": cfprVnicLanConnTemplDn,
       "cfprVnicLanConnTemplRn": cfprVnicLanConnTemplRn,
       "cfprVnicLanConnTemplDescr": cfprVnicLanConnTemplDescr,
       "cfprVnicLanConnTemplIdentPoolName": cfprVnicLanConnTemplIdentPoolName,
       "cfprVnicLanConnTemplIntId": cfprVnicLanConnTemplIntId,
       "cfprVnicLanConnTemplMtu": cfprVnicLanConnTemplMtu,
       "cfprVnicLanConnTemplName": cfprVnicLanConnTemplName,
       "cfprVnicLanConnTemplNwCtrlPolicyName": cfprVnicLanConnTemplNwCtrlPolicyName,
       "cfprVnicLanConnTemplOperIdentPoolName": cfprVnicLanConnTemplOperIdentPoolName,
       "cfprVnicLanConnTemplOperNwCtrlPolicyName": cfprVnicLanConnTemplOperNwCtrlPolicyName,
       "cfprVnicLanConnTemplOperQosPolicyName": cfprVnicLanConnTemplOperQosPolicyName,
       "cfprVnicLanConnTemplOperStatsPolicyName": cfprVnicLanConnTemplOperStatsPolicyName,
       "cfprVnicLanConnTemplPinToGroupName": cfprVnicLanConnTemplPinToGroupName,
       "cfprVnicLanConnTemplPolicyLevel": cfprVnicLanConnTemplPolicyLevel,
       "cfprVnicLanConnTemplPolicyOwner": cfprVnicLanConnTemplPolicyOwner,
       "cfprVnicLanConnTemplQosPolicyName": cfprVnicLanConnTemplQosPolicyName,
       "cfprVnicLanConnTemplStatsPolicyName": cfprVnicLanConnTemplStatsPolicyName,
       "cfprVnicLanConnTemplSwitchId": cfprVnicLanConnTemplSwitchId,
       "cfprVnicLanConnTemplTarget": cfprVnicLanConnTemplTarget,
       "cfprVnicLanConnTemplTemplType": cfprVnicLanConnTemplTemplType,
       "cfprVnicLifVlanTable": cfprVnicLifVlanTable,
       "cfprVnicLifVlanEntry": cfprVnicLifVlanEntry,
       "cfprVnicLifVlanInstanceId": cfprVnicLifVlanInstanceId,
       "cfprVnicLifVlanDn": cfprVnicLifVlanDn,
       "cfprVnicLifVlanRn": cfprVnicLifVlanRn,
       "cfprVnicLifVlanAddr": cfprVnicLifVlanAddr,
       "cfprVnicLifVlanConfigQualifier": cfprVnicLifVlanConfigQualifier,
       "cfprVnicLifVlanDefaultNet": cfprVnicLifVlanDefaultNet,
       "cfprVnicLifVlanName": cfprVnicLifVlanName,
       "cfprVnicLifVlanOperState": cfprVnicLifVlanOperState,
       "cfprVnicLifVlanOperVnetDn": cfprVnicLifVlanOperVnetDn,
       "cfprVnicLifVlanOperVnetName": cfprVnicLifVlanOperVnetName,
       "cfprVnicLifVlanOwner": cfprVnicLifVlanOwner,
       "cfprVnicLifVlanPubNwId": cfprVnicLifVlanPubNwId,
       "cfprVnicLifVlanSharing": cfprVnicLifVlanSharing,
       "cfprVnicLifVlanSwitchId": cfprVnicLifVlanSwitchId,
       "cfprVnicLifVlanType": cfprVnicLifVlanType,
       "cfprVnicLifVlanVnet": cfprVnicLifVlanVnet,
       "cfprVnicLifVsanTable": cfprVnicLifVsanTable,
       "cfprVnicLifVsanEntry": cfprVnicLifVsanEntry,
       "cfprVnicLifVsanInstanceId": cfprVnicLifVsanInstanceId,
       "cfprVnicLifVsanDn": cfprVnicLifVsanDn,
       "cfprVnicLifVsanRn": cfprVnicLifVsanRn,
       "cfprVnicLifVsanConfigQualifier": cfprVnicLifVsanConfigQualifier,
       "cfprVnicLifVsanInitiator": cfprVnicLifVsanInitiator,
       "cfprVnicLifVsanName": cfprVnicLifVsanName,
       "cfprVnicLifVsanOperState": cfprVnicLifVsanOperState,
       "cfprVnicLifVsanOperVnetDn": cfprVnicLifVsanOperVnetDn,
       "cfprVnicLifVsanOperVnetName": cfprVnicLifVsanOperVnetName,
       "cfprVnicLifVsanOwner": cfprVnicLifVsanOwner,
       "cfprVnicLifVsanPubNwId": cfprVnicLifVsanPubNwId,
       "cfprVnicLifVsanSharing": cfprVnicLifVsanSharing,
       "cfprVnicLifVsanSwitchId": cfprVnicLifVsanSwitchId,
       "cfprVnicLifVsanType": cfprVnicLifVsanType,
       "cfprVnicLifVsanVnet": cfprVnicLifVsanVnet,
       "cfprVnicLunTable": cfprVnicLunTable,
       "cfprVnicLunEntry": cfprVnicLunEntry,
       "cfprVnicLunInstanceId": cfprVnicLunInstanceId,
       "cfprVnicLunDn": cfprVnicLunDn,
       "cfprVnicLunRn": cfprVnicLunRn,
       "cfprVnicLunBootable": cfprVnicLunBootable,
       "cfprVnicLunId": cfprVnicLunId,
       "cfprVnicMacHistoryTable": cfprVnicMacHistoryTable,
       "cfprVnicMacHistoryEntry": cfprVnicMacHistoryEntry,
       "cfprVnicMacHistoryInstanceId": cfprVnicMacHistoryInstanceId,
       "cfprVnicMacHistoryDn": cfprVnicMacHistoryDn,
       "cfprVnicMacHistoryRn": cfprVnicMacHistoryRn,
       "cfprVnicMacHistoryOldaddr": cfprVnicMacHistoryOldaddr,
       "cfprVnicOProfileAliasTable": cfprVnicOProfileAliasTable,
       "cfprVnicOProfileAliasEntry": cfprVnicOProfileAliasEntry,
       "cfprVnicOProfileAliasInstanceId": cfprVnicOProfileAliasInstanceId,
       "cfprVnicOProfileAliasDn": cfprVnicOProfileAliasDn,
       "cfprVnicOProfileAliasRn": cfprVnicOProfileAliasRn,
       "cfprVnicOProfileAliasAlias": cfprVnicOProfileAliasAlias,
       "cfprVnicOProfileAliasMgmtPlane": cfprVnicOProfileAliasMgmtPlane,
       "cfprVnicOProfileAliasVSwitchId": cfprVnicOProfileAliasVSwitchId,
       "cfprVnicOProfileAliasVSwitchName": cfprVnicOProfileAliasVSwitchName,
       "cfprVnicProfileTable": cfprVnicProfileTable,
       "cfprVnicProfileEntry": cfprVnicProfileEntry,
       "cfprVnicProfileInstanceId": cfprVnicProfileInstanceId,
       "cfprVnicProfileDn": cfprVnicProfileDn,
       "cfprVnicProfileRn": cfprVnicProfileRn,
       "cfprVnicProfileCdp": cfprVnicProfileCdp,
       "cfprVnicProfileConfigQualifier": cfprVnicProfileConfigQualifier,
       "cfprVnicProfileCos": cfprVnicProfileCos,
       "cfprVnicProfileDescr": cfprVnicProfileDescr,
       "cfprVnicProfileForgeMac": cfprVnicProfileForgeMac,
       "cfprVnicProfileHostNwIOPerf": cfprVnicProfileHostNwIOPerf,
       "cfprVnicProfileIntId": cfprVnicProfileIntId,
       "cfprVnicProfileMacRegisterMode": cfprVnicProfileMacRegisterMode,
       "cfprVnicProfileMaxPorts": cfprVnicProfileMaxPorts,
       "cfprVnicProfileName": cfprVnicProfileName,
       "cfprVnicProfileNwCtrlPolicyName": cfprVnicProfileNwCtrlPolicyName,
       "cfprVnicProfileOperNwCtrlPolicyName": cfprVnicProfileOperNwCtrlPolicyName,
       "cfprVnicProfileOperQosPolicyName": cfprVnicProfileOperQosPolicyName,
       "cfprVnicProfilePinToGroupName": cfprVnicProfilePinToGroupName,
       "cfprVnicProfilePolicyLevel": cfprVnicProfilePolicyLevel,
       "cfprVnicProfilePolicyOwner": cfprVnicProfilePolicyOwner,
       "cfprVnicProfilePortProfileUuid": cfprVnicProfilePortProfileUuid,
       "cfprVnicProfilePrimaryVlanId": cfprVnicProfilePrimaryVlanId,
       "cfprVnicProfileQosPolicyDn": cfprVnicProfileQosPolicyDn,
       "cfprVnicProfileQosPolicyId": cfprVnicProfileQosPolicyId,
       "cfprVnicProfileQosPolicyName": cfprVnicProfileQosPolicyName,
       "cfprVnicProfileSwABorderAggrPort": cfprVnicProfileSwABorderAggrPort,
       "cfprVnicProfileSwABorderPort": cfprVnicProfileSwABorderPort,
       "cfprVnicProfileSwABorderSlot": cfprVnicProfileSwABorderSlot,
       "cfprVnicProfileSwBBorderAggrPort": cfprVnicProfileSwBBorderAggrPort,
       "cfprVnicProfileSwBBorderPort": cfprVnicProfileSwBBorderPort,
       "cfprVnicProfileSwBBorderSlot": cfprVnicProfileSwBBorderSlot,
       "cfprVnicProfileType": cfprVnicProfileType,
       "cfprVnicProfileUplinkFailAction": cfprVnicProfileUplinkFailAction,
       "cfprVnicProfileAliasTable": cfprVnicProfileAliasTable,
       "cfprVnicProfileAliasEntry": cfprVnicProfileAliasEntry,
       "cfprVnicProfileAliasInstanceId": cfprVnicProfileAliasInstanceId,
       "cfprVnicProfileAliasDn": cfprVnicProfileAliasDn,
       "cfprVnicProfileAliasRn": cfprVnicProfileAliasRn,
       "cfprVnicProfileAliasAlias": cfprVnicProfileAliasAlias,
       "cfprVnicProfileAliasSwUuid": cfprVnicProfileAliasSwUuid,
       "cfprVnicProfileRefTable": cfprVnicProfileRefTable,
       "cfprVnicProfileRefEntry": cfprVnicProfileRefEntry,
       "cfprVnicProfileRefInstanceId": cfprVnicProfileRefInstanceId,
       "cfprVnicProfileRefDn": cfprVnicProfileRefDn,
       "cfprVnicProfileRefRn": cfprVnicProfileRefRn,
       "cfprVnicProfileRefName": cfprVnicProfileRefName,
       "cfprVnicProfileRefSourceDn": cfprVnicProfileRefSourceDn,
       "cfprVnicProfileSetTable": cfprVnicProfileSetTable,
       "cfprVnicProfileSetEntry": cfprVnicProfileSetEntry,
       "cfprVnicProfileSetInstanceId": cfprVnicProfileSetInstanceId,
       "cfprVnicProfileSetDn": cfprVnicProfileSetDn,
       "cfprVnicProfileSetRn": cfprVnicProfileSetRn,
       "cfprVnicProfileSetFltAggr": cfprVnicProfileSetFltAggr,
       "cfprVnicProfileSetFsmDescr": cfprVnicProfileSetFsmDescr,
       "cfprVnicProfileSetFsmPrev": cfprVnicProfileSetFsmPrev,
       "cfprVnicProfileSetFsmProgr": cfprVnicProfileSetFsmProgr,
       "cfprVnicProfileSetFsmRmtInvErrCode": cfprVnicProfileSetFsmRmtInvErrCode,
       "cfprVnicProfileSetFsmRmtInvErrDescr": cfprVnicProfileSetFsmRmtInvErrDescr,
       "cfprVnicProfileSetFsmRmtInvRslt": cfprVnicProfileSetFsmRmtInvRslt,
       "cfprVnicProfileSetFsmStageDescr": cfprVnicProfileSetFsmStageDescr,
       "cfprVnicProfileSetFsmStamp": cfprVnicProfileSetFsmStamp,
       "cfprVnicProfileSetFsmStatus": cfprVnicProfileSetFsmStatus,
       "cfprVnicProfileSetFsmTry": cfprVnicProfileSetFsmTry,
       "cfprVnicProfileSetGenNum": cfprVnicProfileSetGenNum,
       "cfprVnicProfileSetFsmTable": cfprVnicProfileSetFsmTable,
       "cfprVnicProfileSetFsmEntry": cfprVnicProfileSetFsmEntry,
       "cfprVnicProfileSetFsmInstanceId": cfprVnicProfileSetFsmInstanceId,
       "cfprVnicProfileSetFsmDn": cfprVnicProfileSetFsmDn,
       "cfprVnicProfileSetFsmRn": cfprVnicProfileSetFsmRn,
       "cfprVnicProfileSetFsmCompletionTime": cfprVnicProfileSetFsmCompletionTime,
       "cfprVnicProfileSetFsmCurrentFsm": cfprVnicProfileSetFsmCurrentFsm,
       "cfprVnicProfileSetFsmDescrData": cfprVnicProfileSetFsmDescrData,
       "cfprVnicProfileSetFsmFsmStatus": cfprVnicProfileSetFsmFsmStatus,
       "cfprVnicProfileSetFsmProgress": cfprVnicProfileSetFsmProgress,
       "cfprVnicProfileSetFsmRmtErrCode": cfprVnicProfileSetFsmRmtErrCode,
       "cfprVnicProfileSetFsmRmtErrDescr": cfprVnicProfileSetFsmRmtErrDescr,
       "cfprVnicProfileSetFsmRmtRslt": cfprVnicProfileSetFsmRmtRslt,
       "cfprVnicProfileSetFsmStageTable": cfprVnicProfileSetFsmStageTable,
       "cfprVnicProfileSetFsmStageEntry": cfprVnicProfileSetFsmStageEntry,
       "cfprVnicProfileSetFsmStageInstanceId": cfprVnicProfileSetFsmStageInstanceId,
       "cfprVnicProfileSetFsmStageDn": cfprVnicProfileSetFsmStageDn,
       "cfprVnicProfileSetFsmStageRn": cfprVnicProfileSetFsmStageRn,
       "cfprVnicProfileSetFsmStageDescrData": cfprVnicProfileSetFsmStageDescrData,
       "cfprVnicProfileSetFsmStageLastUpdateTime": cfprVnicProfileSetFsmStageLastUpdateTime,
       "cfprVnicProfileSetFsmStageName": cfprVnicProfileSetFsmStageName,
       "cfprVnicProfileSetFsmStageOrder": cfprVnicProfileSetFsmStageOrder,
       "cfprVnicProfileSetFsmStageRetry": cfprVnicProfileSetFsmStageRetry,
       "cfprVnicProfileSetFsmStageStageStatus": cfprVnicProfileSetFsmStageStageStatus,
       "cfprVnicProfileSetFsmTaskTable": cfprVnicProfileSetFsmTaskTable,
       "cfprVnicProfileSetFsmTaskEntry": cfprVnicProfileSetFsmTaskEntry,
       "cfprVnicProfileSetFsmTaskInstanceId": cfprVnicProfileSetFsmTaskInstanceId,
       "cfprVnicProfileSetFsmTaskDn": cfprVnicProfileSetFsmTaskDn,
       "cfprVnicProfileSetFsmTaskRn": cfprVnicProfileSetFsmTaskRn,
       "cfprVnicProfileSetFsmTaskCompletion": cfprVnicProfileSetFsmTaskCompletion,
       "cfprVnicProfileSetFsmTaskFlags": cfprVnicProfileSetFsmTaskFlags,
       "cfprVnicProfileSetFsmTaskItem": cfprVnicProfileSetFsmTaskItem,
       "cfprVnicProfileSetFsmTaskSeqId": cfprVnicProfileSetFsmTaskSeqId,
       "cfprVnicRackServerDiscoveryProfileTable": cfprVnicRackServerDiscoveryProfileTable,
       "cfprVnicRackServerDiscoveryProfileEntry": cfprVnicRackServerDiscoveryProfileEntry,
       "cfprVnicRackServerDiscoveryProfileInstanceId": cfprVnicRackServerDiscoveryProfileInstanceId,
       "cfprVnicRackServerDiscoveryProfileDn": cfprVnicRackServerDiscoveryProfileDn,
       "cfprVnicRackServerDiscoveryProfileRn": cfprVnicRackServerDiscoveryProfileRn,
       "cfprVnicRackServerDiscoveryProfileDescr": cfprVnicRackServerDiscoveryProfileDescr,
       "cfprVnicRackServerDiscoveryProfileIntId": cfprVnicRackServerDiscoveryProfileIntId,
       "cfprVnicRackServerDiscoveryProfileMaxPorts": cfprVnicRackServerDiscoveryProfileMaxPorts,
       "cfprVnicRackServerDiscoveryProfileName": cfprVnicRackServerDiscoveryProfileName,
       "cfprVnicRackServerDiscoveryProfilePolicyLevel": cfprVnicRackServerDiscoveryProfilePolicyLevel,
       "cfprVnicRackServerDiscoveryProfilePolicyOwner": cfprVnicRackServerDiscoveryProfilePolicyOwner,
       "cfprVnicSanConnPolicyTable": cfprVnicSanConnPolicyTable,
       "cfprVnicSanConnPolicyEntry": cfprVnicSanConnPolicyEntry,
       "cfprVnicSanConnPolicyInstanceId": cfprVnicSanConnPolicyInstanceId,
       "cfprVnicSanConnPolicyDn": cfprVnicSanConnPolicyDn,
       "cfprVnicSanConnPolicyRn": cfprVnicSanConnPolicyRn,
       "cfprVnicSanConnPolicyDescr": cfprVnicSanConnPolicyDescr,
       "cfprVnicSanConnPolicyFltAggr": cfprVnicSanConnPolicyFltAggr,
       "cfprVnicSanConnPolicyIntId": cfprVnicSanConnPolicyIntId,
       "cfprVnicSanConnPolicyName": cfprVnicSanConnPolicyName,
       "cfprVnicSanConnPolicyPolicyLevel": cfprVnicSanConnPolicyPolicyLevel,
       "cfprVnicSanConnPolicyPolicyOwner": cfprVnicSanConnPolicyPolicyOwner,
       "cfprVnicSanConnTemplTable": cfprVnicSanConnTemplTable,
       "cfprVnicSanConnTemplEntry": cfprVnicSanConnTemplEntry,
       "cfprVnicSanConnTemplInstanceId": cfprVnicSanConnTemplInstanceId,
       "cfprVnicSanConnTemplDn": cfprVnicSanConnTemplDn,
       "cfprVnicSanConnTemplRn": cfprVnicSanConnTemplRn,
       "cfprVnicSanConnTemplDescr": cfprVnicSanConnTemplDescr,
       "cfprVnicSanConnTemplIdentPoolName": cfprVnicSanConnTemplIdentPoolName,
       "cfprVnicSanConnTemplIntId": cfprVnicSanConnTemplIntId,
       "cfprVnicSanConnTemplMaxDataFieldSize": cfprVnicSanConnTemplMaxDataFieldSize,
       "cfprVnicSanConnTemplName": cfprVnicSanConnTemplName,
       "cfprVnicSanConnTemplNwCtrlPolicyName": cfprVnicSanConnTemplNwCtrlPolicyName,
       "cfprVnicSanConnTemplOperIdentPoolName": cfprVnicSanConnTemplOperIdentPoolName,
       "cfprVnicSanConnTemplOperQosPolicyName": cfprVnicSanConnTemplOperQosPolicyName,
       "cfprVnicSanConnTemplOperStatsPolicyName": cfprVnicSanConnTemplOperStatsPolicyName,
       "cfprVnicSanConnTemplPinToGroupName": cfprVnicSanConnTemplPinToGroupName,
       "cfprVnicSanConnTemplPolicyLevel": cfprVnicSanConnTemplPolicyLevel,
       "cfprVnicSanConnTemplPolicyOwner": cfprVnicSanConnTemplPolicyOwner,
       "cfprVnicSanConnTemplQosPolicyName": cfprVnicSanConnTemplQosPolicyName,
       "cfprVnicSanConnTemplStatsPolicyName": cfprVnicSanConnTemplStatsPolicyName,
       "cfprVnicSanConnTemplSwitchId": cfprVnicSanConnTemplSwitchId,
       "cfprVnicSanConnTemplTarget": cfprVnicSanConnTemplTarget,
       "cfprVnicSanConnTemplTemplType": cfprVnicSanConnTemplTemplType,
       "cfprVnicScsiTable": cfprVnicScsiTable,
       "cfprVnicScsiEntry": cfprVnicScsiEntry,
       "cfprVnicScsiInstanceId": cfprVnicScsiInstanceId,
       "cfprVnicScsiDn": cfprVnicScsiDn,
       "cfprVnicScsiRn": cfprVnicScsiRn,
       "cfprVnicScsiAdaptorProfileName": cfprVnicScsiAdaptorProfileName,
       "cfprVnicScsiAdminHostPort": cfprVnicScsiAdminHostPort,
       "cfprVnicScsiAdminVcon": cfprVnicScsiAdminVcon,
       "cfprVnicScsiAppRole": cfprVnicScsiAppRole,
       "cfprVnicScsiBootDev": cfprVnicScsiBootDev,
       "cfprVnicScsiConfigQualifier": cfprVnicScsiConfigQualifier,
       "cfprVnicScsiConfigState": cfprVnicScsiConfigState,
       "cfprVnicScsiEquipmentDn": cfprVnicScsiEquipmentDn,
       "cfprVnicScsiIdentPoolName": cfprVnicScsiIdentPoolName,
       "cfprVnicScsiInstType": cfprVnicScsiInstType,
       "cfprVnicScsiName": cfprVnicScsiName,
       "cfprVnicScsiNwTemplName": cfprVnicScsiNwTemplName,
       "cfprVnicScsiOperHostPort": cfprVnicScsiOperHostPort,
       "cfprVnicScsiOperOrder": cfprVnicScsiOperOrder,
       "cfprVnicScsiOperSpeed": cfprVnicScsiOperSpeed,
       "cfprVnicScsiOperStatsPolicyName": cfprVnicScsiOperStatsPolicyName,
       "cfprVnicScsiOperVcon": cfprVnicScsiOperVcon,
       "cfprVnicScsiOrder": cfprVnicScsiOrder,
       "cfprVnicScsiOwner": cfprVnicScsiOwner,
       "cfprVnicScsiPinToGroupName": cfprVnicScsiPinToGroupName,
       "cfprVnicScsiQosPolicyName": cfprVnicScsiQosPolicyName,
       "cfprVnicScsiStatsPolicyName": cfprVnicScsiStatsPolicyName,
       "cfprVnicScsiSwitchId": cfprVnicScsiSwitchId,
       "cfprVnicScsiType": cfprVnicScsiType,
       "cfprVnicScsiIfTable": cfprVnicScsiIfTable,
       "cfprVnicScsiIfEntry": cfprVnicScsiIfEntry,
       "cfprVnicScsiIfInstanceId": cfprVnicScsiIfInstanceId,
       "cfprVnicScsiIfDn": cfprVnicScsiIfDn,
       "cfprVnicScsiIfRn": cfprVnicScsiIfRn,
       "cfprVnicScsiIfAddr": cfprVnicScsiIfAddr,
       "cfprVnicScsiIfConfigQualifier": cfprVnicScsiIfConfigQualifier,
       "cfprVnicScsiIfName": cfprVnicScsiIfName,
       "cfprVnicScsiIfOperState": cfprVnicScsiIfOperState,
       "cfprVnicScsiIfOperVnetDn": cfprVnicScsiIfOperVnetDn,
       "cfprVnicScsiIfOperVnetName": cfprVnicScsiIfOperVnetName,
       "cfprVnicScsiIfOwner": cfprVnicScsiIfOwner,
       "cfprVnicScsiIfPubNwId": cfprVnicScsiIfPubNwId,
       "cfprVnicScsiIfSharing": cfprVnicScsiIfSharing,
       "cfprVnicScsiIfSwitchId": cfprVnicScsiIfSwitchId,
       "cfprVnicScsiIfType": cfprVnicScsiIfType,
       "cfprVnicScsiIfVnet": cfprVnicScsiIfVnet,
       "cfprVnicUsnicConPolicyTable": cfprVnicUsnicConPolicyTable,
       "cfprVnicUsnicConPolicyEntry": cfprVnicUsnicConPolicyEntry,
       "cfprVnicUsnicConPolicyInstanceId": cfprVnicUsnicConPolicyInstanceId,
       "cfprVnicUsnicConPolicyDn": cfprVnicUsnicConPolicyDn,
       "cfprVnicUsnicConPolicyRn": cfprVnicUsnicConPolicyRn,
       "cfprVnicUsnicConPolicyAdaptorProfileName": cfprVnicUsnicConPolicyAdaptorProfileName,
       "cfprVnicUsnicConPolicyDescr": cfprVnicUsnicConPolicyDescr,
       "cfprVnicUsnicConPolicyIntId": cfprVnicUsnicConPolicyIntId,
       "cfprVnicUsnicConPolicyName": cfprVnicUsnicConPolicyName,
       "cfprVnicUsnicConPolicyPolicyLevel": cfprVnicUsnicConPolicyPolicyLevel,
       "cfprVnicUsnicConPolicyPolicyOwner": cfprVnicUsnicConPolicyPolicyOwner,
       "cfprVnicUsnicConPolicyUsnicCount": cfprVnicUsnicConPolicyUsnicCount,
       "cfprVnicUsnicConPolicyRefTable": cfprVnicUsnicConPolicyRefTable,
       "cfprVnicUsnicConPolicyRefEntry": cfprVnicUsnicConPolicyRefEntry,
       "cfprVnicUsnicConPolicyRefInstanceId": cfprVnicUsnicConPolicyRefInstanceId,
       "cfprVnicUsnicConPolicyRefDn": cfprVnicUsnicConPolicyRefDn,
       "cfprVnicUsnicConPolicyRefRn": cfprVnicUsnicConPolicyRefRn,
       "cfprVnicUsnicConPolicyRefConPolicyName": cfprVnicUsnicConPolicyRefConPolicyName,
       "cfprVnicUsnicConPolicyRefOperConPolicyName": cfprVnicUsnicConPolicyRefOperConPolicyName,
       "cfprVnicVhbaBehPolicyTable": cfprVnicVhbaBehPolicyTable,
       "cfprVnicVhbaBehPolicyEntry": cfprVnicVhbaBehPolicyEntry,
       "cfprVnicVhbaBehPolicyInstanceId": cfprVnicVhbaBehPolicyInstanceId,
       "cfprVnicVhbaBehPolicyDn": cfprVnicVhbaBehPolicyDn,
       "cfprVnicVhbaBehPolicyRn": cfprVnicVhbaBehPolicyRn,
       "cfprVnicVhbaBehPolicyAction": cfprVnicVhbaBehPolicyAction,
       "cfprVnicVhbaBehPolicyDescr": cfprVnicVhbaBehPolicyDescr,
       "cfprVnicVhbaBehPolicyIntId": cfprVnicVhbaBehPolicyIntId,
       "cfprVnicVhbaBehPolicyName": cfprVnicVhbaBehPolicyName,
       "cfprVnicVhbaBehPolicyNwTemplName": cfprVnicVhbaBehPolicyNwTemplName,
       "cfprVnicVhbaBehPolicyPolicyLevel": cfprVnicVhbaBehPolicyPolicyLevel,
       "cfprVnicVhbaBehPolicyPolicyOwner": cfprVnicVhbaBehPolicyPolicyOwner,
       "cfprVnicVhbaBehPolicyType": cfprVnicVhbaBehPolicyType,
       "cfprVnicVlanTable": cfprVnicVlanTable,
       "cfprVnicVlanEntry": cfprVnicVlanEntry,
       "cfprVnicVlanInstanceId": cfprVnicVlanInstanceId,
       "cfprVnicVlanDn": cfprVnicVlanDn,
       "cfprVnicVlanRn": cfprVnicVlanRn,
       "cfprVnicVlanConfigQualifier": cfprVnicVlanConfigQualifier,
       "cfprVnicVlanFltAggr": cfprVnicVlanFltAggr,
       "cfprVnicVlanName": cfprVnicVlanName,
       "cfprVnicVlanOperState": cfprVnicVlanOperState,
       "cfprVnicVlanOperVnetDn": cfprVnicVlanOperVnetDn,
       "cfprVnicVlanOperVnetName": cfprVnicVlanOperVnetName,
       "cfprVnicVlanOwner": cfprVnicVlanOwner,
       "cfprVnicVlanPubNwId": cfprVnicVlanPubNwId,
       "cfprVnicVlanSharing": cfprVnicVlanSharing,
       "cfprVnicVlanSwitchId": cfprVnicVlanSwitchId,
       "cfprVnicVlanType": cfprVnicVlanType,
       "cfprVnicVlanVlanName": cfprVnicVlanVlanName,
       "cfprVnicVlanVnet": cfprVnicVlanVnet,
       "cfprVnicVmqConPolicyTable": cfprVnicVmqConPolicyTable,
       "cfprVnicVmqConPolicyEntry": cfprVnicVmqConPolicyEntry,
       "cfprVnicVmqConPolicyInstanceId": cfprVnicVmqConPolicyInstanceId,
       "cfprVnicVmqConPolicyDn": cfprVnicVmqConPolicyDn,
       "cfprVnicVmqConPolicyRn": cfprVnicVmqConPolicyRn,
       "cfprVnicVmqConPolicyDescr": cfprVnicVmqConPolicyDescr,
       "cfprVnicVmqConPolicyIntId": cfprVnicVmqConPolicyIntId,
       "cfprVnicVmqConPolicyIntrCount": cfprVnicVmqConPolicyIntrCount,
       "cfprVnicVmqConPolicyName": cfprVnicVmqConPolicyName,
       "cfprVnicVmqConPolicyPolicyLevel": cfprVnicVmqConPolicyPolicyLevel,
       "cfprVnicVmqConPolicyPolicyOwner": cfprVnicVmqConPolicyPolicyOwner,
       "cfprVnicVmqConPolicyVmqCount": cfprVnicVmqConPolicyVmqCount,
       "cfprVnicVmqConPolicyRefTable": cfprVnicVmqConPolicyRefTable,
       "cfprVnicVmqConPolicyRefEntry": cfprVnicVmqConPolicyRefEntry,
       "cfprVnicVmqConPolicyRefInstanceId": cfprVnicVmqConPolicyRefInstanceId,
       "cfprVnicVmqConPolicyRefDn": cfprVnicVmqConPolicyRefDn,
       "cfprVnicVmqConPolicyRefRn": cfprVnicVmqConPolicyRefRn,
       "cfprVnicVmqConPolicyRefConPolicyName": cfprVnicVmqConPolicyRefConPolicyName,
       "cfprVnicVmqConPolicyRefOperConPolicyName": cfprVnicVmqConPolicyRefOperConPolicyName,
       "cfprVnicVnicBehPolicyTable": cfprVnicVnicBehPolicyTable,
       "cfprVnicVnicBehPolicyEntry": cfprVnicVnicBehPolicyEntry,
       "cfprVnicVnicBehPolicyInstanceId": cfprVnicVnicBehPolicyInstanceId,
       "cfprVnicVnicBehPolicyDn": cfprVnicVnicBehPolicyDn,
       "cfprVnicVnicBehPolicyRn": cfprVnicVnicBehPolicyRn,
       "cfprVnicVnicBehPolicyAction": cfprVnicVnicBehPolicyAction,
       "cfprVnicVnicBehPolicyDescr": cfprVnicVnicBehPolicyDescr,
       "cfprVnicVnicBehPolicyIntId": cfprVnicVnicBehPolicyIntId,
       "cfprVnicVnicBehPolicyName": cfprVnicVnicBehPolicyName,
       "cfprVnicVnicBehPolicyNwTemplName": cfprVnicVnicBehPolicyNwTemplName,
       "cfprVnicVnicBehPolicyPolicyLevel": cfprVnicVnicBehPolicyPolicyLevel,
       "cfprVnicVnicBehPolicyPolicyOwner": cfprVnicVnicBehPolicyPolicyOwner,
       "cfprVnicVnicBehPolicyType": cfprVnicVnicBehPolicyType,
       "cfprVnicWwnnHistoryTable": cfprVnicWwnnHistoryTable,
       "cfprVnicWwnnHistoryEntry": cfprVnicWwnnHistoryEntry,
       "cfprVnicWwnnHistoryInstanceId": cfprVnicWwnnHistoryInstanceId,
       "cfprVnicWwnnHistoryDn": cfprVnicWwnnHistoryDn,
       "cfprVnicWwnnHistoryRn": cfprVnicWwnnHistoryRn,
       "cfprVnicWwnnHistoryOldwwnn": cfprVnicWwnnHistoryOldwwnn,
       "cfprVnicWwpnHistoryTable": cfprVnicWwpnHistoryTable,
       "cfprVnicWwpnHistoryEntry": cfprVnicWwpnHistoryEntry,
       "cfprVnicWwpnHistoryInstanceId": cfprVnicWwpnHistoryInstanceId,
       "cfprVnicWwpnHistoryDn": cfprVnicWwpnHistoryDn,
       "cfprVnicWwpnHistoryRn": cfprVnicWwpnHistoryRn,
       "cfprVnicWwpnHistoryOldaddr": cfprVnicWwpnHistoryOldaddr}
)
