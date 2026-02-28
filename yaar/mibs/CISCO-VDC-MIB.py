# SNMP MIB module (CISCO-VDC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VDC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:11:13 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(Cisco2KVlanList,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Cisco2KVlanList")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVdcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774)
)
if mibBuilder.loadTexts:
    ciscoVdcMIB.setRevisions(
        ("2016-11-03 00:00",
         "2016-01-19 00:00",
         "2013-09-24 00:00",
         "2013-07-02 00:00",
         "2013-06-08 00:00",
         "2011-05-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVdcMIB.setLastUpdated("201611030000Z")
if mibBuilder.loadTexts:
    ciscoVdcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVdcMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-nexus7000@cisco.com")
if mibBuilder.loadTexts:
    ciscoVdcMIB.setDescription("This MIB module defines the objects that describes virtual devices. VDCs are a feature of Nexus series switches from Cisco Systems that allow users to create virtual switches and partition the physical hardware across said virtual switches. This is commonly used to provide management separation without the extra overhead of additional physical hardware. Glossary of the terms used in this MIB: VDC - Virtual Device Context HA - High Availability")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoVdcHaPolicy(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("reload", 0),
          ("restart", 1),
          ("bringDown", 2),
          ("switchOver", 3))
    )

    if mibBuilder.loadTexts:
        description = "The High Availability policy for VDC. reload - reload the supervisor module restart - take down the VDC and recreate it using the startup configuration bringDown - put the VDC in failed state. To recover from failed state, the physical device must be reloaded switchOver - initiate a supervisor module switchover"


class CiscoVdcPercentOrMinusOne(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of a percent value. A value of -1 means that the percentage is not available."


# MIB Managed Objects in the order of their OIDs

_CiscoVdcMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVdcMIBNotifs = _CiscoVdcMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 0)
)
_CiscoVdcMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVdcMIBObjects = _CiscoVdcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1)
)
_CiscoVdcTable_Object = MibTable
ciscoVdcTable = _CiscoVdcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoVdcTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcTable.setDescription("This table contains entries representing a VDC instance. There will be an entry for each VDC instance created in the system.")
_CiscoVdcEntry_Object = MibTableRow
ciscoVdcEntry = _CiscoVdcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1)
)
ciscoVdcEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcId"),
)
if mibBuilder.loadTexts:
    ciscoVdcEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcEntry.setDescription("An entry representing the information pertaining to a virtual device instance. A peer SNMP entity may create a virtual device instance by setting an instance of ciscoVdcRowStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may perform actions resulting in the creation of a virtual device instance. In these cases, the system must automatically create a row in the ciscoVdcTable. A peer SNMP entity may destroy a virtual device instance by setting the corresponding instance of ciscoVdcRowStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may perform actions resulting in the destruction of a virtual device instance. In these cases, the system must automatically destroy the corresponding row in the ciscoVdcTable.")


class _CiscoVdcId_Type(Unsigned32):
    """Custom type ciscoVdcId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_CiscoVdcId_Type.__name__ = "Unsigned32"
_CiscoVdcId_Object = MibTableColumn
ciscoVdcId = _CiscoVdcId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 1),
    _CiscoVdcId_Type()
)
ciscoVdcId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoVdcId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcId.setDescription("This object indicates an arbitrary integer-value that uniquely identifies a virtual device instance.")


class _CiscoVdcName_Type(SnmpAdminString):
    """Custom type ciscoVdcName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CiscoVdcName_Type.__name__ = "SnmpAdminString"
_CiscoVdcName_Object = MibTableColumn
ciscoVdcName = _CiscoVdcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 2),
    _CiscoVdcName_Type()
)
ciscoVdcName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcName.setDescription("The human-readable name of the VDC instance. This name uniquely identifies the VDC instance in the system.")


class _CiscoVdcState_Type(Integer32):
    """Custom type ciscoVdcState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("suspended", 2),
          ("nonconfigured", 3),
          ("configured", 4),
          ("creating", 5),
          ("deleting", 6),
          ("failed", 7),
          ("pending", 8),
          ("updating", 9),
          ("restarting", 10),
          ("suspending", 11),
          ("resuming", 12),
          ("failing", 13))
    )


_CiscoVdcState_Type.__name__ = "Integer32"
_CiscoVdcState_Object = MibTableColumn
ciscoVdcState = _CiscoVdcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 3),
    _CiscoVdcState_Type()
)
ciscoVdcState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcState.setDescription("This object indicates the current operational state of the virtual device.")


class _CiscoVdcFcoeCapable_Type(Integer32):
    """Custom type ciscoVdcFcoeCapable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disallowed", 1),
          ("allowed", 2),
          ("installed", 3))
    )


