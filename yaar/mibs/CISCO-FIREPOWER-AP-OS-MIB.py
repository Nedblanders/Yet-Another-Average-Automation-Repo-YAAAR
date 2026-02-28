# SNMP MIB module (CISCO-FIREPOWER-AP-OS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIREPOWER-AP-OS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:22:02 2026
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

(CfprApHostagAction,
 CfprApHostagAgentType,
 CfprApHostagEvent,
 CfprApOsBootingUpType,
 CfprApOsControllerBootMode,
 CfprApOsControllerFormatDisk,
 CfprApOsDeployState,
 CfprApOsInitState,
 CfprApOsOsMode,
 CfprApOsOsType,
 CfprApOsUpgradeReturnCode,
 CfprApOsUpgradeState) = mibBuilder.importSymbols(
    "CISCO-FIREPOWER-AP-TC-MIB",
    "CfprApHostagAction",
    "CfprApHostagAgentType",
    "CfprApHostagEvent",
    "CfprApOsBootingUpType",
    "CfprApOsControllerBootMode",
    "CfprApOsControllerFormatDisk",
    "CfprApOsDeployState",
    "CfprApOsInitState",
    "CfprApOsOsMode",
    "CfprApOsOsType",
    "CfprApOsUpgradeReturnCode",
    "CfprApOsUpgradeState")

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

cfprApOsObjects = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59)
)
if mibBuilder.loadTexts:
    cfprApOsObjects.setLastUpdated("202301250000Z")
if mibBuilder.loadTexts:
    cfprApOsObjects.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    cfprApOsObjects.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: firepower-mibs@cisco.com")
if mibBuilder.loadTexts:
    cfprApOsObjects.setDescription("MIB representation of the Cisco Firepower OS management information model package")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CfprApOsAgentTable_Object = MibTable
cfprApOsAgentTable = _CfprApOsAgentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1)
)
if mibBuilder.loadTexts:
    cfprApOsAgentTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentTable.setDescription("Cisco Firepower os:Agent managed object table")