_CiscoVdcFcoeCapable_Type.__name__ = "Integer32"
_CiscoVdcFcoeCapable_Object = MibTableColumn
ciscoVdcFcoeCapable = _CiscoVdcFcoeCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 4),
    _CiscoVdcFcoeCapable_Type()
)
ciscoVdcFcoeCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcFcoeCapable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFcoeCapable.setDescription("This object indicates the FCoE capabilities of the virtual device.")
_CiscoVdcMac_Type = MacAddress
_CiscoVdcMac_Object = MibTableColumn
ciscoVdcMac = _CiscoVdcMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 5),
    _CiscoVdcMac_Type()
)
ciscoVdcMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcMac.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcMac.setDescription("This object indicates the router MAC address of the virtual device.")
_CiscoVdcSwitchId_Type = MacAddress
_CiscoVdcSwitchId_Object = MibTableColumn
ciscoVdcSwitchId = _CiscoVdcSwitchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 6),
    _CiscoVdcSwitchId_Type()
)
ciscoVdcSwitchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcSwitchId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSwitchId.setDescription("This object indicates the MAC address of the device where the virtual device instance is created.")
_CiscoVdcRowStatus_Type = RowStatus
_CiscoVdcRowStatus_Object = MibTableColumn
ciscoVdcRowStatus = _CiscoVdcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 7),
    _CiscoVdcRowStatus_Type()
)
ciscoVdcRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcRowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table. In particular, a newly created row cannot be made active until the ciscoVdcName value is set. ciscoVdcName may not be modified while the value of this object is active(1). An attempt to set ciscoVdcName while the value of RowStatus is active(1) will result in an inconsistentValue error. Agent may delete any virtual device which has ciscoVdcState of active(1) and ciscoVdcRowStatus of Active.")
_CiscoVdcStorageType_Type = StorageType
_CiscoVdcStorageType_Object = MibTableColumn
ciscoVdcStorageType = _CiscoVdcStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 1, 1, 8),
    _CiscoVdcStorageType_Type()
)
ciscoVdcStorageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcStorageType.setDescription("This object specifies the storage type for this conceptual row. The following columnar objects are allowed to be writable when the storageType of this conceptual row is permanent(4): none")
_CiscoVdcGlobal_ObjectIdentity = ObjectIdentity
ciscoVdcGlobal = _CiscoVdcGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 2)
)
_CiscoVdcMaxNumberVdcAllowed_Type = Integer32
_CiscoVdcMaxNumberVdcAllowed_Object = MibScalar
ciscoVdcMaxNumberVdcAllowed = _CiscoVdcMaxNumberVdcAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 2, 1),
    _CiscoVdcMaxNumberVdcAllowed_Type()
)
ciscoVdcMaxNumberVdcAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcMaxNumberVdcAllowed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcMaxNumberVdcAllowed.setDescription("This object indicates the maximum number of VDC instances that can be created in the device.")
_CiscoVdcCombinedHostnameEnabled_Type = TruthValue
_CiscoVdcCombinedHostnameEnabled_Object = MibScalar
ciscoVdcCombinedHostnameEnabled = _CiscoVdcCombinedHostnameEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 2, 2),
    _CiscoVdcCombinedHostnameEnabled_Type()
)
ciscoVdcCombinedHostnameEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcCombinedHostnameEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcCombinedHostnameEnabled.setDescription("This object specifies whether the combined hostname functionality is enabled or not. When the combined hostname functionality is enabled, the hostname of non-default VDCs will be <default VDC name>-<nondefault VDC name>.")
_CiscoVdcExt_ObjectIdentity = ObjectIdentity
ciscoVdcExt = _CiscoVdcExt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3)
)
_CiscoVdcExtTable_Object = MibTable
ciscoVdcExtTable = _CiscoVdcExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoVdcExtTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcExtTable.setDescription("This table contains additional information of a VDC instance. There will be an entry for each VDC instance created in the system.")
_CiscoVdcExtEntry_Object = MibTableRow
ciscoVdcExtEntry = _CiscoVdcExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1)
)
ciscoVdcExtEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcId"),
)
if mibBuilder.loadTexts:
    ciscoVdcExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcExtEntry.setDescription("Each row contains additional information of a VDC instance.")


class _CiscoVdcSingleSupHaPolicy_Type(CiscoVdcHaPolicy):
    """Custom type ciscoVdcSingleSupHaPolicy based on CiscoVdcHaPolicy"""
    defaultValue = 1


_CiscoVdcSingleSupHaPolicy_Type.__name__ = "CiscoVdcHaPolicy"
_CiscoVdcSingleSupHaPolicy_Object = MibTableColumn
ciscoVdcSingleSupHaPolicy = _CiscoVdcSingleSupHaPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 1),
    _CiscoVdcSingleSupHaPolicy_Type()
)
ciscoVdcSingleSupHaPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcSingleSupHaPolicy.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSingleSupHaPolicy.setDescription("This object specifies the High Availability policy of a particular VDC when there is only one supervisor on the device.")


class _CiscoVdcDualSupHaPolicy_Type(CiscoVdcHaPolicy):
    """Custom type ciscoVdcDualSupHaPolicy based on CiscoVdcHaPolicy"""
    defaultValue = 3


_CiscoVdcDualSupHaPolicy_Type.__name__ = "CiscoVdcHaPolicy"
_CiscoVdcDualSupHaPolicy_Object = MibTableColumn
ciscoVdcDualSupHaPolicy = _CiscoVdcDualSupHaPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 2),
    _CiscoVdcDualSupHaPolicy_Type()
)
ciscoVdcDualSupHaPolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcDualSupHaPolicy.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcDualSupHaPolicy.setDescription("This object specifies the High Availability policy of a particular VDC when both the active supervisor and standby supervisor are present on the device.")
_CiscoVdcBootOrder_Type = Unsigned32
_CiscoVdcBootOrder_Object = MibTableColumn
ciscoVdcBootOrder = _CiscoVdcBootOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 3),
    _CiscoVdcBootOrder_Type()
)
ciscoVdcBootOrder.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcBootOrder.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcBootOrder.setDescription("This object specifies the boot order value for this particular VDC. The VDCs with the lowest boot order will boot first.")
_CiscoVdcTimeCreated_Type = DateAndTime
_CiscoVdcTimeCreated_Object = MibTableColumn
ciscoVdcTimeCreated = _CiscoVdcTimeCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 4),
    _CiscoVdcTimeCreated_Type()
)
ciscoVdcTimeCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcTimeCreated.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcTimeCreated.setDescription("This object indicates the time at which a particular VDC was created.")
_CiscoVdcReloadCount_Type = Gauge32
_CiscoVdcReloadCount_Object = MibTableColumn
ciscoVdcReloadCount = _CiscoVdcReloadCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 5),
    _CiscoVdcReloadCount_Type()
)
ciscoVdcReloadCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcReloadCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcReloadCount.setDescription("This object indicates the number of times a particular VDC has been reloaded.")
_CiscoVdcRestartCount_Type = Gauge32
_CiscoVdcRestartCount_Object = MibTableColumn
ciscoVdcRestartCount = _CiscoVdcRestartCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 6),
    _CiscoVdcRestartCount_Type()
)
ciscoVdcRestartCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcRestartCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcRestartCount.setDescription("This object indicates the number of times a VDC identified by ciscoVdcId has been restarted.")
_CiscoVdcRestartTime_Type = DateAndTime
_CiscoVdcRestartTime_Object = MibTableColumn
ciscoVdcRestartTime = _CiscoVdcRestartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 7),
    _CiscoVdcRestartTime_Type()
)
ciscoVdcRestartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcRestartTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcRestartTime.setDescription("This object indicates the most recent restart time of the VDC instance. This object contains value 0x0000010100000000 when the corresponding instance value of ciscoVdcRestartCount is '0'.")
_CiscoVdcRestartReason_Type = SnmpAdminString
_CiscoVdcRestartReason_Object = MibTableColumn
ciscoVdcRestartReason = _CiscoVdcRestartReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 8),
    _CiscoVdcRestartReason_Type()
)
ciscoVdcRestartReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcRestartReason.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcRestartReason.setDescription("This object indicates the reason of the most recent restart of the VDC.")


class _CiscoVdcType_Type(Integer32):
    """Custom type ciscoVdcType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("admin", 1),
          ("ethernet", 2),
          ("storage", 3))
    )


_CiscoVdcType_Type.__name__ = "Integer32"
_CiscoVdcType_Object = MibTableColumn
ciscoVdcType = _CiscoVdcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 9),
    _CiscoVdcType_Type()
)
ciscoVdcType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcType.setDescription("This object specifies the type of the VDC.")


class _CiscoVdcAdminStatus_Type(Integer32):
    """Custom type ciscoVdcAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("suspended", 2))
    )


_CiscoVdcAdminStatus_Type.__name__ = "Integer32"
_CiscoVdcAdminStatus_Object = MibTableColumn
ciscoVdcAdminStatus = _CiscoVdcAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 10),
    _CiscoVdcAdminStatus_Type()
)
ciscoVdcAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcAdminStatus.setDescription("This object indicates the administrative status of the VDC. active -- the VDC will be put into active state. suspended -- the VDC will be put into paused state. When the suspended VDC is bening resumed, it will come up with its startup configuration.")


class _CiscoVdcFromUnallocatedIntf_Type(Integer32):
    """Custom type ciscoVdcFromUnallocatedIntf based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noOp", 1),
          ("allocate", 2))
    )


_CiscoVdcFromUnallocatedIntf_Type.__name__ = "Integer32"
_CiscoVdcFromUnallocatedIntf_Object = MibTableColumn
ciscoVdcFromUnallocatedIntf = _CiscoVdcFromUnallocatedIntf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 11),
    _CiscoVdcFromUnallocatedIntf_Type()
)
ciscoVdcFromUnallocatedIntf.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcFromUnallocatedIntf.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFromUnallocatedIntf.setDescription("This object specifies the way that interfaces are allocated from the unallocated interface pool. When the value of this object is set to 'allocate', interfaces in the unallocated interface pool will be allocated to a particular VDC on a best-efforts basis. This object always has the value 'noOp' when read.")


class _CiscoVdcFeatureSetList_Type(Bits):
    """Custom type ciscoVdcFeatureSetList based on Bits"""
    namedValues = NamedValues(
        *(("fcoe", 0),
          ("fabricPath", 1),
          ("fex", 2),
          ("mpls", 3),
          ("ethernet", 4),
          ("virtualization", 5),
          ("fabric", 6),
          ("fcoeNpv", 7))
    )

_CiscoVdcFeatureSetList_Type.__name__ = "Bits"
_CiscoVdcFeatureSetList_Object = MibTableColumn
ciscoVdcFeatureSetList = _CiscoVdcFeatureSetList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 12),
    _CiscoVdcFeatureSetList_Type()
)
ciscoVdcFeatureSetList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcFeatureSetList.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFeatureSetList.setDescription("This object specifies whether a specified feature set is enabled for a VDC. If a bit corresponding to a feature set is set to 1, then the specified feature set is enabled. fcoe -- fiber channel over ethernet feature set. fabricPath -- fabric path feature set. fex -- fabric extender feature set. mpls -- multiprotocol label switching feature set. ethernet -- ethernet feature set. virtualization -- virtual machine feature set. fabric -- fabric feature set. fcoeNpv -- fcoe Edge N-Port virtualizer feature set.")
_CiscoVdcResourceTemplate_Type = SnmpAdminString
_CiscoVdcResourceTemplate_Object = MibTableColumn
ciscoVdcResourceTemplate = _CiscoVdcResourceTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 13),
    _CiscoVdcResourceTemplate_Type()
)
ciscoVdcResourceTemplate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcResourceTemplate.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResourceTemplate.setDescription("This object specifies the name of the resource template of the VDC.")


class _CiscoVdcModuleCapList_Type(Bits):
    """Custom type ciscoVdcModuleCapList based on Bits"""
    namedValues = NamedValues(
        *(("m1", 0),
          ("f1", 1),
          ("m1xl", 2),
          ("f2", 3),
          ("m2xl", 4),
          ("fc", 5),
          ("f2e", 6),
          ("f3", 7),
          ("m3", 8))
    )

_CiscoVdcModuleCapList_Type.__name__ = "Bits"
_CiscoVdcModuleCapList_Object = MibTableColumn
ciscoVdcModuleCapList = _CiscoVdcModuleCapList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 14),
    _CiscoVdcModuleCapList_Type()
)
ciscoVdcModuleCapList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcModuleCapList.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcModuleCapList.setDescription("This object specifies type of modules which are allowed in this VDC. If a bit corresponding to a module type is set to 1, then the specified module type is allowed in the VDC. m1 -- M1 series modules. f1 -- F1 series modules. m1xl -- M1XL series modules. f2 -- F2 series modules. m2xl -- M2XL series modules fc -- Fiber Channel modules f2e -- F2E series modules f3 -- F3 series modules. m3 -- M3 series modules.")


class _CiscoVdcCpuPriority_Type(Integer32):
    """Custom type ciscoVdcCpuPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CiscoVdcCpuPriority_Type.__name__ = "Integer32"