_CfprApOsAgentEntry_Object = MibTableRow
cfprApOsAgentEntry = _CfprApOsAgentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1)
)
cfprApOsAgentEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OS-MIB", "cfprApOsAgentInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApOsAgentEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentEntry.setDescription("Entry for the cfprApOsAgentTable table.")
_CfprApOsAgentInstanceId_Type = CfprApManagedObjectId
_CfprApOsAgentInstanceId_Object = MibTableColumn
cfprApOsAgentInstanceId = _CfprApOsAgentInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 1),
    _CfprApOsAgentInstanceId_Type()
)
cfprApOsAgentInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApOsAgentInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApOsAgentDn_Type = CfprApManagedObjectDn
_CfprApOsAgentDn_Object = MibTableColumn
cfprApOsAgentDn = _CfprApOsAgentDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 2),
    _CfprApOsAgentDn_Type()
)
cfprApOsAgentDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentDn.setDescription("Cisco Firepower os:Agent:dn managed object property")
_CfprApOsAgentRn_Type = SnmpAdminString
_CfprApOsAgentRn_Object = MibTableColumn
cfprApOsAgentRn = _CfprApOsAgentRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 3),
    _CfprApOsAgentRn_Type()
)
cfprApOsAgentRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentRn.setDescription("Cisco Firepower os:Agent:rn managed object property")
_CfprApOsAgentLastCmd_Type = CfprApHostagAction
_CfprApOsAgentLastCmd_Object = MibTableColumn
cfprApOsAgentLastCmd = _CfprApOsAgentLastCmd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 4),
    _CfprApOsAgentLastCmd_Type()
)
cfprApOsAgentLastCmd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentLastCmd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentLastCmd.setDescription("Cisco Firepower os:Agent:lastCmd managed object property")
_CfprApOsAgentLastEvt_Type = CfprApHostagEvent
_CfprApOsAgentLastEvt_Object = MibTableColumn
cfprApOsAgentLastEvt = _CfprApOsAgentLastEvt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 5),
    _CfprApOsAgentLastEvt_Type()
)
cfprApOsAgentLastEvt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentLastEvt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentLastEvt.setDescription("Cisco Firepower os:Agent:lastEvt managed object property")
_CfprApOsAgentLastEvtTs_Type = DateAndTime
_CfprApOsAgentLastEvtTs_Object = MibTableColumn
cfprApOsAgentLastEvtTs = _CfprApOsAgentLastEvtTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 6),
    _CfprApOsAgentLastEvtTs_Type()
)
cfprApOsAgentLastEvtTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentLastEvtTs.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentLastEvtTs.setDescription("Cisco Firepower os:Agent:lastEvtTs managed object property")
_CfprApOsAgentPrevCmd_Type = CfprApHostagAction
_CfprApOsAgentPrevCmd_Object = MibTableColumn
cfprApOsAgentPrevCmd = _CfprApOsAgentPrevCmd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 7),
    _CfprApOsAgentPrevCmd_Type()
)
cfprApOsAgentPrevCmd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentPrevCmd.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentPrevCmd.setDescription("Cisco Firepower os:Agent:prevCmd managed object property")
_CfprApOsAgentPrevEvt_Type = CfprApHostagEvent
_CfprApOsAgentPrevEvt_Object = MibTableColumn
cfprApOsAgentPrevEvt = _CfprApOsAgentPrevEvt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 8),
    _CfprApOsAgentPrevEvt_Type()
)
cfprApOsAgentPrevEvt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentPrevEvt.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentPrevEvt.setDescription("Cisco Firepower os:Agent:prevEvt managed object property")
_CfprApOsAgentType_Type = CfprApHostagAgentType
_CfprApOsAgentType_Object = MibTableColumn
cfprApOsAgentType = _CfprApOsAgentType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 9),
    _CfprApOsAgentType_Type()
)
cfprApOsAgentType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentType.setDescription("Cisco Firepower os:Agent:type managed object property")
_CfprApOsAgentVendor_Type = SnmpAdminString
_CfprApOsAgentVendor_Object = MibTableColumn
cfprApOsAgentVendor = _CfprApOsAgentVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 10),
    _CfprApOsAgentVendor_Type()
)
cfprApOsAgentVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentVendor.setDescription("Cisco Firepower os:Agent:vendor managed object property")
_CfprApOsAgentVersion_Type = SnmpAdminString
_CfprApOsAgentVersion_Object = MibTableColumn
cfprApOsAgentVersion = _CfprApOsAgentVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 1, 1, 11),
    _CfprApOsAgentVersion_Type()
)
cfprApOsAgentVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsAgentVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsAgentVersion.setDescription("Cisco Firepower os:Agent:version managed object property")
_CfprApOsControllerTable_Object = MibTable
cfprApOsControllerTable = _CfprApOsControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2)
)
if mibBuilder.loadTexts:
    cfprApOsControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerTable.setDescription("Cisco Firepower os:Controller managed object table")