_CiscoVdcCpuPriority_Object = MibTableColumn
ciscoVdcCpuPriority = _CiscoVdcCpuPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 15),
    _CiscoVdcCpuPriority_Type()
)
ciscoVdcCpuPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcCpuPriority.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcCpuPriority.setDescription("This object specifies the CPU priority/share for a particular VDC. A value of -1 means this information is not available.")
_CiscoVdcCpuSharePercent_Type = CiscoVdcPercentOrMinusOne
_CiscoVdcCpuSharePercent_Object = MibTableColumn
ciscoVdcCpuSharePercent = _CiscoVdcCpuSharePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 3, 1, 1, 16),
    _CiscoVdcCpuSharePercent_Type()
)
ciscoVdcCpuSharePercent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcCpuSharePercent.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcCpuSharePercent.setDescription("This object indicates the CPU share percentage for a particular VDC.")
_CiscoVdcResource_ObjectIdentity = ObjectIdentity
ciscoVdcResource = _CiscoVdcResource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4)
)
_CiscoVdcGlobalResUsageTable_Object = MibTable
ciscoVdcGlobalResUsageTable = _CiscoVdcGlobalResUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsageTable.setDescription("This table contains information regarding global resource usage and utilization on the device.")
_CiscoVdcGlobalResUsageEntry_Object = MibTableRow
ciscoVdcGlobalResUsageEntry = _CiscoVdcGlobalResUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1)
)
ciscoVdcGlobalResUsageEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcGlobalResID"),
)
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsageEntry.setDescription("Each row contains information regarding global usage and utilization for a particular resource.")
_CiscoVdcGlobalResID_Type = Unsigned32
_CiscoVdcGlobalResID_Object = MibTableColumn
ciscoVdcGlobalResID = _CiscoVdcGlobalResID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1, 1),
    _CiscoVdcGlobalResID_Type()
)
ciscoVdcGlobalResID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResID.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResID.setDescription("A unique value, greater than zero, that uniquely identifies a type of resource.")
_CiscoVdcGlobalResName_Type = SnmpAdminString
_CiscoVdcGlobalResName_Object = MibTableColumn
ciscoVdcGlobalResName = _CiscoVdcGlobalResName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1, 2),
    _CiscoVdcGlobalResName_Type()
)
ciscoVdcGlobalResName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResName.setDescription("This object indicates the name of the resource on the device.")
_CiscoVdcGlobalResUsed_Type = Unsigned32
_CiscoVdcGlobalResUsed_Object = MibTableColumn
ciscoVdcGlobalResUsed = _CiscoVdcGlobalResUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1, 3),
    _CiscoVdcGlobalResUsed_Type()
)
ciscoVdcGlobalResUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsed.setDescription("This object indicates the number of instances of a particular resource that are currently in use.")
_CiscoVdcGlobalResUnused_Type = Unsigned32
_CiscoVdcGlobalResUnused_Object = MibTableColumn
ciscoVdcGlobalResUnused = _CiscoVdcGlobalResUnused_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1, 4),
    _CiscoVdcGlobalResUnused_Type()
)
ciscoVdcGlobalResUnused.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUnused.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUnused.setDescription("This object indicates the number of instances of a particular resource that are reserved, and currently not in use.")
_CiscoVdcGlobalResFree_Type = Unsigned32
_CiscoVdcGlobalResFree_Object = MibTableColumn
ciscoVdcGlobalResFree = _CiscoVdcGlobalResFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1, 5),
    _CiscoVdcGlobalResFree_Type()
)
ciscoVdcGlobalResFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResFree.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResFree.setDescription("This object indicates the number of instances of a particular resource that still remain to be used.")
_CiscoVdcGlobalResAvail_Type = Unsigned32
_CiscoVdcGlobalResAvail_Object = MibTableColumn
ciscoVdcGlobalResAvail = _CiscoVdcGlobalResAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1, 6),
    _CiscoVdcGlobalResAvail_Type()
)
ciscoVdcGlobalResAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResAvail.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResAvail.setDescription("This object indicates the number of instances of a particular resource that are available to be allocated.")
_CiscoVdcGlobalResTotal_Type = Unsigned32
_CiscoVdcGlobalResTotal_Object = MibTableColumn
ciscoVdcGlobalResTotal = _CiscoVdcGlobalResTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 1, 1, 7),
    _CiscoVdcGlobalResTotal_Type()
)
ciscoVdcGlobalResTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResTotal.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResTotal.setDescription("This object indicates the total number of a particular resource.")
_CiscoVdcResUsageTable_Object = MibTable
ciscoVdcResUsageTable = _CiscoVdcResUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2)
)
if mibBuilder.loadTexts:
    ciscoVdcResUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResUsageTable.setDescription("This table contains information regarding resource usage and utilization for a particular VDC.")
_CiscoVdcResUsageEntry_Object = MibTableRow
ciscoVdcResUsageEntry = _CiscoVdcResUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2, 1)
)
ciscoVdcResUsageEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcId"),
    (0, "CISCO-VDC-MIB", "ciscoVdcResID"),
)
if mibBuilder.loadTexts:
    ciscoVdcResUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResUsageEntry.setDescription("Each row contains information regarding the usage and utilization of a particular resource for a particular VDC.")
_CiscoVdcResID_Type = Unsigned32
_CiscoVdcResID_Object = MibTableColumn
ciscoVdcResID = _CiscoVdcResID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2, 1, 1),
    _CiscoVdcResID_Type()
)
ciscoVdcResID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoVdcResID.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResID.setDescription("A unique value, greater than zero, that uniquely identifies a type of resource.")
_CiscoVdcResMin_Type = Unsigned32
_CiscoVdcResMin_Object = MibTableColumn
ciscoVdcResMin = _CiscoVdcResMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2, 1, 2),
    _CiscoVdcResMin_Type()
)
ciscoVdcResMin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcResMin.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResMin.setDescription("This object specifies the minimum number of instances of a particular resource that needs to be allocated to a particular VDC.")
_CiscoVdcResMax_Type = Unsigned32
_CiscoVdcResMax_Object = MibTableColumn
ciscoVdcResMax = _CiscoVdcResMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2, 1, 3),
    _CiscoVdcResMax_Type()
)
ciscoVdcResMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcResMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResMax.setDescription("This object specifies the maximum number of instances of a particular resource that allow to be allocated to a particular VDC.")
_CiscoVdcResUsed_Type = Unsigned32
_CiscoVdcResUsed_Object = MibTableColumn
ciscoVdcResUsed = _CiscoVdcResUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2, 1, 4),
    _CiscoVdcResUsed_Type()
)
ciscoVdcResUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcResUsed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResUsed.setDescription("This object indicates the number of instances of a particular resource that are currently in use for a particular VDC.")
_CiscoVdcResUnused_Type = Unsigned32
_CiscoVdcResUnused_Object = MibTableColumn
ciscoVdcResUnused = _CiscoVdcResUnused_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2, 1, 5),
    _CiscoVdcResUnused_Type()
)
ciscoVdcResUnused.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcResUnused.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResUnused.setDescription("This object indicates the number of instances of a particular resource that are reserved, and currently not in use for a particular VDC.")
_CiscoVdcResAvail_Type = Unsigned32
_CiscoVdcResAvail_Object = MibTableColumn
ciscoVdcResAvail = _CiscoVdcResAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 2, 1, 6),
    _CiscoVdcResAvail_Type()
)
ciscoVdcResAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoVdcResAvail.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResAvail.setDescription("This object indicates the number of instances of a particular resource that are available to be allocated for a particular VDC.")
_CiscoVdcResTemplateTable_Object = MibTable
ciscoVdcResTemplateTable = _CiscoVdcResTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3)
)
if mibBuilder.loadTexts:
    ciscoVdcResTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateTable.setDescription("This table contains information regarding the resource allocation for VDC resource template.")
_CiscoVdcResTemplateEntry_Object = MibTableRow
ciscoVdcResTemplateEntry = _CiscoVdcResTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3, 1)
)
ciscoVdcResTemplateEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcResTemplateName"),
    (0, "CISCO-VDC-MIB", "ciscoVdcResTemplateResID"),
)
if mibBuilder.loadTexts:
    ciscoVdcResTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateEntry.setDescription("Each row contains information regarding the allocation of a particluar resource for a particular VDC resource template.")
_CiscoVdcResTemplateName_Type = SnmpAdminString
_CiscoVdcResTemplateName_Object = MibTableColumn
ciscoVdcResTemplateName = _CiscoVdcResTemplateName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3, 1, 1),
    _CiscoVdcResTemplateName_Type()
)
ciscoVdcResTemplateName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateName.setDescription("This object indicates the name of the resource template.")
_CiscoVdcResTemplateResID_Type = Unsigned32
_CiscoVdcResTemplateResID_Object = MibTableColumn
ciscoVdcResTemplateResID = _CiscoVdcResTemplateResID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3, 1, 2),
    _CiscoVdcResTemplateResID_Type()
)
ciscoVdcResTemplateResID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateResID.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateResID.setDescription("A unique value, greater than zero, that can identify a type of resource.")
_CiscoVdcResTemplateMin_Type = Unsigned32
_CiscoVdcResTemplateMin_Object = MibTableColumn
ciscoVdcResTemplateMin = _CiscoVdcResTemplateMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3, 1, 3),
    _CiscoVdcResTemplateMin_Type()
)
ciscoVdcResTemplateMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateMin.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateMin.setDescription("This object specified the minimum number of instances of a particular resource that are allocated to this VDC template.")
_CiscoVdcResTemplateMax_Type = Unsigned32
_CiscoVdcResTemplateMax_Object = MibTableColumn
ciscoVdcResTemplateMax = _CiscoVdcResTemplateMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3, 1, 4),
    _CiscoVdcResTemplateMax_Type()
)
ciscoVdcResTemplateMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateMax.setDescription("This object specifies the maximum number of instances of a particular resource that are allocated to this VDC template.")


class _CiscoVdcResTemplateStorageType_Type(StorageType):
    """Custom type ciscoVdcResTemplateStorageType based on StorageType"""
    defaultValue = 2


_CiscoVdcResTemplateStorageType_Type.__name__ = "StorageType"
_CiscoVdcResTemplateStorageType_Object = MibTableColumn
ciscoVdcResTemplateStorageType = _CiscoVdcResTemplateStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3, 1, 5),
    _CiscoVdcResTemplateStorageType_Type()
)
ciscoVdcResTemplateStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateStorageType.setDescription("This object specifies the storage type of a conceptual row in this table.")
_CiscoVdcResTemplateStatus_Type = RowStatus
_CiscoVdcResTemplateStatus_Object = MibTableColumn
ciscoVdcResTemplateStatus = _CiscoVdcResTemplateStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 4, 3, 1, 6),
    _CiscoVdcResTemplateStatus_Type()
)
ciscoVdcResTemplateStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateStatus.setDescription("This object specifies the status of a conceptual row in this table.All writable objects in this row may be modified at any time.")
_CiscoVdcInterface_ObjectIdentity = ObjectIdentity
ciscoVdcInterface = _CiscoVdcInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5)
)
_CiscoVdcIfMembershipTable_Object = MibTable
ciscoVdcIfMembershipTable = _CiscoVdcIfMembershipTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipTable.setDescription("This table contains information about VDC interface membership.")
_CiscoVdcIfMembershipEntry_Object = MibTableRow
ciscoVdcIfMembershipEntry = _CiscoVdcIfMembershipEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 1, 1)
)
ciscoVdcIfMembershipEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcId"),
    (0, "CISCO-VDC-MIB", "ciscoVdcIfMembershipifIndex"),
)
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipEntry.setDescription("A conceptual row containing information about VDC interface membership.")
_CiscoVdcIfMembershipifIndex_Type = InterfaceIndex
_CiscoVdcIfMembershipifIndex_Object = MibTableColumn
ciscoVdcIfMembershipifIndex = _CiscoVdcIfMembershipifIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 1, 1, 1),
    _CiscoVdcIfMembershipifIndex_Type()
)
ciscoVdcIfMembershipifIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipifIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipifIndex.setDescription("ifIndex of the interface membership of this VDC.")


class _CiscoVdcIfMembershipStorageType_Type(StorageType):
    """Custom type ciscoVdcIfMembershipStorageType based on StorageType"""
    defaultValue = 2