_CfprApOsControllerEntry_Object = MibTableRow
cfprApOsControllerEntry = _CfprApOsControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1)
)
cfprApOsControllerEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OS-MIB", "cfprApOsControllerInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApOsControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerEntry.setDescription("Entry for the cfprApOsControllerTable table.")
_CfprApOsControllerInstanceId_Type = CfprApManagedObjectId
_CfprApOsControllerInstanceId_Object = MibTableColumn
cfprApOsControllerInstanceId = _CfprApOsControllerInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 1),
    _CfprApOsControllerInstanceId_Type()
)
cfprApOsControllerInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApOsControllerInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApOsControllerDn_Type = CfprApManagedObjectDn
_CfprApOsControllerDn_Object = MibTableColumn
cfprApOsControllerDn = _CfprApOsControllerDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 2),
    _CfprApOsControllerDn_Type()
)
cfprApOsControllerDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerDn.setDescription("Cisco Firepower os:Controller:dn managed object property")
_CfprApOsControllerRn_Type = SnmpAdminString
_CfprApOsControllerRn_Object = MibTableColumn
cfprApOsControllerRn = _CfprApOsControllerRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 3),
    _CfprApOsControllerRn_Type()
)
cfprApOsControllerRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerRn.setDescription("Cisco Firepower os:Controller:rn managed object property")
_CfprApOsControllerBootMode_Type = CfprApOsControllerBootMode
_CfprApOsControllerBootMode_Object = MibTableColumn
cfprApOsControllerBootMode = _CfprApOsControllerBootMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 4),
    _CfprApOsControllerBootMode_Type()
)
cfprApOsControllerBootMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerBootMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerBootMode.setDescription("Cisco Firepower os:Controller:bootMode managed object property")
_CfprApOsControllerChassisId_Type = Gauge32
_CfprApOsControllerChassisId_Object = MibTableColumn
cfprApOsControllerChassisId = _CfprApOsControllerChassisId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 5),
    _CfprApOsControllerChassisId_Type()
)
cfprApOsControllerChassisId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerChassisId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerChassisId.setDescription("Cisco Firepower os:Controller:chassisId managed object property")
_CfprApOsControllerDeployState_Type = CfprApOsDeployState
_CfprApOsControllerDeployState_Object = MibTableColumn
cfprApOsControllerDeployState = _CfprApOsControllerDeployState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 6),
    _CfprApOsControllerDeployState_Type()
)
cfprApOsControllerDeployState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerDeployState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerDeployState.setDescription("Cisco Firepower os:Controller:deployState managed object property")
_CfprApOsControllerDmaSize_Type = SnmpAdminString
_CfprApOsControllerDmaSize_Object = MibTableColumn
cfprApOsControllerDmaSize = _CfprApOsControllerDmaSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 7),
    _CfprApOsControllerDmaSize_Type()
)
cfprApOsControllerDmaSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerDmaSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerDmaSize.setDescription("Cisco Firepower os:Controller:dmaSize managed object property")
_CfprApOsControllerEnableDeployOS_Type = TruthValue
_CfprApOsControllerEnableDeployOS_Object = MibTableColumn
cfprApOsControllerEnableDeployOS = _CfprApOsControllerEnableDeployOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 8),
    _CfprApOsControllerEnableDeployOS_Type()
)
cfprApOsControllerEnableDeployOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerEnableDeployOS.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerEnableDeployOS.setDescription("Cisco Firepower os:Controller:enableDeployOS managed object property")
_CfprApOsControllerFormatDisk_Type = CfprApOsControllerFormatDisk
_CfprApOsControllerFormatDisk_Object = MibTableColumn
cfprApOsControllerFormatDisk = _CfprApOsControllerFormatDisk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 9),
    _CfprApOsControllerFormatDisk_Type()
)
cfprApOsControllerFormatDisk.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerFormatDisk.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerFormatDisk.setDescription("Cisco Firepower os:Controller:formatDisk managed object property")
_CfprApOsControllerHeapSize_Type = SnmpAdminString
_CfprApOsControllerHeapSize_Object = MibTableColumn
cfprApOsControllerHeapSize = _CfprApOsControllerHeapSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 10),
    _CfprApOsControllerHeapSize_Type()
)
cfprApOsControllerHeapSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerHeapSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerHeapSize.setDescription("Cisco Firepower os:Controller:heapSize managed object property")
_CfprApOsControllerHostname_Type = SnmpAdminString
_CfprApOsControllerHostname_Object = MibTableColumn
cfprApOsControllerHostname = _CfprApOsControllerHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 11),
    _CfprApOsControllerHostname_Type()
)
cfprApOsControllerHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerHostname.setDescription("Cisco Firepower os:Controller:hostname managed object property")
_CfprApOsControllerHugePageSize_Type = SnmpAdminString
_CfprApOsControllerHugePageSize_Object = MibTableColumn
cfprApOsControllerHugePageSize = _CfprApOsControllerHugePageSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 12),
    _CfprApOsControllerHugePageSize_Type()
)
cfprApOsControllerHugePageSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerHugePageSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerHugePageSize.setDescription("Cisco Firepower os:Controller:hugePageSize managed object property")
_CfprApOsControllerImageName_Type = SnmpAdminString
_CfprApOsControllerImageName_Object = MibTableColumn
cfprApOsControllerImageName = _CfprApOsControllerImageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 13),
    _CfprApOsControllerImageName_Type()
)
cfprApOsControllerImageName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerImageName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerImageName.setDescription("Cisco Firepower os:Controller:imageName managed object property")
_CfprApOsControllerImageSize_Type = Gauge32
_CfprApOsControllerImageSize_Object = MibTableColumn
cfprApOsControllerImageSize = _CfprApOsControllerImageSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 14),
    _CfprApOsControllerImageSize_Type()
)
cfprApOsControllerImageSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerImageSize.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerImageSize.setDescription("Cisco Firepower os:Controller:imageSize managed object property")
_CfprApOsControllerInitState_Type = CfprApOsInitState
_CfprApOsControllerInitState_Object = MibTableColumn
cfprApOsControllerInitState = _CfprApOsControllerInitState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 15),
    _CfprApOsControllerInitState_Type()
)
cfprApOsControllerInitState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerInitState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerInitState.setDescription("Cisco Firepower os:Controller:initState managed object property")
_CfprApOsControllerMaxNumDeployFailureRecovery_Type = Gauge32
_CfprApOsControllerMaxNumDeployFailureRecovery_Object = MibTableColumn
cfprApOsControllerMaxNumDeployFailureRecovery = _CfprApOsControllerMaxNumDeployFailureRecovery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 16),
    _CfprApOsControllerMaxNumDeployFailureRecovery_Type()
)
cfprApOsControllerMaxNumDeployFailureRecovery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerMaxNumDeployFailureRecovery.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerMaxNumDeployFailureRecovery.setDescription("Cisco Firepower os:Controller:maxNumDeployFailureRecovery managed object property")
_CfprApOsControllerMaxNumberVersionMismatched_Type = Gauge32
_CfprApOsControllerMaxNumberVersionMismatched_Object = MibTableColumn
cfprApOsControllerMaxNumberVersionMismatched = _CfprApOsControllerMaxNumberVersionMismatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 17),
    _CfprApOsControllerMaxNumberVersionMismatched_Type()
)
cfprApOsControllerMaxNumberVersionMismatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerMaxNumberVersionMismatched.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerMaxNumberVersionMismatched.setDescription("Cisco Firepower os:Controller:maxNumberVersionMismatched managed object property")
_CfprApOsControllerModel_Type = SnmpAdminString
_CfprApOsControllerModel_Object = MibTableColumn
cfprApOsControllerModel = _CfprApOsControllerModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 18),
    _CfprApOsControllerModel_Type()
)
cfprApOsControllerModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerModel.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerModel.setDescription("Cisco Firepower os:Controller:model managed object property")
_CfprApOsControllerName_Type = SnmpAdminString
_CfprApOsControllerName_Object = MibTableColumn
cfprApOsControllerName = _CfprApOsControllerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 19),
    _CfprApOsControllerName_Type()
)
cfprApOsControllerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerName.setDescription("Cisco Firepower os:Controller:name managed object property")
_CfprApOsControllerNumDeployFailureRecovery_Type = Gauge32
_CfprApOsControllerNumDeployFailureRecovery_Object = MibTableColumn
cfprApOsControllerNumDeployFailureRecovery = _CfprApOsControllerNumDeployFailureRecovery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 20),
    _CfprApOsControllerNumDeployFailureRecovery_Type()
)
cfprApOsControllerNumDeployFailureRecovery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerNumDeployFailureRecovery.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerNumDeployFailureRecovery.setDescription("Cisco Firepower os:Controller:numDeployFailureRecovery managed object property")
_CfprApOsControllerNumHugePages_Type = SnmpAdminString
_CfprApOsControllerNumHugePages_Object = MibTableColumn
cfprApOsControllerNumHugePages = _CfprApOsControllerNumHugePages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 21),
    _CfprApOsControllerNumHugePages_Type()
)
cfprApOsControllerNumHugePages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerNumHugePages.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerNumHugePages.setDescription("Cisco Firepower os:Controller:numHugePages managed object property")
_CfprApOsControllerNumberVersionMismatched_Type = Gauge32
_CfprApOsControllerNumberVersionMismatched_Object = MibTableColumn
cfprApOsControllerNumberVersionMismatched = _CfprApOsControllerNumberVersionMismatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 22),
    _CfprApOsControllerNumberVersionMismatched_Type()
)
cfprApOsControllerNumberVersionMismatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerNumberVersionMismatched.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerNumberVersionMismatched.setDescription("Cisco Firepower os:Controller:numberVersionMismatched managed object property")
_CfprApOsControllerPnDn_Type = SnmpAdminString
_CfprApOsControllerPnDn_Object = MibTableColumn
cfprApOsControllerPnDn = _CfprApOsControllerPnDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 23),
    _CfprApOsControllerPnDn_Type()
)
cfprApOsControllerPnDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerPnDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerPnDn.setDescription("Cisco Firepower os:Controller:pnDn managed object property")
_CfprApOsControllerRevision_Type = SnmpAdminString
_CfprApOsControllerRevision_Object = MibTableColumn
cfprApOsControllerRevision = _CfprApOsControllerRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 24),
    _CfprApOsControllerRevision_Type()
)
cfprApOsControllerRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerRevision.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerRevision.setDescription("Cisco Firepower os:Controller:revision managed object property")
_CfprApOsControllerRommonBuildDate_Type = SnmpAdminString
_CfprApOsControllerRommonBuildDate_Object = MibTableColumn
cfprApOsControllerRommonBuildDate = _CfprApOsControllerRommonBuildDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 25),
    _CfprApOsControllerRommonBuildDate_Type()
)
cfprApOsControllerRommonBuildDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerRommonBuildDate.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerRommonBuildDate.setDescription("Cisco Firepower os:Controller:rommonBuildDate managed object property")
_CfprApOsControllerRommonVersion_Type = SnmpAdminString
_CfprApOsControllerRommonVersion_Object = MibTableColumn
cfprApOsControllerRommonVersion = _CfprApOsControllerRommonVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 26),
    _CfprApOsControllerRommonVersion_Type()
)
cfprApOsControllerRommonVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerRommonVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerRommonVersion.setDescription("Cisco Firepower os:Controller:rommonVersion managed object property")
_CfprApOsControllerSerial_Type = SnmpAdminString
_CfprApOsControllerSerial_Object = MibTableColumn
cfprApOsControllerSerial = _CfprApOsControllerSerial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 27),
    _CfprApOsControllerSerial_Type()
)
cfprApOsControllerSerial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerSerial.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerSerial.setDescription("Cisco Firepower os:Controller:serial managed object property")
_CfprApOsControllerServiceStatus_Type = CfprApOsBootingUpType
_CfprApOsControllerServiceStatus_Object = MibTableColumn
cfprApOsControllerServiceStatus = _CfprApOsControllerServiceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 28),
    _CfprApOsControllerServiceStatus_Type()
)
cfprApOsControllerServiceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerServiceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerServiceStatus.setDescription("Cisco Firepower os:Controller:serviceStatus managed object property")
_CfprApOsControllerSlotId_Type = Gauge32
_CfprApOsControllerSlotId_Object = MibTableColumn
cfprApOsControllerSlotId = _CfprApOsControllerSlotId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 29),
    _CfprApOsControllerSlotId_Type()
)
cfprApOsControllerSlotId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerSlotId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerSlotId.setDescription("Cisco Firepower os:Controller:slotId managed object property")
_CfprApOsControllerSsposMode_Type = CfprApOsOsMode
_CfprApOsControllerSsposMode_Object = MibTableColumn
cfprApOsControllerSsposMode = _CfprApOsControllerSsposMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 30),
    _CfprApOsControllerSsposMode_Type()
)
cfprApOsControllerSsposMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerSsposMode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerSsposMode.setDescription("Cisco Firepower os:Controller:ssposMode managed object property")
_CfprApOsControllerSupportTftpboot_Type = TruthValue
_CfprApOsControllerSupportTftpboot_Object = MibTableColumn
cfprApOsControllerSupportTftpboot = _CfprApOsControllerSupportTftpboot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 31),
    _CfprApOsControllerSupportTftpboot_Type()
)
cfprApOsControllerSupportTftpboot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerSupportTftpboot.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerSupportTftpboot.setDescription("Cisco Firepower os:Controller:supportTftpboot managed object property")
_CfprApOsControllerType_Type = CfprApOsOsType
_CfprApOsControllerType_Object = MibTableColumn
cfprApOsControllerType = _CfprApOsControllerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 32),
    _CfprApOsControllerType_Type()
)
cfprApOsControllerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerType.setDescription("Cisco Firepower os:Controller:type managed object property")
_CfprApOsControllerUpgradeState_Type = CfprApOsUpgradeState
_CfprApOsControllerUpgradeState_Object = MibTableColumn
cfprApOsControllerUpgradeState = _CfprApOsControllerUpgradeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 33),
    _CfprApOsControllerUpgradeState_Type()
)
cfprApOsControllerUpgradeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerUpgradeState.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerUpgradeState.setDescription("Cisco Firepower os:Controller:upgradeState managed object property")
_CfprApOsControllerVendor_Type = SnmpAdminString
_CfprApOsControllerVendor_Object = MibTableColumn
cfprApOsControllerVendor = _CfprApOsControllerVendor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 34),
    _CfprApOsControllerVendor_Type()
)
cfprApOsControllerVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerVendor.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerVendor.setDescription("Cisco Firepower os:Controller:vendor managed object property")
_CfprApOsControllerVersion_Type = SnmpAdminString
_CfprApOsControllerVersion_Object = MibTableColumn
cfprApOsControllerVersion = _CfprApOsControllerVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 2, 1, 35),
    _CfprApOsControllerVersion_Type()
)
cfprApOsControllerVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsControllerVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsControllerVersion.setDescription("Cisco Firepower os:Controller:version managed object property")
_CfprApOsInstanceTable_Object = MibTable
cfprApOsInstanceTable = _CfprApOsInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3)
)
if mibBuilder.loadTexts:
    cfprApOsInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceTable.setDescription("Cisco Firepower os:Instance managed object table")