_CiscoVdcIfMembershipStorageType_Type.__name__ = "StorageType"
_CiscoVdcIfMembershipStorageType_Object = MibTableColumn
ciscoVdcIfMembershipStorageType = _CiscoVdcIfMembershipStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 1, 1, 2),
    _CiscoVdcIfMembershipStorageType_Type()
)
ciscoVdcIfMembershipStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipStorageType.setDescription("This object specifies the storage type of a conceptual row in this table.")
_CiscoVdcIfMembershipStatus_Type = RowStatus
_CiscoVdcIfMembershipStatus_Object = MibTableColumn
ciscoVdcIfMembershipStatus = _CiscoVdcIfMembershipStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 1, 1, 3),
    _CiscoVdcIfMembershipStatus_Type()
)
ciscoVdcIfMembershipStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipStatus.setDescription("This object specifies the row status of a conceptual row in this table.")
_CiscoVdcFCoEVlansTable_Object = MibTable
ciscoVdcFCoEVlansTable = _CiscoVdcFCoEVlansTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 2)
)
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansTable.setDescription("This table contains information regarding allocation of VLANs that can be used for FCoE.")
_CiscoVdcFCoEVlansEntry_Object = MibTableRow
ciscoVdcFCoEVlansEntry = _CiscoVdcFCoEVlansEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 2, 1)
)
ciscoVdcFCoEVlansEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcId"),
)
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansEntry.setDescription("A conceptual row containing information regarding allocation of VLANs that can be used for FCoE.")
_CiscoVdcFCoEVlansFirst2K_Type = Cisco2KVlanList
_CiscoVdcFCoEVlansFirst2K_Object = MibTableColumn
ciscoVdcFCoEVlansFirst2K = _CiscoVdcFCoEVlansFirst2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 2, 1, 1),
    _CiscoVdcFCoEVlansFirst2K_Type()
)
ciscoVdcFCoEVlansFirst2K.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansFirst2K.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansFirst2K.setDescription("A string of octets containing one bit per VLAN for VLANs 0 to 2047 that are reserved for FCoE. If the bit corresponding to a VLAN is set to '1', then the VLAN is reserved for FCoE. If the bit is set to '0', then the VLAN is not reserved for FCoE")
_CiscoVdcFCoEVlansSecond2K_Type = Cisco2KVlanList
_CiscoVdcFCoEVlansSecond2K_Object = MibTableColumn
ciscoVdcFCoEVlansSecond2K = _CiscoVdcFCoEVlansSecond2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 2, 1, 2),
    _CiscoVdcFCoEVlansSecond2K_Type()
)
ciscoVdcFCoEVlansSecond2K.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansSecond2K.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansSecond2K.setDescription("A string of octets containing one bit per VLAN for VLANs 2048 to 4095 that are reserved for FCoE. If the bit corresponding to a VLAN is set to '1', then the VLAN is reserved for FCoE. If the bit is set to '0', then the VLAN is not reserved for FCoE")
_CiscoVdcFCoEVlansFromVdc_Type = Unsigned32
_CiscoVdcFCoEVlansFromVdc_Object = MibTableColumn
ciscoVdcFCoEVlansFromVdc = _CiscoVdcFCoEVlansFromVdc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 2, 1, 3),
    _CiscoVdcFCoEVlansFromVdc_Type()
)
ciscoVdcFCoEVlansFromVdc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansFromVdc.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansFromVdc.setDescription("This object specifies which VDCs are going to share ports with the storage VDC.")
_CiscoVdcSharedInterfaceTable_Object = MibTable
ciscoVdcSharedInterfaceTable = _CiscoVdcSharedInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 3)
)
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceTable.setDescription("This table contains information about VDC shared interface membership.")
_CiscoVdcSharedInterfaceEntry_Object = MibTableRow
ciscoVdcSharedInterfaceEntry = _CiscoVdcSharedInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 3, 1)
)
ciscoVdcSharedInterfaceEntry.setIndexNames(
    (0, "CISCO-VDC-MIB", "ciscoVdcId"),
    (0, "CISCO-VDC-MIB", "ciscoVdcSharedInterfaceifIndex"),
)
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceEntry.setDescription("A conceptual row containing information about VDC shared interface membership.")
_CiscoVdcSharedInterfaceifIndex_Type = InterfaceIndex
_CiscoVdcSharedInterfaceifIndex_Object = MibTableColumn
ciscoVdcSharedInterfaceifIndex = _CiscoVdcSharedInterfaceifIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 3, 1, 1),
    _CiscoVdcSharedInterfaceifIndex_Type()
)
ciscoVdcSharedInterfaceifIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceifIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceifIndex.setDescription("A unique value, greater than zero, for each interface.")


class _CiscoVdcSharedInterfaceStorageType_Type(StorageType):
    """Custom type ciscoVdcSharedInterfaceStorageType based on StorageType"""
    defaultValue = 2


_CiscoVdcSharedInterfaceStorageType_Type.__name__ = "StorageType"
_CiscoVdcSharedInterfaceStorageType_Object = MibTableColumn
ciscoVdcSharedInterfaceStorageType = _CiscoVdcSharedInterfaceStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 3, 1, 2),
    _CiscoVdcSharedInterfaceStorageType_Type()
)
ciscoVdcSharedInterfaceStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceStorageType.setDescription("This object specifies the storage type of a conceptual row in this table")
_CiscoVdcSharedInterfaceRowStatus_Type = RowStatus
_CiscoVdcSharedInterfaceRowStatus_Object = MibTableColumn
ciscoVdcSharedInterfaceRowStatus = _CiscoVdcSharedInterfaceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 1, 5, 3, 1, 3),
    _CiscoVdcSharedInterfaceRowStatus_Type()
)
ciscoVdcSharedInterfaceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceRowStatus.setDescription("This object specifies the row status of a conceptual row in this table.")
_CiscoVdcMIBConform_ObjectIdentity = ObjectIdentity
ciscoVdcMIBConform = _CiscoVdcMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2)
)
_CiscoVdcMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVdcMIBCompliances = _CiscoVdcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 1)
)
_CiscoVdcMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVdcMIBGroups = _CiscoVdcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2)
)

# Managed Objects groups

ciscoVdcGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 1)
)
ciscoVdcGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcName"),
        ("CISCO-VDC-MIB", "ciscoVdcState"),
        ("CISCO-VDC-MIB", "ciscoVdcFcoeCapable"),
        ("CISCO-VDC-MIB", "ciscoVdcMac"),
        ("CISCO-VDC-MIB", "ciscoVdcSwitchId"),
        ("CISCO-VDC-MIB", "ciscoVdcRowStatus"),
        ("CISCO-VDC-MIB", "ciscoVdcStorageType"))
)
if mibBuilder.loadTexts:
    ciscoVdcGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGroup.setDescription("This group contains the objects describing virtual device instances.")

ciscoVdcExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 2)
)
ciscoVdcExtGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcSingleSupHaPolicy"),
        ("CISCO-VDC-MIB", "ciscoVdcDualSupHaPolicy"),
        ("CISCO-VDC-MIB", "ciscoVdcBootOrder"),
        ("CISCO-VDC-MIB", "ciscoVdcTimeCreated"),
        ("CISCO-VDC-MIB", "ciscoVdcReloadCount"),
        ("CISCO-VDC-MIB", "ciscoVdcRestartCount"),
        ("CISCO-VDC-MIB", "ciscoVdcRestartTime"),
        ("CISCO-VDC-MIB", "ciscoVdcRestartReason"),
        ("CISCO-VDC-MIB", "ciscoVdcType"),
        ("CISCO-VDC-MIB", "ciscoVdcAdminStatus"),
        ("CISCO-VDC-MIB", "ciscoVdcFromUnallocatedIntf"),
        ("CISCO-VDC-MIB", "ciscoVdcFeatureSetList"),
        ("CISCO-VDC-MIB", "ciscoVdcResourceTemplate"),
        ("CISCO-VDC-MIB", "ciscoVdcModuleCapList"),
        ("CISCO-VDC-MIB", "ciscoVdcCpuPriority"),
        ("CISCO-VDC-MIB", "ciscoVdcCpuSharePercent"))
)
if mibBuilder.loadTexts:
    ciscoVdcExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcExtGroup.setDescription("This group contains the additional objects describing virtual device instances.")

ciscoVdcGlobalResUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 3)
)
ciscoVdcGlobalResUsageGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcGlobalResName"),
        ("CISCO-VDC-MIB", "ciscoVdcGlobalResUsed"),
        ("CISCO-VDC-MIB", "ciscoVdcGlobalResUnused"),
        ("CISCO-VDC-MIB", "ciscoVdcGlobalResFree"),
        ("CISCO-VDC-MIB", "ciscoVdcGlobalResAvail"),
        ("CISCO-VDC-MIB", "ciscoVdcGlobalResTotal"))
)
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalResUsageGroup.setDescription("This group contains the objects regarding global resource usage and utilization on the device.")

ciscoVdcResUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 4)
)
ciscoVdcResUsageGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcResMin"),
        ("CISCO-VDC-MIB", "ciscoVdcResMax"),
        ("CISCO-VDC-MIB", "ciscoVdcResUsed"),
        ("CISCO-VDC-MIB", "ciscoVdcResUnused"),
        ("CISCO-VDC-MIB", "ciscoVdcResAvail"))
)
if mibBuilder.loadTexts:
    ciscoVdcResUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResUsageGroup.setDescription("This group contains the objects regarding resource usage and utilization for a particular VDC.")

ciscoVdcResTemplateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 5)
)
ciscoVdcResTemplateGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcResTemplateMin"),
        ("CISCO-VDC-MIB", "ciscoVdcResTemplateMax"),
        ("CISCO-VDC-MIB", "ciscoVdcResTemplateStatus"),
        ("CISCO-VDC-MIB", "ciscoVdcResTemplateStorageType"))
)
if mibBuilder.loadTexts:
    ciscoVdcResTemplateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcResTemplateGroup.setDescription("This group contains the objects regarding the resource allocation information for VDC resource template.")

ciscoVdcGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 6)
)
ciscoVdcGlobalGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcMaxNumberVdcAllowed"),
        ("CISCO-VDC-MIB", "ciscoVdcCombinedHostnameEnabled"))
)
if mibBuilder.loadTexts:
    ciscoVdcGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcGlobalGroup.setDescription("This group contains the objets regarding global information for VDC.")

ciscoVdcIfMembershipGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 7)
)
ciscoVdcIfMembershipGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcIfMembershipStatus"),
        ("CISCO-VDC-MIB", "ciscoVdcIfMembershipStorageType"))
)
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcIfMembershipGroup.setDescription("This group contains the object about VDC interface membership.")

ciscoVdcFCoEVlansGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 8)
)
ciscoVdcFCoEVlansGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcFCoEVlansFirst2K"),
        ("CISCO-VDC-MIB", "ciscoVdcFCoEVlansSecond2K"),
        ("CISCO-VDC-MIB", "ciscoVdcFCoEVlansFromVdc"))
)
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcFCoEVlansGroup.setDescription("This group contains the objects regarding allocation of VLANs that can be used for FCoE.")

ciscoVdcSharedInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 2, 9)
)
ciscoVdcSharedInterfaceGroup.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcSharedInterfaceRowStatus"),
        ("CISCO-VDC-MIB", "ciscoVdcSharedInterfaceStorageType"))
)
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVdcSharedInterfaceGroup.setDescription("This group contains object about VDC interface shared membership.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVdcMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 1, 1)
)
ciscoVdcMIBCompliance.setObjects(
    ("CISCO-VDC-MIB", "ciscoVdcGroup")
)
if mibBuilder.loadTexts:
    ciscoVdcMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVdcMIBCompliance.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-VDC-MIB.")

ciscoVdcMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 774, 2, 1, 2)
)
ciscoVdcMIBCompliance1.setObjects(
      *(("CISCO-VDC-MIB", "ciscoVdcGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcExtGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcGlobalResUsageGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcResUsageGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcResTemplateGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcGlobalGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcIfMembershipGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcFCoEVlansGroup"),
        ("CISCO-VDC-MIB", "ciscoVdcSharedInterfaceGroup"))
)
if mibBuilder.loadTexts:
    ciscoVdcMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVdcMIBCompliance1.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-VDC-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VDC-MIB",
    **{"CiscoVdcHaPolicy": CiscoVdcHaPolicy,
       "CiscoVdcPercentOrMinusOne": CiscoVdcPercentOrMinusOne,
       "ciscoVdcMIB": ciscoVdcMIB,
       "ciscoVdcMIBNotifs": ciscoVdcMIBNotifs,
       "ciscoVdcMIBObjects": ciscoVdcMIBObjects,
       "ciscoVdcTable": ciscoVdcTable,
       "ciscoVdcEntry": ciscoVdcEntry,
       "ciscoVdcId": ciscoVdcId,
       "ciscoVdcName": ciscoVdcName,
       "ciscoVdcState": ciscoVdcState,
       "ciscoVdcFcoeCapable": ciscoVdcFcoeCapable,
       "ciscoVdcMac": ciscoVdcMac,
       "ciscoVdcSwitchId": ciscoVdcSwitchId,
       "ciscoVdcRowStatus": ciscoVdcRowStatus,
       "ciscoVdcStorageType": ciscoVdcStorageType,
       "ciscoVdcGlobal": ciscoVdcGlobal,
       "ciscoVdcMaxNumberVdcAllowed": ciscoVdcMaxNumberVdcAllowed,
       "ciscoVdcCombinedHostnameEnabled": ciscoVdcCombinedHostnameEnabled,
       "ciscoVdcExt": ciscoVdcExt,
       "ciscoVdcExtTable": ciscoVdcExtTable,
       "ciscoVdcExtEntry": ciscoVdcExtEntry,
       "ciscoVdcSingleSupHaPolicy": ciscoVdcSingleSupHaPolicy,
       "ciscoVdcDualSupHaPolicy": ciscoVdcDualSupHaPolicy,
       "ciscoVdcBootOrder": ciscoVdcBootOrder,
       "ciscoVdcTimeCreated": ciscoVdcTimeCreated,
       "ciscoVdcReloadCount": ciscoVdcReloadCount,
       "ciscoVdcRestartCount": ciscoVdcRestartCount,
       "ciscoVdcRestartTime": ciscoVdcRestartTime,
       "ciscoVdcRestartReason": ciscoVdcRestartReason,
       "ciscoVdcType": ciscoVdcType,
       "ciscoVdcAdminStatus": ciscoVdcAdminStatus,
       "ciscoVdcFromUnallocatedIntf": ciscoVdcFromUnallocatedIntf,
       "ciscoVdcFeatureSetList": ciscoVdcFeatureSetList,
       "ciscoVdcResourceTemplate": ciscoVdcResourceTemplate,
       "ciscoVdcModuleCapList": ciscoVdcModuleCapList,
       "ciscoVdcCpuPriority": ciscoVdcCpuPriority,
       "ciscoVdcCpuSharePercent": ciscoVdcCpuSharePercent,
       "ciscoVdcResource": ciscoVdcResource,
       "ciscoVdcGlobalResUsageTable": ciscoVdcGlobalResUsageTable,
       "ciscoVdcGlobalResUsageEntry": ciscoVdcGlobalResUsageEntry,
       "ciscoVdcGlobalResID": ciscoVdcGlobalResID,
       "ciscoVdcGlobalResName": ciscoVdcGlobalResName,
       "ciscoVdcGlobalResUsed": ciscoVdcGlobalResUsed,
       "ciscoVdcGlobalResUnused": ciscoVdcGlobalResUnused,
       "ciscoVdcGlobalResFree": ciscoVdcGlobalResFree,
       "ciscoVdcGlobalResAvail": ciscoVdcGlobalResAvail,
       "ciscoVdcGlobalResTotal": ciscoVdcGlobalResTotal,
       "ciscoVdcResUsageTable": ciscoVdcResUsageTable,
       "ciscoVdcResUsageEntry": ciscoVdcResUsageEntry,
       "ciscoVdcResID": ciscoVdcResID,
       "ciscoVdcResMin": ciscoVdcResMin,
       "ciscoVdcResMax": ciscoVdcResMax,
       "ciscoVdcResUsed": ciscoVdcResUsed,
       "ciscoVdcResUnused": ciscoVdcResUnused,
       "ciscoVdcResAvail": ciscoVdcResAvail,
       "ciscoVdcResTemplateTable": ciscoVdcResTemplateTable,
       "ciscoVdcResTemplateEntry": ciscoVdcResTemplateEntry,
       "ciscoVdcResTemplateName": ciscoVdcResTemplateName,
       "ciscoVdcResTemplateResID": ciscoVdcResTemplateResID,
       "ciscoVdcResTemplateMin": ciscoVdcResTemplateMin,
       "ciscoVdcResTemplateMax": ciscoVdcResTemplateMax,
       "ciscoVdcResTemplateStorageType": ciscoVdcResTemplateStorageType,
       "ciscoVdcResTemplateStatus": ciscoVdcResTemplateStatus,
       "ciscoVdcInterface": ciscoVdcInterface,
       "ciscoVdcIfMembershipTable": ciscoVdcIfMembershipTable,
       "ciscoVdcIfMembershipEntry": ciscoVdcIfMembershipEntry,
       "ciscoVdcIfMembershipifIndex": ciscoVdcIfMembershipifIndex,
       "ciscoVdcIfMembershipStorageType": ciscoVdcIfMembershipStorageType,
       "ciscoVdcIfMembershipStatus": ciscoVdcIfMembershipStatus,
       "ciscoVdcFCoEVlansTable": ciscoVdcFCoEVlansTable,
       "ciscoVdcFCoEVlansEntry": ciscoVdcFCoEVlansEntry,
       "ciscoVdcFCoEVlansFirst2K": ciscoVdcFCoEVlansFirst2K,
       "ciscoVdcFCoEVlansSecond2K": ciscoVdcFCoEVlansSecond2K,
       "ciscoVdcFCoEVlansFromVdc": ciscoVdcFCoEVlansFromVdc,
       "ciscoVdcSharedInterfaceTable": ciscoVdcSharedInterfaceTable,
       "ciscoVdcSharedInterfaceEntry": ciscoVdcSharedInterfaceEntry,
       "ciscoVdcSharedInterfaceifIndex": ciscoVdcSharedInterfaceifIndex,
       "ciscoVdcSharedInterfaceStorageType": ciscoVdcSharedInterfaceStorageType,
       "ciscoVdcSharedInterfaceRowStatus": ciscoVdcSharedInterfaceRowStatus,
       "ciscoVdcMIBConform": ciscoVdcMIBConform,
       "ciscoVdcMIBCompliances": ciscoVdcMIBCompliances,
       "ciscoVdcMIBCompliance": ciscoVdcMIBCompliance,
       "ciscoVdcMIBCompliance1": ciscoVdcMIBCompliance1,
       "ciscoVdcMIBGroups": ciscoVdcMIBGroups,
       "ciscoVdcGroup": ciscoVdcGroup,
       "ciscoVdcExtGroup": ciscoVdcExtGroup,
       "ciscoVdcGlobalResUsageGroup": ciscoVdcGlobalResUsageGroup,
       "ciscoVdcResUsageGroup": ciscoVdcResUsageGroup,
       "ciscoVdcResTemplateGroup": ciscoVdcResTemplateGroup,
       "ciscoVdcGlobalGroup": ciscoVdcGlobalGroup,
       "ciscoVdcIfMembershipGroup": ciscoVdcIfMembershipGroup,
       "ciscoVdcFCoEVlansGroup": ciscoVdcFCoEVlansGroup,
       "ciscoVdcSharedInterfaceGroup": ciscoVdcSharedInterfaceGroup}
)