_CfprApOsInstanceEntry_Object = MibTableRow
cfprApOsInstanceEntry = _CfprApOsInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1)
)
cfprApOsInstanceEntry.setIndexNames(
    (0, "CISCO-FIREPOWER-AP-OS-MIB", "cfprApOsInstanceInstanceId"),
)
if mibBuilder.loadTexts:
    cfprApOsInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceEntry.setDescription("Entry for the cfprApOsInstanceTable table.")
_CfprApOsInstanceInstanceId_Type = CfprApManagedObjectId
_CfprApOsInstanceInstanceId_Object = MibTableColumn
cfprApOsInstanceInstanceId = _CfprApOsInstanceInstanceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 1),
    _CfprApOsInstanceInstanceId_Type()
)
cfprApOsInstanceInstanceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfprApOsInstanceInstanceId.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceInstanceId.setDescription("Instance identifier of the managed object.")
_CfprApOsInstanceDn_Type = CfprApManagedObjectDn
_CfprApOsInstanceDn_Object = MibTableColumn
cfprApOsInstanceDn = _CfprApOsInstanceDn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 2),
    _CfprApOsInstanceDn_Type()
)
cfprApOsInstanceDn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceDn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceDn.setDescription("Cisco Firepower os:Instance:dn managed object property")
_CfprApOsInstanceRn_Type = SnmpAdminString
_CfprApOsInstanceRn_Object = MibTableColumn
cfprApOsInstanceRn = _CfprApOsInstanceRn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 3),
    _CfprApOsInstanceRn_Type()
)
cfprApOsInstanceRn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceRn.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceRn.setDescription("Cisco Firepower os:Instance:rn managed object property")
_CfprApOsInstanceHostname_Type = SnmpAdminString
_CfprApOsInstanceHostname_Object = MibTableColumn
cfprApOsInstanceHostname = _CfprApOsInstanceHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 4),
    _CfprApOsInstanceHostname_Type()
)
cfprApOsInstanceHostname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceHostname.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceHostname.setDescription("Cisco Firepower os:Instance:hostname managed object property")
_CfprApOsInstanceKernelName_Type = SnmpAdminString
_CfprApOsInstanceKernelName_Object = MibTableColumn
cfprApOsInstanceKernelName = _CfprApOsInstanceKernelName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 5),
    _CfprApOsInstanceKernelName_Type()
)
cfprApOsInstanceKernelName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceKernelName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceKernelName.setDescription("Cisco Firepower os:Instance:kernelName managed object property")
_CfprApOsInstanceKernelRelease_Type = SnmpAdminString
_CfprApOsInstanceKernelRelease_Object = MibTableColumn
cfprApOsInstanceKernelRelease = _CfprApOsInstanceKernelRelease_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 6),
    _CfprApOsInstanceKernelRelease_Type()
)
cfprApOsInstanceKernelRelease.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceKernelRelease.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceKernelRelease.setDescription("Cisco Firepower os:Instance:kernelRelease managed object property")
_CfprApOsInstanceKernelVersion_Type = SnmpAdminString
_CfprApOsInstanceKernelVersion_Object = MibTableColumn
cfprApOsInstanceKernelVersion = _CfprApOsInstanceKernelVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 7),
    _CfprApOsInstanceKernelVersion_Type()
)
cfprApOsInstanceKernelVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceKernelVersion.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceKernelVersion.setDescription("Cisco Firepower os:Instance:kernelVersion managed object property")
_CfprApOsInstanceName_Type = SnmpAdminString
_CfprApOsInstanceName_Object = MibTableColumn
cfprApOsInstanceName = _CfprApOsInstanceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 8),
    _CfprApOsInstanceName_Type()
)
cfprApOsInstanceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceName.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceName.setDescription("Cisco Firepower os:Instance:name managed object property")
_CfprApOsInstanceType_Type = CfprApOsOsType
_CfprApOsInstanceType_Object = MibTableColumn
cfprApOsInstanceType = _CfprApOsInstanceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 9),
    _CfprApOsInstanceType_Type()
)
cfprApOsInstanceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceType.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceType.setDescription("Cisco Firepower os:Instance:type managed object property")
_CfprApOsInstanceUpgradeProgress_Type = Gauge32
_CfprApOsInstanceUpgradeProgress_Object = MibTableColumn
cfprApOsInstanceUpgradeProgress = _CfprApOsInstanceUpgradeProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 10),
    _CfprApOsInstanceUpgradeProgress_Type()
)
cfprApOsInstanceUpgradeProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceUpgradeProgress.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceUpgradeProgress.setDescription("Cisco Firepower os:Instance:upgradeProgress managed object property")
_CfprApOsInstanceUpgradeReturnCode_Type = CfprApOsUpgradeReturnCode
_CfprApOsInstanceUpgradeReturnCode_Object = MibTableColumn
cfprApOsInstanceUpgradeReturnCode = _CfprApOsInstanceUpgradeReturnCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 826, 2, 1, 59, 3, 1, 11),
    _CfprApOsInstanceUpgradeReturnCode_Type()
)
cfprApOsInstanceUpgradeReturnCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfprApOsInstanceUpgradeReturnCode.setStatus("current")
if mibBuilder.loadTexts:
    cfprApOsInstanceUpgradeReturnCode.setDescription("Cisco Firepower os:Instance:upgradeReturnCode managed object property")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIREPOWER-AP-OS-MIB",
    **{"cfprApOsObjects": cfprApOsObjects,
       "cfprApOsAgentTable": cfprApOsAgentTable,
       "cfprApOsAgentEntry": cfprApOsAgentEntry,
       "cfprApOsAgentInstanceId": cfprApOsAgentInstanceId,
       "cfprApOsAgentDn": cfprApOsAgentDn,
       "cfprApOsAgentRn": cfprApOsAgentRn,
       "cfprApOsAgentLastCmd": cfprApOsAgentLastCmd,
       "cfprApOsAgentLastEvt": cfprApOsAgentLastEvt,
       "cfprApOsAgentLastEvtTs": cfprApOsAgentLastEvtTs,
       "cfprApOsAgentPrevCmd": cfprApOsAgentPrevCmd,
       "cfprApOsAgentPrevEvt": cfprApOsAgentPrevEvt,
       "cfprApOsAgentType": cfprApOsAgentType,
       "cfprApOsAgentVendor": cfprApOsAgentVendor,
       "cfprApOsAgentVersion": cfprApOsAgentVersion,
       "cfprApOsControllerTable": cfprApOsControllerTable,
       "cfprApOsControllerEntry": cfprApOsControllerEntry,
       "cfprApOsControllerInstanceId": cfprApOsControllerInstanceId,
       "cfprApOsControllerDn": cfprApOsControllerDn,
       "cfprApOsControllerRn": cfprApOsControllerRn,
       "cfprApOsControllerBootMode": cfprApOsControllerBootMode,
       "cfprApOsControllerChassisId": cfprApOsControllerChassisId,
       "cfprApOsControllerDeployState": cfprApOsControllerDeployState,
       "cfprApOsControllerDmaSize": cfprApOsControllerDmaSize,
       "cfprApOsControllerEnableDeployOS": cfprApOsControllerEnableDeployOS,
       "cfprApOsControllerFormatDisk": cfprApOsControllerFormatDisk,
       "cfprApOsControllerHeapSize": cfprApOsControllerHeapSize,
       "cfprApOsControllerHostname": cfprApOsControllerHostname,
       "cfprApOsControllerHugePageSize": cfprApOsControllerHugePageSize,
       "cfprApOsControllerImageName": cfprApOsControllerImageName,
       "cfprApOsControllerImageSize": cfprApOsControllerImageSize,
       "cfprApOsControllerInitState": cfprApOsControllerInitState,
       "cfprApOsControllerMaxNumDeployFailureRecovery": cfprApOsControllerMaxNumDeployFailureRecovery,
       "cfprApOsControllerMaxNumberVersionMismatched": cfprApOsControllerMaxNumberVersionMismatched,
       "cfprApOsControllerModel": cfprApOsControllerModel,
       "cfprApOsControllerName": cfprApOsControllerName,
       "cfprApOsControllerNumDeployFailureRecovery": cfprApOsControllerNumDeployFailureRecovery,
       "cfprApOsControllerNumHugePages": cfprApOsControllerNumHugePages,
       "cfprApOsControllerNumberVersionMismatched": cfprApOsControllerNumberVersionMismatched,
       "cfprApOsControllerPnDn": cfprApOsControllerPnDn,
       "cfprApOsControllerRevision": cfprApOsControllerRevision,
       "cfprApOsControllerRommonBuildDate": cfprApOsControllerRommonBuildDate,
       "cfprApOsControllerRommonVersion": cfprApOsControllerRommonVersion,
       "cfprApOsControllerSerial": cfprApOsControllerSerial,
       "cfprApOsControllerServiceStatus": cfprApOsControllerServiceStatus,
       "cfprApOsControllerSlotId": cfprApOsControllerSlotId,
       "cfprApOsControllerSsposMode": cfprApOsControllerSsposMode,
       "cfprApOsControllerSupportTftpboot": cfprApOsControllerSupportTftpboot,
       "cfprApOsControllerType": cfprApOsControllerType,
       "cfprApOsControllerUpgradeState": cfprApOsControllerUpgradeState,
       "cfprApOsControllerVendor": cfprApOsControllerVendor,
       "cfprApOsControllerVersion": cfprApOsControllerVersion,
       "cfprApOsInstanceTable": cfprApOsInstanceTable,
       "cfprApOsInstanceEntry": cfprApOsInstanceEntry,
       "cfprApOsInstanceInstanceId": cfprApOsInstanceInstanceId,
       "cfprApOsInstanceDn": cfprApOsInstanceDn,
       "cfprApOsInstanceRn": cfprApOsInstanceRn,
       "cfprApOsInstanceHostname": cfprApOsInstanceHostname,
       "cfprApOsInstanceKernelName": cfprApOsInstanceKernelName,
       "cfprApOsInstanceKernelRelease": cfprApOsInstanceKernelRelease,
       "cfprApOsInstanceKernelVersion": cfprApOsInstanceKernelVersion,
       "cfprApOsInstanceName": cfprApOsInstanceName,
       "cfprApOsInstanceType": cfprApOsInstanceType,
       "cfprApOsInstanceUpgradeProgress": cfprApOsInstanceUpgradeProgress,
       "cfprApOsInstanceUpgradeReturnCode": cfprApOsInstanceUpgradeReturnCode}
)
