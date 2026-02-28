# SNMP MIB module (CISCO-CAT6K-CROSSBAR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CAT6K-CROSSBAR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:52 2026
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

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entPhysicalDescr,
 entPhysicalIndex,
 entPhysicalName,
 entPhysicalVendorType) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalDescr",
    "entPhysicalIndex",
    "entPhysicalName",
    "entPhysicalVendorType")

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
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCat6kCrossbarMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217)
)
if mibBuilder.loadTexts:
    ciscoCat6kCrossbarMIB.setRevisions(
        ("2013-09-16 00:00",
         "2012-05-31 00:00",
         "2009-02-15 00:00",
         "2007-12-18 00:00",
         "2006-12-19 00:00",
         "2004-11-19 00:00",
         "2004-08-11 00:00",
         "2004-06-11 00:00",
         "2003-09-29 00:00",
         "2003-04-02 00:00",
         "2002-12-05 00:00",
         "2001-06-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCat6kCrossbarMIB.setLastUpdated("201309160000Z")
if mibBuilder.loadTexts:
    ciscoCat6kCrossbarMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCat6kCrossbarMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cat6000@cisco.com")
if mibBuilder.loadTexts:
    ciscoCat6kCrossbarMIB.setDescription("The Catalyst 6000 Crossbar MIB provides instrumentation for configuration and operation of the crossbar switching fabric module, and additional functionalities for switching bus and internal bus, etc.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ModuleSlotNumber(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "Slot number of the module."


class FabricChannelNumber(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "Fabric channel number."


class ChannelStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("ok", 1),
          ("syncError", 2),
          ("heartbeatError", 3),
          ("crcError", 4),
          ("bufferError", 5),
          ("timeoutError", 6),
          ("unused", 7))
    )

    if mibBuilder.loadTexts:
        description = "Status of the Channel."


# MIB Managed Objects in the order of their OIDs

_CiscoCat6kXbarMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCat6kXbarMIBNotifs = _CiscoCat6kXbarMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0)
)
_CiscoCat6kXbarMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCat6kXbarMIBObjects = _CiscoCat6kXbarMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1)
)
_Cc6kxbarConfiguration_ObjectIdentity = ObjectIdentity
cc6kxbarConfiguration = _Cc6kxbarConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1)
)


class _Cc6kxbarFallbackMode_Type(TruthValue):
    """Custom type cc6kxbarFallbackMode based on TruthValue"""
    defaultValue = 1


_Cc6kxbarFallbackMode_Type.__name__ = "TruthValue"
_Cc6kxbarFallbackMode_Object = MibScalar
cc6kxbarFallbackMode = _Cc6kxbarFallbackMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 1),
    _Cc6kxbarFallbackMode_Type()
)
cc6kxbarFallbackMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarFallbackMode.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFallbackMode.setDescription("cc6kxbarFallbackMode controls system fallback to bus-mode after loss of switching fabric module. 'true' - When the last fabric card is removed system will adjust the supervisor and line cards switching mode automatically without resetting the system. With this feature enabled, the switch might lose traffic while it's changing the switching mode. 'false' - All the ports in the system will be disabled when the last fabric card is removed.")
_Cc6kxbarBusOnlyModeAllowed_Type = TruthValue
_Cc6kxbarBusOnlyModeAllowed_Object = MibScalar
cc6kxbarBusOnlyModeAllowed = _Cc6kxbarBusOnlyModeAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 2),
    _Cc6kxbarBusOnlyModeAllowed_Type()
)
cc6kxbarBusOnlyModeAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyModeAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyModeAllowed.setDescription("Indicates whether bus mode is administratively enabled on the device or not.")
_Cc6kxbarTruncatedModeAllowed_Type = TruthValue
_Cc6kxbarTruncatedModeAllowed_Object = MibScalar
cc6kxbarTruncatedModeAllowed = _Cc6kxbarTruncatedModeAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 3),
    _Cc6kxbarTruncatedModeAllowed_Type()
)
cc6kxbarTruncatedModeAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTruncatedModeAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTruncatedModeAllowed.setDescription("Indicates whether truncated mode is administratively enabled on the device or not.")
_Cc6kxbarMinFabricPresent_Type = Unsigned32
_Cc6kxbarMinFabricPresent_Object = MibScalar
cc6kxbarMinFabricPresent = _Cc6kxbarMinFabricPresent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 4),
    _Cc6kxbarMinFabricPresent_Type()
)
cc6kxbarMinFabricPresent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarMinFabricPresent.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarMinFabricPresent.setDescription("This object indicates the minimum number of switching fabric capable modules to be present in the system, for any switching fabric capable module to be in 'crossbarmode' indicated by cc6kxbarModuleModeSwitchingMode, when cc6kxbarTruncatedModeOper is 'false'.")
_Cc6kxbarLcdBannerTable_Object = MibTable
cc6kxbarLcdBannerTable = _Cc6kxbarLcdBannerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerTable.setDescription("cc6kxbarLcdBannerTable configures the Lcd banner of the fabric module.")
_Cc6kxbarLcdBannerEntry_Object = MibTableRow
cc6kxbarLcdBannerEntry = _Cc6kxbarLcdBannerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 5, 1)
)
cc6kxbarLcdBannerEntry.setIndexNames(
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerIndex"),
)
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerEntry.setDescription("An entry in cc6kxbarLcdBannerTable. Entries are created by the agent based on the size of the lcd banner.")
_Cc6kxbarLcdBannerIndex_Type = Unsigned32
_Cc6kxbarLcdBannerIndex_Object = MibTableColumn
cc6kxbarLcdBannerIndex = _Cc6kxbarLcdBannerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 5, 1, 1),
    _Cc6kxbarLcdBannerIndex_Type()
)
cc6kxbarLcdBannerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerIndex.setDescription("Object which specifies a unique entry in the table.")
_Cc6kxbarLcdBannerBanner_Type = DisplayString
_Cc6kxbarLcdBannerBanner_Object = MibTableColumn
cc6kxbarLcdBannerBanner = _Cc6kxbarLcdBannerBanner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 5, 1, 2),
    _Cc6kxbarLcdBannerBanner_Type()
)
cc6kxbarLcdBannerBanner.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerBanner.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerBanner.setDescription("Message that would be displayed on the fabric card LCD. The size of cc6kxbarLcdBannerBanner should be less than or equal to the cc6kxbarLcdBannerMaxSize value.")
_Cc6kxbarLcdBannerMaxSize_Type = Unsigned32
_Cc6kxbarLcdBannerMaxSize_Object = MibTableColumn
cc6kxbarLcdBannerMaxSize = _Cc6kxbarLcdBannerMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 5, 1, 3),
    _Cc6kxbarLcdBannerMaxSize_Type()
)
cc6kxbarLcdBannerMaxSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerMaxSize.setDescription("Maximum size of the associated cc6kxbarLcdBannerBanner object.")
_Cc6kxbarTruncatedModeOper_Type = TruthValue
_Cc6kxbarTruncatedModeOper_Object = MibScalar
cc6kxbarTruncatedModeOper = _Cc6kxbarTruncatedModeOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 6),
    _Cc6kxbarTruncatedModeOper_Type()
)
cc6kxbarTruncatedModeOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarTruncatedModeOper.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTruncatedModeOper.setDescription("Indicates if the truncated mode is operationally enabled on the device or not. 'true' - With the fabric module present in the system, cc6kxbarModuleModeSwitchingMode will be 'crossbarmode' for all the fabric capable modules. 'false'- With the cc6kxbarMinFabricPresent fabric capable modules and the fabric module present in the system, cc6kxbarModuleModeSwitchingMode will be 'crossbarmode' for fabric capable modules.")
_Cc6kxbarDcefOnlyModeAllowed_Type = TruthValue
_Cc6kxbarDcefOnlyModeAllowed_Object = MibScalar
cc6kxbarDcefOnlyModeAllowed = _Cc6kxbarDcefOnlyModeAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 7),
    _Cc6kxbarDcefOnlyModeAllowed_Type()
)
cc6kxbarDcefOnlyModeAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarDcefOnlyModeAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarDcefOnlyModeAllowed.setDescription("Indicates whether the dcef mode is enabled on the standby supervisor or not. 'true' - Setting cc6kxbarDcefOnlyModeAllowed to 'true' makes the cc6kxbarModuleModeSwitchingMode of all the active modules to 'dcefmode'. With the active fabric module present in the system, with the switch being in stateful switchover mode, with all the cards that has no distributed Cisco Express forwarding switching support being powered down and on some platforms with standby supervisor ports being shutdown, changing cc6kxbarDcefOnlyModeAllowed to 'true' will make the standby supervisor module reloaded and booted up as distributed forwarding module. 'false'- Setting cc6kxbarDcefOnlyModeAllowed to 'false' makes the cc6kxbarModuleModeSwitchingMode of the standby supervisor module to the default value. Changing cc6kxbarDcefOnlyModeAllowed to 'false' will make the standby supervisor reloaded and booted up with the default cc6kxbarModuleModeSwitchingMode.")
_Cc6kxbarForceBusMode_Type = TruthValue
_Cc6kxbarForceBusMode_Object = MibScalar
cc6kxbarForceBusMode = _Cc6kxbarForceBusMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 8),
    _Cc6kxbarForceBusMode_Type()
)
cc6kxbarForceBusMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarForceBusMode.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarForceBusMode.setDescription("Indicates whether some affected modules are forced to be in 'busmode' or not. 'true' - Setting cc6kxbarForceBusMode to 'true' makes the cc6kxbarModuleModeSwitchingMode of all the affected modules to 'busmode'. Changing the cc6kxbarForceBusMode to 'true' will make all the affected modules reloaded and booted up as non fabric capable modules. 'false'- Setting cc6kxbarForceBusMode to 'false' makes the cc6kxbarModuleModeSwitchingMode of all the affected modules to the default value. Changing cc6kxbarForceBusMode to 'false' will make all the affected modules reloaded and booted up with the default cc6kxbarModuleModeSwitchingMode.")
_Cc6kxbarBusOnlyModeOper_Type = TruthValue
_Cc6kxbarBusOnlyModeOper_Object = MibScalar
cc6kxbarBusOnlyModeOper = _Cc6kxbarBusOnlyModeOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 1, 9),
    _Cc6kxbarBusOnlyModeOper_Type()
)
cc6kxbarBusOnlyModeOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyModeOper.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyModeOper.setDescription("Indicates if the bus mode is operationally enabled on the device or not. 'true' - Modules are allowed to run in 'busmode'. 'false' - None of the modules are allowed to run in 'busmode' i.e., All the non-fabric capable modules will be powered off. Absence of fabric module results in all the fabric capable modules being powered off.")
_Cc6kxbarStatus_ObjectIdentity = ObjectIdentity
cc6kxbarStatus = _Cc6kxbarStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2)
)
_Cc6kxbarFabricActiveSlot_Type = ModuleSlotNumber
_Cc6kxbarFabricActiveSlot_Object = MibScalar
cc6kxbarFabricActiveSlot = _Cc6kxbarFabricActiveSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 1),
    _Cc6kxbarFabricActiveSlot_Type()
)
cc6kxbarFabricActiveSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarFabricActiveSlot.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFabricActiveSlot.setDescription("cc6kxbarFabricActiveSlot indicates the slot number of the active switching fabric module. A value of zero indicates that the active switching fabric module is either powered down or not present in the chassis.")
_Cc6kxbarFabricBackupSlot_Type = ModuleSlotNumber
_Cc6kxbarFabricBackupSlot_Object = MibScalar
cc6kxbarFabricBackupSlot = _Cc6kxbarFabricBackupSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 2),
    _Cc6kxbarFabricBackupSlot_Type()
)
cc6kxbarFabricBackupSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarFabricBackupSlot.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFabricBackupSlot.setDescription("cc6kxbarFabricBackupSlot indicates the slot number of the backup switching fabric module. A value of zero indicates that the backup switching fabric module is either powered down or not present in the chassis.")
_Cc6kxbarModuleModeTable_Object = MibTable
cc6kxbarModuleModeTable = _Cc6kxbarModuleModeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cc6kxbarModuleModeTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleModeTable.setDescription("cc6kxbarModuleModeTable indicates the switching mode of each module in the system.")
_Cc6kxbarModuleModeEntry_Object = MibTableRow
cc6kxbarModuleModeEntry = _Cc6kxbarModuleModeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 3, 1)
)
cc6kxbarModuleModeEntry.setIndexNames(
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleModeModule"),
)
if mibBuilder.loadTexts:
    cc6kxbarModuleModeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleModeEntry.setDescription("An entry in cc6kxbarModuleModeTable. The agent creates an entry when a non switching fabric module is inserted in the chassis. The agent destroys an entry when a non switching fabric module is power down or reset or removed from the chassis.")
_Cc6kxbarModuleModeModule_Type = ModuleSlotNumber
_Cc6kxbarModuleModeModule_Object = MibTableColumn
cc6kxbarModuleModeModule = _Cc6kxbarModuleModeModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 3, 1, 1),
    _Cc6kxbarModuleModeModule_Type()
)
cc6kxbarModuleModeModule.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarModuleModeModule.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleModeModule.setDescription("The module slot number.")


class _Cc6kxbarModuleModeSwitchingMode_Type(Integer32):
    """Custom type cc6kxbarModuleModeSwitchingMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("busmode", 1),
          ("crossbarmode", 2),
          ("dcefmode", 3))
    )


_Cc6kxbarModuleModeSwitchingMode_Type.__name__ = "Integer32"
_Cc6kxbarModuleModeSwitchingMode_Object = MibTableColumn
cc6kxbarModuleModeSwitchingMode = _Cc6kxbarModuleModeSwitchingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 3, 1, 2),
    _Cc6kxbarModuleModeSwitchingMode_Type()
)
cc6kxbarModuleModeSwitchingMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarModuleModeSwitchingMode.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleModeSwitchingMode.setDescription("cc6kxbarModuleModeSwitchingMode indicates switching mode of the cc6kxbarModuleModeModule. 'busmode' - Modules in this mode don't use fabric. Backplane is used for both lookup and data forwarding. 'crossbarmode' - Modules in this mode use backplane for forwarding decision and fabric for data forwarding 'dcefmode' - Modules in this mode use fabric for data forwarding and local forwarding is enabled.")
_Cc6kxbarModuleChannelTable_Object = MibTable
cc6kxbarModuleChannelTable = _Cc6kxbarModuleChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelTable.setDescription("cc6kxbarModuleChannelTable shows the operational status of fabric channels. This table will be instantiated only when cc6kxbarFabricActiveSlot has a valid value other than zero.")
_Cc6kxbarModuleChannelEntry_Object = MibTableRow
cc6kxbarModuleChannelEntry = _Cc6kxbarModuleChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 4, 1)
)
cc6kxbarModuleChannelEntry.setIndexNames(
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleChannelModule"),
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleChannelChannel"),
)
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelEntry.setDescription("An entry in cc6kxbarModuleChannelTable.")
_Cc6kxbarModuleChannelModule_Type = ModuleSlotNumber
_Cc6kxbarModuleChannelModule_Object = MibTableColumn
cc6kxbarModuleChannelModule = _Cc6kxbarModuleChannelModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 4, 1, 1),
    _Cc6kxbarModuleChannelModule_Type()
)
cc6kxbarModuleChannelModule.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelModule.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelModule.setDescription("The module slot number.")
_Cc6kxbarModuleChannelChannel_Type = FabricChannelNumber
_Cc6kxbarModuleChannelChannel_Object = MibTableColumn
cc6kxbarModuleChannelChannel = _Cc6kxbarModuleChannelChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 4, 1, 2),
    _Cc6kxbarModuleChannelChannel_Type()
)
cc6kxbarModuleChannelChannel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelChannel.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelChannel.setDescription("Fabric channel number of the cc6kxbarModuleChannelModule.")
_Cc6kxbarModuleChannelModStatus_Type = ChannelStatus
_Cc6kxbarModuleChannelModStatus_Object = MibTableColumn
cc6kxbarModuleChannelModStatus = _Cc6kxbarModuleChannelModStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 4, 1, 3),
    _Cc6kxbarModuleChannelModStatus_Type()
)
cc6kxbarModuleChannelModStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelModStatus.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelModStatus.setDescription("The status of the fabric channel at the cc6kxbarModuleChannelModule.")
_Cc6kxbarModuleChannelFabStatus_Type = ChannelStatus
_Cc6kxbarModuleChannelFabStatus_Object = MibTableColumn
cc6kxbarModuleChannelFabStatus = _Cc6kxbarModuleChannelFabStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 4, 1, 4),
    _Cc6kxbarModuleChannelFabStatus_Type()
)
cc6kxbarModuleChannelFabStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelFabStatus.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelFabStatus.setDescription("The status of the fabric channel at the cc6kxbarFabricActiveSlot.")
_Cc6kxbarModuleChannelSpeed_Type = Gauge32
_Cc6kxbarModuleChannelSpeed_Object = MibTableColumn
cc6kxbarModuleChannelSpeed = _Cc6kxbarModuleChannelSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 2, 4, 1, 5),
    _Cc6kxbarModuleChannelSpeed_Type()
)
cc6kxbarModuleChannelSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleChannelSpeed.setDescription("The speed in mega bits per second of the cc6kxbarModuleChannelChannel for cc6kxbarModuleChannelModule.")
_Cc6kxbarStatistics_ObjectIdentity = ObjectIdentity
cc6kxbarStatistics = _Cc6kxbarStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3)
)
_Cc6kxbarStatisticsTable_Object = MibTable
cc6kxbarStatisticsTable = _Cc6kxbarStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cc6kxbarStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsTable.setDescription("cc6kxbarStatisticsTable gives the fabric channel counters and utilization information. This table will be instantiated when cc6kxbarFabricActiveSlot has a valid value other than zero.")
_Cc6kxbarStatisticsEntry_Object = MibTableRow
cc6kxbarStatisticsEntry = _Cc6kxbarStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1)
)
cc6kxbarStatisticsEntry.setIndexNames(
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsModule"),
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsChannel"),
)
if mibBuilder.loadTexts:
    cc6kxbarStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsEntry.setDescription("An entry in cc6kxbarStatisticsTable.")
_Cc6kxbarStatisticsModule_Type = ModuleSlotNumber
_Cc6kxbarStatisticsModule_Object = MibTableColumn
cc6kxbarStatisticsModule = _Cc6kxbarStatisticsModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 1),
    _Cc6kxbarStatisticsModule_Type()
)
cc6kxbarStatisticsModule.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsModule.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsModule.setDescription("The module slot number.")
_Cc6kxbarStatisticsChannel_Type = FabricChannelNumber
_Cc6kxbarStatisticsChannel_Object = MibTableColumn
cc6kxbarStatisticsChannel = _Cc6kxbarStatisticsChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 2),
    _Cc6kxbarStatisticsChannel_Type()
)
cc6kxbarStatisticsChannel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsChannel.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsChannel.setDescription("Fabric channel number associated with the cc6kxbarStatisticsModule.")
_Cc6kxbarStatisticsInErrors_Type = Counter32
_Cc6kxbarStatisticsInErrors_Object = MibTableColumn
cc6kxbarStatisticsInErrors = _Cc6kxbarStatisticsInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 3),
    _Cc6kxbarStatisticsInErrors_Type()
)
cc6kxbarStatisticsInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsInErrors.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsInErrors.setDescription("The total number of error packets received on cc6kxbarStatisticsChannel for cc6kxbarStatisticsModule since this entry was last initialized.")
_Cc6kxbarStatisticsOutErrors_Type = Counter32
_Cc6kxbarStatisticsOutErrors_Object = MibTableColumn
cc6kxbarStatisticsOutErrors = _Cc6kxbarStatisticsOutErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 4),
    _Cc6kxbarStatisticsOutErrors_Type()
)
cc6kxbarStatisticsOutErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsOutErrors.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsOutErrors.setDescription("The total number of error packets transmitted on cc6kxbarStatisticsModule through the cc6kxbarStatisticsChannel since this entry was last initialized.")
_Cc6kxbarStatisticsOutDropped_Type = Counter32
_Cc6kxbarStatisticsOutDropped_Object = MibTableColumn
cc6kxbarStatisticsOutDropped = _Cc6kxbarStatisticsOutDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 5),
    _Cc6kxbarStatisticsOutDropped_Type()
)
cc6kxbarStatisticsOutDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsOutDropped.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsOutDropped.setDescription("The total number of dropped packets transmitted on the cc6kxbarStatisticsChannel for cc6kxbarStatisticsModule since this entry was last initialized.")
_Cc6kxbarStatisticsInUtil_Type = Percent
_Cc6kxbarStatisticsInUtil_Object = MibTableColumn
cc6kxbarStatisticsInUtil = _Cc6kxbarStatisticsInUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 6),
    _Cc6kxbarStatisticsInUtil_Type()
)
cc6kxbarStatisticsInUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsInUtil.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsInUtil.setDescription("Input utilization of the cc6kxbarStatisticsChannel for cc6kxbarStatisticsModule.")
_Cc6kxbarStatisticsOutUtil_Type = Percent
_Cc6kxbarStatisticsOutUtil_Object = MibTableColumn
cc6kxbarStatisticsOutUtil = _Cc6kxbarStatisticsOutUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 7),
    _Cc6kxbarStatisticsOutUtil_Type()
)
cc6kxbarStatisticsOutUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsOutUtil.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsOutUtil.setDescription("Output utilization of the cc6kxbarStatisticsChannel for cc6kxbarStatisticsModule.")
_Cc6kxbarStatisticsPeakInUtil_Type = Percent
_Cc6kxbarStatisticsPeakInUtil_Object = MibTableColumn
cc6kxbarStatisticsPeakInUtil = _Cc6kxbarStatisticsPeakInUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 8),
    _Cc6kxbarStatisticsPeakInUtil_Type()
)
cc6kxbarStatisticsPeakInUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakInUtil.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakInUtil.setDescription("Indicates the peak value of cc6kxbarStatisticsInUtil of the cc6kxbarStatisticsChannel for cc6kxbarStatisticsModule.")
_Cc6kxbarStatisticsPeakTmInUtil_Type = DateAndTime
_Cc6kxbarStatisticsPeakTmInUtil_Object = MibTableColumn
cc6kxbarStatisticsPeakTmInUtil = _Cc6kxbarStatisticsPeakTmInUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 9),
    _Cc6kxbarStatisticsPeakTmInUtil_Type()
)
cc6kxbarStatisticsPeakTmInUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakTmInUtil.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakTmInUtil.setDescription("Indicates the time of most recent change in the corresponding instance value of cc6kxbarStatisticsPeakInUtil. This object contains value 0x0000010100000000 when the corresponding instance value of cc6kxbarStatisticsPeakInUtil is '0'.")
_Cc6kxbarStatisticsPeakOutUtil_Type = Percent
_Cc6kxbarStatisticsPeakOutUtil_Object = MibTableColumn
cc6kxbarStatisticsPeakOutUtil = _Cc6kxbarStatisticsPeakOutUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 10),
    _Cc6kxbarStatisticsPeakOutUtil_Type()
)
cc6kxbarStatisticsPeakOutUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakOutUtil.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakOutUtil.setDescription("Indicates the peak value of cc6kxbarStatisticsOutUtil of the cc6kxbarStatisticsChannel for cc6kxbarStatisticsModule.")
_Cc6kxbarStatisticsPeakTmOutUtil_Type = DateAndTime
_Cc6kxbarStatisticsPeakTmOutUtil_Object = MibTableColumn
cc6kxbarStatisticsPeakTmOutUtil = _Cc6kxbarStatisticsPeakTmOutUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 11),
    _Cc6kxbarStatisticsPeakTmOutUtil_Type()
)
cc6kxbarStatisticsPeakTmOutUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakTmOutUtil.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsPeakTmOutUtil.setDescription("Indicates the time of most recent change in the corresponding instance value of cc6kxbarStatisticsPeakOutUtil. This object contains value 0x0000010100000000 when the corresponding instance value of cc6kxbarStatisticsPeakOutUtil is '0'.")
_Cc6kxbarStatisticsLbusDrops_Type = Counter32
_Cc6kxbarStatisticsLbusDrops_Object = MibTableColumn
cc6kxbarStatisticsLbusDrops = _Cc6kxbarStatisticsLbusDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 1, 1, 12),
    _Cc6kxbarStatisticsLbusDrops_Type()
)
cc6kxbarStatisticsLbusDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsLbusDrops.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsLbusDrops.setDescription("This object indicates the number of packets that have been deterministically dropped due to the threshold on the local bus FIFO, errors and exception conditions.")
_Cc6kxbarErrorTable_Object = MibTable
cc6kxbarErrorTable = _Cc6kxbarErrorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cc6kxbarErrorTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorTable.setDescription("cc6kxbarErrorTable provides the fabric channel error information. This table will be instantiated only when cc6kxbarFabricActiveSlot has a valid value other than zero.")
_Cc6kxbarErrorEntry_Object = MibTableRow
cc6kxbarErrorEntry = _Cc6kxbarErrorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1)
)
cc6kxbarErrorEntry.setIndexNames(
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorModule"),
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorChannel"),
)
if mibBuilder.loadTexts:
    cc6kxbarErrorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorEntry.setDescription("An entry in cc6kxbarErrorTable for a specific fabric channel on a specific module.")
_Cc6kxbarErrorModule_Type = ModuleSlotNumber
_Cc6kxbarErrorModule_Object = MibTableColumn
cc6kxbarErrorModule = _Cc6kxbarErrorModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 1),
    _Cc6kxbarErrorModule_Type()
)
cc6kxbarErrorModule.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarErrorModule.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorModule.setDescription("The module slot number.")
_Cc6kxbarErrorChannel_Type = FabricChannelNumber
_Cc6kxbarErrorChannel_Object = MibTableColumn
cc6kxbarErrorChannel = _Cc6kxbarErrorChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 2),
    _Cc6kxbarErrorChannel_Type()
)
cc6kxbarErrorChannel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannel.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannel.setDescription("Fabric channel number associated with the cc6kxbarErrorModule.")
_Cc6kxbarErrorModuleCrc_Type = Gauge32
_Cc6kxbarErrorModuleCrc_Object = MibTableColumn
cc6kxbarErrorModuleCrc = _Cc6kxbarErrorModuleCrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 3),
    _Cc6kxbarErrorModuleCrc_Type()
)
cc6kxbarErrorModuleCrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleCrc.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleCrc.setDescription("Indicates the total number of CRC error packets for the cc6kxbarErrorChannel of the cc6kxbarErrorModule.")
_Cc6kxbarErrorModuleHbeat_Type = Gauge32
_Cc6kxbarErrorModuleHbeat_Object = MibTableColumn
cc6kxbarErrorModuleHbeat = _Cc6kxbarErrorModuleHbeat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 4),
    _Cc6kxbarErrorModuleHbeat_Type()
)
cc6kxbarErrorModuleHbeat.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleHbeat.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleHbeat.setDescription("Indicates the total number of heartbeat misses detected for the cc6kxbarErrorChannel of the cc6kxbarErrorModule.")
_Cc6kxbarErrorModuleSync_Type = Gauge32
_Cc6kxbarErrorModuleSync_Object = MibTableColumn
cc6kxbarErrorModuleSync = _Cc6kxbarErrorModuleSync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 5),
    _Cc6kxbarErrorModuleSync_Type()
)
cc6kxbarErrorModuleSync.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleSync.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleSync.setDescription("Indicates the total number of times cc6kxbarErrorModule could not sync to the active switching fabric module.")
_Cc6kxbarErrorModuleDDRSync_Type = Gauge32
_Cc6kxbarErrorModuleDDRSync_Object = MibTableColumn
cc6kxbarErrorModuleDDRSync = _Cc6kxbarErrorModuleDDRSync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 6),
    _Cc6kxbarErrorModuleDDRSync_Type()
)
cc6kxbarErrorModuleDDRSync.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleDDRSync.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorModuleDDRSync.setDescription("Indicates the total number of DDR(Double Data Rate) channel sync errors for the cc6kxbarErrorChannel of the cc6kxbarErrorModule.")
_Cc6kxbarErrorChannelSync_Type = Gauge32
_Cc6kxbarErrorChannelSync_Object = MibTableColumn
cc6kxbarErrorChannelSync = _Cc6kxbarErrorChannelSync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 7),
    _Cc6kxbarErrorChannelSync_Type()
)
cc6kxbarErrorChannelSync.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannelSync.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannelSync.setDescription("Indicates the total number of sync errors received at cc6kxbarErrorChannel.")
_Cc6kxbarErrorChannelBuffer_Type = Gauge32
_Cc6kxbarErrorChannelBuffer_Object = MibTableColumn
cc6kxbarErrorChannelBuffer = _Cc6kxbarErrorChannelBuffer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 8),
    _Cc6kxbarErrorChannelBuffer_Type()
)
cc6kxbarErrorChannelBuffer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannelBuffer.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannelBuffer.setDescription("Indicates the total number of times the memory buffer for cc6kxbarErrorChannel of the cc6kxbarErrorModule is full.")
_Cc6kxbarErrorChannelTimeout_Type = Gauge32
_Cc6kxbarErrorChannelTimeout_Object = MibTableColumn
cc6kxbarErrorChannelTimeout = _Cc6kxbarErrorChannelTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 3, 2, 1, 9),
    _Cc6kxbarErrorChannelTimeout_Type()
)
cc6kxbarErrorChannelTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannelTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorChannelTimeout.setDescription("Indicates the total number of timeouts for input from the cc6kxbarErrorChannel of the cc6kxbarErrorModule.")
_Cc6kxbarSwBusObjects_ObjectIdentity = ObjectIdentity
cc6kxbarSwBusObjects = _Cc6kxbarSwBusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 4)
)


class _Cc6kxbarSwBusSwitchingStatus_Type(Integer32):
    """Custom type cc6kxbarSwBusSwitchingStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("stalled", 2),
          ("isolated", 3))
    )


_Cc6kxbarSwBusSwitchingStatus_Type.__name__ = "Integer32"
_Cc6kxbarSwBusSwitchingStatus_Object = MibScalar
cc6kxbarSwBusSwitchingStatus = _Cc6kxbarSwBusSwitchingStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 4, 1),
    _Cc6kxbarSwBusSwitchingStatus_Type()
)
cc6kxbarSwBusSwitchingStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSwBusSwitchingStatus.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusSwitchingStatus.setDescription("Indicates the current switching status of the switching bus on the system. normal -- the switching bus is under normal packet switching operation. stalled -- the switching bus has stopped packet switching but is still attached to the system, i.e., the switching bus is stalled. isolated -- the switching bus has stopped packet switching and is detached from the system, i.e., the switching bus is isolated. The object is only instantiated on systems which support switching bus switching detection feature.")
_Cc6kxbarSwBusFailureDuration_Type = Unsigned32
_Cc6kxbarSwBusFailureDuration_Object = MibScalar
cc6kxbarSwBusFailureDuration = _Cc6kxbarSwBusFailureDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 4, 2),
    _Cc6kxbarSwBusFailureDuration_Type()
)
cc6kxbarSwBusFailureDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSwBusFailureDuration.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusFailureDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cc6kxbarSwBusFailureDuration.setDescription("Indicates the failure duration of the switching bus since the switching bus has transitioned out of the normal(1) state as monitored by cc6kxbarSwBusSwitchingStatus. If the object value of cc6kxbarSwBusSwitchingStatus is normal(1), then the object value of cc6kxbarSwBusFailureDuration should be zero. The object is only instantiated on systems which support switching bus switching detection feature.")
_Cc6kxbarSwBusNotifEnable_Type = TruthValue
_Cc6kxbarSwBusNotifEnable_Object = MibScalar
cc6kxbarSwBusNotifEnable = _Cc6kxbarSwBusNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 4, 3),
    _Cc6kxbarSwBusNotifEnable_Type()
)
cc6kxbarSwBusNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarSwBusNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusNotifEnable.setDescription("Indicates whether or not the notification cc6kxbarSwBusStatusChangeNotif should be generated when there is change in the switching status of the switching bus as monitored by cc6kxbarSwBusSwitchingStatus. The object is only instantiated on systems which support switching bus switching detection feature.")
_Cc6kxbarSwBusUtilization_Type = Percent
_Cc6kxbarSwBusUtilization_Object = MibScalar
cc6kxbarSwBusUtilization = _Cc6kxbarSwBusUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 4, 4),
    _Cc6kxbarSwBusUtilization_Type()
)
cc6kxbarSwBusUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSwBusUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusUtilization.setDescription("Indicates the percentage of bandwidth utilization of the switching bus.")
_Cc6kxbarSwBusPeakUtilization_Type = Percent
_Cc6kxbarSwBusPeakUtilization_Object = MibScalar
cc6kxbarSwBusPeakUtilization = _Cc6kxbarSwBusPeakUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 4, 5),
    _Cc6kxbarSwBusPeakUtilization_Type()
)
cc6kxbarSwBusPeakUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSwBusPeakUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusPeakUtilization.setDescription("Indicates the peak percentage value of bandwidth utilization of the switching bus since the system started.")
_Cc6kxbarSwBusPeakTimeUtil_Type = DateAndTime
_Cc6kxbarSwBusPeakTimeUtil_Object = MibScalar
cc6kxbarSwBusPeakTimeUtil = _Cc6kxbarSwBusPeakTimeUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 4, 6),
    _Cc6kxbarSwBusPeakTimeUtil_Type()
)
cc6kxbarSwBusPeakTimeUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSwBusPeakTimeUtil.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusPeakTimeUtil.setDescription("Indicates the time at which the peak percentage value of bandwidth utilization of the switching bus value occurred.")
_Cc6kxbarIntBusObjects_ObjectIdentity = ObjectIdentity
cc6kxbarIntBusObjects = _Cc6kxbarIntBusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 5)
)


class _Cc6kxbarIntBusNotifEnable_Type(Bits):
    """Custom type cc6kxbarIntBusNotifEnable based on Bits"""
    namedValues = NamedValues(
        *(("intBusCRCErrExcd", 0),
          ("intBusCRCErrRcvrd", 1))
    )

_Cc6kxbarIntBusNotifEnable_Type.__name__ = "Bits"
_Cc6kxbarIntBusNotifEnable_Object = MibScalar
cc6kxbarIntBusNotifEnable = _Cc6kxbarIntBusNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 5, 1),
    _Cc6kxbarIntBusNotifEnable_Type()
)
cc6kxbarIntBusNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarIntBusNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarIntBusNotifEnable.setDescription("Indicates whether the generation of a specified notification for internal bus is enabled or not. If a bit corresponding to a notification is set to 1, then that notification can be generated. intBusCRCErrExcd -- the cc6kxbarIntBusCRCErrExcdNotif notification. intBusCRCErrRcvrd -- the cc6kxbarIntBusCRCErrRcvrdNotif notification.")
_Cc6kxbarIntBusCRCErrTable_Object = MibTable
cc6kxbarIntBusCRCErrTable = _Cc6kxbarIntBusCRCErrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrTable.setDescription("A table containing internal bus CRC error information on a list of physical entities (such as modules).")
_Cc6kxbarIntBusCRCErrEntry_Object = MibTableRow
cc6kxbarIntBusCRCErrEntry = _Cc6kxbarIntBusCRCErrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 5, 2, 1)
)
cc6kxbarIntBusCRCErrEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrEntry.setDescription("An entry containing internal bus CRC error information on a physical entity (such as a module).")
_Cc6kxbarIntBusCRCErrExcdStatus_Type = TruthValue
_Cc6kxbarIntBusCRCErrExcdStatus_Object = MibTableColumn
cc6kxbarIntBusCRCErrExcdStatus = _Cc6kxbarIntBusCRCErrExcdStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 5, 2, 1, 1),
    _Cc6kxbarIntBusCRCErrExcdStatus_Type()
)
cc6kxbarIntBusCRCErrExcdStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrExcdStatus.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrExcdStatus.setDescription("Indicates whether the internal bus CRC error on a physical entity is currently exceeding the fatal threshold or not.")
_Cc6kxbarIntBusCRCErrExcdCount_Type = Unsigned32
_Cc6kxbarIntBusCRCErrExcdCount_Object = MibTableColumn
cc6kxbarIntBusCRCErrExcdCount = _Cc6kxbarIntBusCRCErrExcdCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 5, 2, 1, 2),
    _Cc6kxbarIntBusCRCErrExcdCount_Type()
)
cc6kxbarIntBusCRCErrExcdCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrExcdCount.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrExcdCount.setDescription("Indicates the number of times the internal bus CRC error on a physical entity has exceeded the fatal threshold.")
_Cc6kxbarFlowCtrlObjects_ObjectIdentity = ObjectIdentity
cc6kxbarFlowCtrlObjects = _Cc6kxbarFlowCtrlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 6)
)


class _Cc6kxbarFlowCtrlNotifEnable_Type(Bits):
    """Custom type cc6kxbarFlowCtrlNotifEnable based on Bits"""
    namedValues = NamedValues(
        ("busThreshExcd", 0)
    )

_Cc6kxbarFlowCtrlNotifEnable_Type.__name__ = "Bits"
_Cc6kxbarFlowCtrlNotifEnable_Object = MibScalar
cc6kxbarFlowCtrlNotifEnable = _Cc6kxbarFlowCtrlNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 6, 1),
    _Cc6kxbarFlowCtrlNotifEnable_Type()
)
cc6kxbarFlowCtrlNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlNotifEnable.setDescription("Specifies whether the generation of a specified notification for flow control feature is enabled or not. If a bit corresponding to a notification is set to one, then that notification can be generated. busThreshExcd -- the cc6kxbarFlowCtrlBusThrExcdNotif notification.")


class _Cc6kxbarFlowCtrlBusFIFOThrMode_Type(Integer32):
    """Custom type cc6kxbarFlowCtrlBusFIFOThrMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("off", 1),
          ("on", 2),
          ("auto", 3))
    )


_Cc6kxbarFlowCtrlBusFIFOThrMode_Type.__name__ = "Integer32"
_Cc6kxbarFlowCtrlBusFIFOThrMode_Object = MibScalar
cc6kxbarFlowCtrlBusFIFOThrMode = _Cc6kxbarFlowCtrlBusFIFOThrMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 6, 2),
    _Cc6kxbarFlowCtrlBusFIFOThrMode_Type()
)
cc6kxbarFlowCtrlBusFIFOThrMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusFIFOThrMode.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusFIFOThrMode.setDescription("Specifies the mode configuration of the system bus flow control FIFO threshold. off -- the flow control FIFO threshold is set to the original value defined by the system. on -- the flow control FIFO threshold is set to the lower value defined by the system. auto -- the system starts monitoring the system bus flow control FIFO threshold and will change the flow control FIFO threshold from the original value to the lower value when the system detects the first occurrence of the threshold exceeding on a physical entity (such as a module) over the system allowed limit.")


class _Cc6kxbarFlowCtrlBusFIFOThrValue_Type(Integer32):
    """Custom type cc6kxbarFlowCtrlBusFIFOThrValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("original", 1),
          ("lower", 2))
    )


_Cc6kxbarFlowCtrlBusFIFOThrValue_Type.__name__ = "Integer32"
_Cc6kxbarFlowCtrlBusFIFOThrValue_Object = MibScalar
cc6kxbarFlowCtrlBusFIFOThrValue = _Cc6kxbarFlowCtrlBusFIFOThrValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 6, 3),
    _Cc6kxbarFlowCtrlBusFIFOThrValue_Type()
)
cc6kxbarFlowCtrlBusFIFOThrValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusFIFOThrValue.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusFIFOThrValue.setDescription("Indicates the current value of the system bus flow control FIFO threshold, whether it is the original value or the lower value.")
_Cc6kxbarFlowCtrlBusFIFOTransTime_Type = TimeStamp
_Cc6kxbarFlowCtrlBusFIFOTransTime_Object = MibScalar
cc6kxbarFlowCtrlBusFIFOTransTime = _Cc6kxbarFlowCtrlBusFIFOTransTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 6, 4),
    _Cc6kxbarFlowCtrlBusFIFOTransTime_Type()
)
cc6kxbarFlowCtrlBusFIFOTransTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusFIFOTransTime.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusFIFOTransTime.setDescription("Indicates the value of sysUpTime at the time that the system bus flow control FIFO threshold is transitioned to lower value when the object value of cc6kxbarFlowCtrlBusFIFOThrValue is 'lower'. This object will take on the value of zero when the object value of cc6kxbarFlowCtrlBusFIFOThrValue is 'original'.")
_Cc6kxbarSystemCapacityObjects_ObjectIdentity = ObjectIdentity
cc6kxbarSystemCapacityObjects = _Cc6kxbarSystemCapacityObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 7)
)


class _Cc6kxbarSysCapPfcOperMode_Type(Integer32):
    """Custom type cc6kxbarSysCapPfcOperMode based on Integer32"""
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
              12)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("pfc3a", 2),
          ("pfc3b", 3),
          ("pfc3bxl", 4),
          ("pfc3cst1", 5),
          ("pfc3cxlst1", 6),
          ("pfc3c", 7),
          ("pfc3cxl", 8),
          ("pfc4", 9),
          ("pfc4xl", 10),
          ("pfc4xxl", 11),
          ("pfc4lite", 12))
    )


_Cc6kxbarSysCapPfcOperMode_Type.__name__ = "Integer32"
_Cc6kxbarSysCapPfcOperMode_Object = MibScalar
cc6kxbarSysCapPfcOperMode = _Cc6kxbarSysCapPfcOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 7, 1),
    _Cc6kxbarSysCapPfcOperMode_Type()
)
cc6kxbarSysCapPfcOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSysCapPfcOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSysCapPfcOperMode.setDescription("Indicates the operating mode of the policy feature card (PFC). unknown -- unknown. pfc3a -- Policy feature card 3A. pfc3b -- Policy feature card 3B. pfc3bxl -- Policy feature card 3B XL. pfc3cst1 -- Policy feature card 3C ST1. pfc3cxlst1 -- Policy feature card 3C XL ST1. pfc3c -- Policy feature card 3C. pfc3cxl -- Policy feature card 3C XL. pfc4 -- Policy feature card 4. pfc4xl -- Policy feature card 4 XL. pfc4xxl -- Policy feature card 4 XXL. pfc4lite -- Policy feature card 4 Lite.")
_Cc6kxbarSysCapSwitchResTable_Object = MibTable
cc6kxbarSysCapSwitchResTable = _Cc6kxbarSysCapSwitchResTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResTable.setDescription("A cc6kxbarSysCapSwitchResTable entry lists the capacity information of the switching resources for ENTITY-MIB entPhysicalTable entries of manageable components with type entPhysicalClass module(9).")
_Cc6kxbarSysCapSwitchResEntry_Object = MibTableRow
cc6kxbarSysCapSwitchResEntry = _Cc6kxbarSysCapSwitchResEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 7, 2, 1)
)
cc6kxbarSysCapSwitchResEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResEntry.setDescription("A cc6kxbarSysCapSwitchResEntry entry lists the capacity information of the switching resources for ENTITY-MIB entPhysicalTable entries of manageable components with type entPhysicalClass module(9). Entries are created by the agent at the system power-up or module insertion. Entries are deleted by the agent upon module removal.")


class _Cc6kxbarSysCapSwitchResSeries_Type(Integer32):
    """Custom type cc6kxbarSysCapSwitchResSeries based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("supervisor", 2),
          ("classic", 3),
          ("fabric", 4),
          ("dcef720", 5),
          ("cef720", 6),
          ("dcef256", 7),
          ("cef256", 8))
    )


_Cc6kxbarSysCapSwitchResSeries_Type.__name__ = "Integer32"
_Cc6kxbarSysCapSwitchResSeries_Object = MibTableColumn
cc6kxbarSysCapSwitchResSeries = _Cc6kxbarSysCapSwitchResSeries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 7, 2, 1, 1),
    _Cc6kxbarSysCapSwitchResSeries_Type()
)
cc6kxbarSysCapSwitchResSeries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResSeries.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResSeries.setDescription("Indicates the module series for traffic forwarding options. unknown -- unknown. supervisor -- supervisor module. classic -- classic module. fabric -- fabric module. dcef720 -- dCEF720 module. cef720 -- CEF720 module. dcef256 -- dCEF256 module. cef256 -- CEF256 module.")


class _Cc6kxbarSysCapSwitchResCefMode_Type(Integer32):
    """Custom type cc6kxbarSysCapSwitchResCefMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("dcef", 2),
          ("cef", 3))
    )


_Cc6kxbarSysCapSwitchResCefMode_Type.__name__ = "Integer32"
_Cc6kxbarSysCapSwitchResCefMode_Object = MibTableColumn
cc6kxbarSysCapSwitchResCefMode = _Cc6kxbarSysCapSwitchResCefMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 7, 2, 1, 2),
    _Cc6kxbarSysCapSwitchResCefMode_Type()
)
cc6kxbarSysCapSwitchResCefMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResCefMode.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResCefMode.setDescription("Indicates the Cisco Express Forwarding (CEF) mode of the module. notApplicable -- not applicable for this module. dcef -- distributed CEF. cef -- CEF.")
_Cc6kxbarErrorRecoveryObjects_ObjectIdentity = ObjectIdentity
cc6kxbarErrorRecoveryObjects = _Cc6kxbarErrorRecoveryObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 8)
)


class _Cc6kxbarErrRcvryThreshLink_Type(Unsigned32):
    """Custom type cc6kxbarErrRcvryThreshLink based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarErrRcvryThreshLink_Type.__name__ = "Unsigned32"
_Cc6kxbarErrRcvryThreshLink_Object = MibScalar
cc6kxbarErrRcvryThreshLink = _Cc6kxbarErrRcvryThreshLink_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 8, 1),
    _Cc6kxbarErrRcvryThreshLink_Type()
)
cc6kxbarErrRcvryThreshLink.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryThreshLink.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryThreshLink.setDescription("Specifies the threshold on fabric link errors occurring in a channel for the fabric error recovery feature.")


class _Cc6kxbarErrRcvryThreshPersLink_Type(Unsigned32):
    """Custom type cc6kxbarErrRcvryThreshPersLink based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarErrRcvryThreshPersLink_Type.__name__ = "Unsigned32"
_Cc6kxbarErrRcvryThreshPersLink_Object = MibScalar
cc6kxbarErrRcvryThreshPersLink = _Cc6kxbarErrRcvryThreshPersLink_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 8, 2),
    _Cc6kxbarErrRcvryThreshPersLink_Type()
)
cc6kxbarErrRcvryThreshPersLink.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryThreshPersLink.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryThreshPersLink.setDescription("Specifies the threshold on persistent fabric link errors occurring in a channel for the fabric error recovery feature.")
_Cc6kxbarErrRcvrySwitchoverEnable_Type = TruthValue
_Cc6kxbarErrRcvrySwitchoverEnable_Object = MibScalar
cc6kxbarErrRcvrySwitchoverEnable = _Cc6kxbarErrRcvrySwitchoverEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 8, 3),
    _Cc6kxbarErrRcvrySwitchoverEnable_Type()
)
cc6kxbarErrRcvrySwitchoverEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvrySwitchoverEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvrySwitchoverEnable.setDescription("Specifies whether the switchover to the standby fabric module is enabled or not on the detection of excessive fabric link errors occurring in a channel for the fabric error recovery feature.")
_Cc6kxbarErrRcvryPersLinkResync_Type = TruthValue
_Cc6kxbarErrRcvryPersLinkResync_Object = MibScalar
cc6kxbarErrRcvryPersLinkResync = _Cc6kxbarErrRcvryPersLinkResync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 8, 4),
    _Cc6kxbarErrRcvryPersLinkResync_Type()
)
cc6kxbarErrRcvryPersLinkResync.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryPersLinkResync.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryPersLinkResync.setDescription("Specifies whether the system will resync the channel or not on the detection of excessive persistent fabric link errors in a channel for the fabric error recovery feature.")


class _Cc6kxbarErrRcvryChResyncCount_Type(Unsigned32):
    """Custom type cc6kxbarErrRcvryChResyncCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarErrRcvryChResyncCount_Type.__name__ = "Unsigned32"
_Cc6kxbarErrRcvryChResyncCount_Object = MibScalar
cc6kxbarErrRcvryChResyncCount = _Cc6kxbarErrRcvryChResyncCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 8, 5),
    _Cc6kxbarErrRcvryChResyncCount_Type()
)
cc6kxbarErrRcvryChResyncCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryChResyncCount.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryChResyncCount.setDescription("Specifies the consecutive number of times of channel resync within the time interval as specified by cc6kxbarErrRcvryChResyncInterval, over which the channel resync is considered as failure for the fabric error recovery feature.")


class _Cc6kxbarErrRcvryChResyncInterval_Type(Unsigned32):
    """Custom type cc6kxbarErrRcvryChResyncInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarErrRcvryChResyncInterval_Type.__name__ = "Unsigned32"
_Cc6kxbarErrRcvryChResyncInterval_Object = MibScalar
cc6kxbarErrRcvryChResyncInterval = _Cc6kxbarErrRcvryChResyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 8, 6),
    _Cc6kxbarErrRcvryChResyncInterval_Type()
)
cc6kxbarErrRcvryChResyncInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryChResyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryChResyncInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryChResyncInterval.setDescription("Specifies the time interval for the consecutive counting of channel resync for the fabric error recovery feature.")
_Cc6kxbarTrafficMonitorObjects_ObjectIdentity = ObjectIdentity
cc6kxbarTrafficMonitorObjects = _Cc6kxbarTrafficMonitorObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9)
)
_Cc6kxbarTrafficMonitorSwBusObjects_ObjectIdentity = ObjectIdentity
cc6kxbarTrafficMonitorSwBusObjects = _Cc6kxbarTrafficMonitorSwBusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1)
)
_Cc6kxbarTMSwBusUtilEnable_Type = TruthValue
_Cc6kxbarTMSwBusUtilEnable_Object = MibScalar
cc6kxbarTMSwBusUtilEnable = _Cc6kxbarTMSwBusUtilEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 1),
    _Cc6kxbarTMSwBusUtilEnable_Type()
)
cc6kxbarTMSwBusUtilEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilEnable.setDescription("Specifies whether the traffic monitor feature is enabled on the switching bus or not.")


class _Cc6kxbarTMSwBusUtilInterval_Type(Unsigned32):
    """Custom type cc6kxbarTMSwBusUtilInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarTMSwBusUtilInterval_Type.__name__ = "Unsigned32"
_Cc6kxbarTMSwBusUtilInterval_Object = MibScalar
cc6kxbarTMSwBusUtilInterval = _Cc6kxbarTMSwBusUtilInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 2),
    _Cc6kxbarTMSwBusUtilInterval_Type()
)
cc6kxbarTMSwBusUtilInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilInterval.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilInterval.setDescription("Specifies the interval at the end of which the switching bus traffic utilization is compared against cc6kxbarTMSwBusUtilThreshold.")
_Cc6kxbarTMSwBusUtilThreshold_Type = Percent
_Cc6kxbarTMSwBusUtilThreshold_Object = MibScalar
cc6kxbarTMSwBusUtilThreshold = _Cc6kxbarTMSwBusUtilThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 3),
    _Cc6kxbarTMSwBusUtilThreshold_Type()
)
cc6kxbarTMSwBusUtilThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilThreshold.setDescription("Specifies the threshold of the switching bus traffic utilization.")
_Cc6kxbarTMSwBusUtilLogCount_Type = Counter32
_Cc6kxbarTMSwBusUtilLogCount_Object = MibScalar
cc6kxbarTMSwBusUtilLogCount = _Cc6kxbarTMSwBusUtilLogCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 4),
    _Cc6kxbarTMSwBusUtilLogCount_Type()
)
cc6kxbarTMSwBusUtilLogCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilLogCount.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilLogCount.setDescription("Indicates the number of times the following events are logged for the switching bus: 1. the switching bus traffic utilization has risen above the configured threshold (as specified by cc6kxbarTMSwBusUtilThreshold), or has kept staying above the configured threshold at a logging interval (as specified by cc6kxbarTMSwBusUtilLogInterval). 2. the switching bus traffic utilization has fallen below the configured threshold.")
_Cc6kxbarTMSwBusUtilLastLogTime_Type = DateAndTime
_Cc6kxbarTMSwBusUtilLastLogTime_Object = MibScalar
cc6kxbarTMSwBusUtilLastLogTime = _Cc6kxbarTMSwBusUtilLastLogTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 5),
    _Cc6kxbarTMSwBusUtilLastLogTime_Type()
)
cc6kxbarTMSwBusUtilLastLogTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilLastLogTime.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilLastLogTime.setDescription("Indicates the last logging time of the events as counted in cc6kxbarTMSwBusUtilLogCount. This object will contain 0-1-1,00:00:00.0 when the value of cc6kxbarTMSwBusUtilLogCount is zero.")


class _Cc6kxbarTMSwBusUtilLogInterval_Type(Unsigned32):
    """Custom type cc6kxbarTMSwBusUtilLogInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarTMSwBusUtilLogInterval_Type.__name__ = "Unsigned32"
_Cc6kxbarTMSwBusUtilLogInterval_Object = MibScalar
cc6kxbarTMSwBusUtilLogInterval = _Cc6kxbarTMSwBusUtilLogInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 6),
    _Cc6kxbarTMSwBusUtilLogInterval_Type()
)
cc6kxbarTMSwBusUtilLogInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilLogInterval.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilLogInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilLogInterval.setDescription("Specifies the logging interval if the switching bus traffic utilization keeps staying above the cc6kxbarTMSwBusUtilThreshold.")
_Cc6kxbarTMSwBusUtilUtilization_Type = Percent
_Cc6kxbarTMSwBusUtilUtilization_Object = MibScalar
cc6kxbarTMSwBusUtilUtilization = _Cc6kxbarTMSwBusUtilUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 7),
    _Cc6kxbarTMSwBusUtilUtilization_Type()
)
cc6kxbarTMSwBusUtilUtilization.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilUtilization.setDescription("The switching bus traffic utilization included in the notification currently being sent.")
_Cc6kxbarTMSwBusUtilNotifEnable_Type = TruthValue
_Cc6kxbarTMSwBusUtilNotifEnable_Object = MibScalar
cc6kxbarTMSwBusUtilNotifEnable = _Cc6kxbarTMSwBusUtilNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 1, 8),
    _Cc6kxbarTMSwBusUtilNotifEnable_Type()
)
cc6kxbarTMSwBusUtilNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifEnable.setDescription("Specifies whether the generation of c6kxbarTMSwBusUtilAboveNotif and c6kxbarTMSwBusUtilBelowNotif notifications is enabled or not. When this object is 'true', the generation of cc6kxbarTMSwBusUtilAboveNotif and c6kxbarTMSwBusUtilBelowNotif notifications is enabled. When this object is 'false', the generation of cc6kxbarTMSwBusUtilAboveNotif and c6kxbarTMSwBusUtilBelowNotif notifications is disabled.")
_Cc6kxbarTrafficMonitorChObjects_ObjectIdentity = ObjectIdentity
cc6kxbarTrafficMonitorChObjects = _Cc6kxbarTrafficMonitorChObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2)
)
_Cc6kxbarTMChUtilTable_Object = MibTable
cc6kxbarTMChUtilTable = _Cc6kxbarTMChUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1)
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilTable.setDescription("cc6kxbarTrafficMntrChUtilTable provides the information on the traffic utilization of each fabric channel associated with each module slot for a given traffic direction in the chassis.")
_Cc6kxbarTMChUtilEntry_Object = MibTableRow
cc6kxbarTMChUtilEntry = _Cc6kxbarTMChUtilEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1)
)
cc6kxbarTMChUtilEntry.setIndexNames(
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilModule"),
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilChannel"),
    (0, "CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilDirection"),
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilEntry.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilEntry.setDescription("An entry in cc6kxbarTMChUtilTable. Each traffic direction for each fabric channel associated with each module slot in the chassis will have an entry in this table.")
_Cc6kxbarTMChUtilModule_Type = ModuleSlotNumber
_Cc6kxbarTMChUtilModule_Object = MibTableColumn
cc6kxbarTMChUtilModule = _Cc6kxbarTMChUtilModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 1),
    _Cc6kxbarTMChUtilModule_Type()
)
cc6kxbarTMChUtilModule.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilModule.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilModule.setDescription("Indicates the module slot number in the chassis.")
_Cc6kxbarTMChUtilChannel_Type = FabricChannelNumber
_Cc6kxbarTMChUtilChannel_Object = MibTableColumn
cc6kxbarTMChUtilChannel = _Cc6kxbarTMChUtilChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 2),
    _Cc6kxbarTMChUtilChannel_Type()
)
cc6kxbarTMChUtilChannel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilChannel.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilChannel.setDescription("Indicates the fabric channel number associated with the corresponding cc6kxbarTMChUtilModule.")


class _Cc6kxbarTMChUtilDirection_Type(Integer32):
    """Custom type cc6kxbarTMChUtilDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ingress", 1),
          ("egress", 2))
    )


_Cc6kxbarTMChUtilDirection_Type.__name__ = "Integer32"
_Cc6kxbarTMChUtilDirection_Object = MibTableColumn
cc6kxbarTMChUtilDirection = _Cc6kxbarTMChUtilDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 3),
    _Cc6kxbarTMChUtilDirection_Type()
)
cc6kxbarTMChUtilDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilDirection.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilDirection.setDescription("Indicates the direction of traffic to be monitored.")
_Cc6kxbarTMChUtilEnable_Type = TruthValue
_Cc6kxbarTMChUtilEnable_Object = MibTableColumn
cc6kxbarTMChUtilEnable = _Cc6kxbarTMChUtilEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 4),
    _Cc6kxbarTMChUtilEnable_Type()
)
cc6kxbarTMChUtilEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilEnable.setDescription("Specifies whether the traffic monitor feature is enabled on a fabric channel for a given traffic direction or not.")


class _Cc6kxbarTMChUtilInterval_Type(Unsigned32):
    """Custom type cc6kxbarTMChUtilInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarTMChUtilInterval_Type.__name__ = "Unsigned32"
_Cc6kxbarTMChUtilInterval_Object = MibTableColumn
cc6kxbarTMChUtilInterval = _Cc6kxbarTMChUtilInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 5),
    _Cc6kxbarTMChUtilInterval_Type()
)
cc6kxbarTMChUtilInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilInterval.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilInterval.setDescription("Specifies the interval at the end of which the traffic utilization on a fabric channel for a given traffic direction is compared against its corresponding cc6kxbarTMChUtilThreshold.")
_Cc6kxbarTMChUtilThreshold_Type = Percent
_Cc6kxbarTMChUtilThreshold_Object = MibTableColumn
cc6kxbarTMChUtilThreshold = _Cc6kxbarTMChUtilThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 6),
    _Cc6kxbarTMChUtilThreshold_Type()
)
cc6kxbarTMChUtilThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilThreshold.setDescription("Specifies the threshold of the traffic utilization on a fabric channel for a given traffic direction.")
_Cc6kxbarTMChUtilLogCount_Type = Counter32
_Cc6kxbarTMChUtilLogCount_Object = MibTableColumn
cc6kxbarTMChUtilLogCount = _Cc6kxbarTMChUtilLogCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 7),
    _Cc6kxbarTMChUtilLogCount_Type()
)
cc6kxbarTMChUtilLogCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilLogCount.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilLogCount.setDescription("Indicates the number of times the following events are logged on a fabric channel for a given direction. 1. the traffic utilization on a fabric channel for a given traffic direction has risen above its corresponding configured threshold (as specified by cc6kxbarTMChUtilThreshold), or has kept staying above the configured threshold at a logging interval (as specified by cc6kxbarTMChUtilLogInterval). 2. the traffic utilization on a fabric channel for a given traffic direction has fallen below its corresponding configured threshold.")
_Cc6kxbarTMChUtilLastLogTime_Type = DateAndTime
_Cc6kxbarTMChUtilLastLogTime_Object = MibTableColumn
cc6kxbarTMChUtilLastLogTime = _Cc6kxbarTMChUtilLastLogTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 1, 1, 8),
    _Cc6kxbarTMChUtilLastLogTime_Type()
)
cc6kxbarTMChUtilLastLogTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilLastLogTime.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilLastLogTime.setDescription("Indicates the last logging time of the events as counted in the corresponding cc6kxbarTMChUtilLogCount on a fabric channel for a given traffic direction. This object will contain 0-1-1,00:00:00.0 when the corresponding cc6kxbarTMChUtilLogCount is zero.")


class _Cc6kxbarTMChUtilLogInterval_Type(Unsigned32):
    """Custom type cc6kxbarTMChUtilLogInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_Cc6kxbarTMChUtilLogInterval_Type.__name__ = "Unsigned32"
_Cc6kxbarTMChUtilLogInterval_Object = MibScalar
cc6kxbarTMChUtilLogInterval = _Cc6kxbarTMChUtilLogInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 2),
    _Cc6kxbarTMChUtilLogInterval_Type()
)
cc6kxbarTMChUtilLogInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilLogInterval.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilLogInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilLogInterval.setDescription("Specifies the logging interval if the traffic utilization for a fabric channel on a given traffic direction keeps staying above its corresponding cc6kxbarTMChUtilThreshold.")
_Cc6kxbarTMChUtilUtilization_Type = Percent
_Cc6kxbarTMChUtilUtilization_Object = MibScalar
cc6kxbarTMChUtilUtilization = _Cc6kxbarTMChUtilUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 3),
    _Cc6kxbarTMChUtilUtilization_Type()
)
cc6kxbarTMChUtilUtilization.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilUtilization.setDescription("The traffic utilization on a fabric channel for a given traffic direction included in the notification currently being sent.")
_Cc6kxbarTMChUtilNotifEnable_Type = TruthValue
_Cc6kxbarTMChUtilNotifEnable_Object = MibScalar
cc6kxbarTMChUtilNotifEnable = _Cc6kxbarTMChUtilNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 1, 9, 2, 4),
    _Cc6kxbarTMChUtilNotifEnable_Type()
)
cc6kxbarTMChUtilNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifEnable.setDescription("Specifies whether the generation of cc6kxbarTMChUtilAboveNotif and cc6kxbarTMChUtilBelowNotif notifications is enabled or not. When this object is 'true', the generation of cc6kxbarTMChUtilAboveNotif and cc6kxbarTMChUtilBelowNotif notifications is enabled. When this object is 'false', the generation of cc6kxbarTMChUtilAboveNotif and cc6kxbarTMChUtilBelowNotif notifications is disabled.")
_Cc6kxbarMIBConformance_ObjectIdentity = ObjectIdentity
cc6kxbarMIBConformance = _Cc6kxbarMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3)
)
_Cc6kxbarMIBCompliances_ObjectIdentity = ObjectIdentity
cc6kxbarMIBCompliances = _Cc6kxbarMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1)
)
_Cc6kxbarMIBGroups_ObjectIdentity = ObjectIdentity
cc6kxbarMIBGroups = _Cc6kxbarMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2)
)

# Managed Objects groups

cc6kxbarModuleStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 1)
)
cc6kxbarModuleStatusGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerMaxSize"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerBanner"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedModeAllowed"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarMinFabricPresent"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFabricActiveSlot"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFabricBackupSlot"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleModeSwitchingMode"))
)
if mibBuilder.loadTexts:
    cc6kxbarModuleStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cc6kxbarModuleStatusGroup.setDescription("A collection of objects providing configuration and operation of the crossbar switching fabric module and switching capable module. cc6kxbarModuleStatusGroup object is superseded by cc6kxbarModuleStatusGroupVer1.")

cc6kxbarChannelStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 2)
)
cc6kxbarChannelStatusGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleChannelModStatus"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleChannelFabStatus"))
)
if mibBuilder.loadTexts:
    cc6kxbarChannelStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarChannelStatusGroup.setDescription("A collection of objects providing status and configuration of the fabric channel.")

cc6kxbarChannelStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 3)
)
cc6kxbarChannelStatisticsGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsInErrors"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsOutErrors"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsOutDropped"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsInUtil"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsOutUtil"))
)
if mibBuilder.loadTexts:
    cc6kxbarChannelStatisticsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cc6kxbarChannelStatisticsGroup.setDescription("A collection of objects providing statistics for the fabric channel. cc6kxbarChannelStatisticsGroup object is superseded by cc6kxbarChannelStatisticsGroupVer1.")

cc6kxbarFallbackGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 4)
)
cc6kxbarFallbackGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackMode")
)
if mibBuilder.loadTexts:
    cc6kxbarFallbackGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFallbackGroup.setDescription("This object controls system fallback to bus-mode after loss of switching fabric module.")

cc6kxbarBusOnlyAllowedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 5)
)
cc6kxbarBusOnlyAllowedGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyModeAllowed")
)
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyAllowedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyAllowedGroup.setDescription("This object determines the value of cc6kxbarModuleModeSwitchingMode of each module.")

cc6kxbarModuleStatusGroupVer1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 6)
)
cc6kxbarModuleStatusGroupVer1.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedModeAllowed"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarMinFabricPresent"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFabricActiveSlot"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFabricBackupSlot"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleModeSwitchingMode"))
)
if mibBuilder.loadTexts:
    cc6kxbarModuleStatusGroupVer1.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarModuleStatusGroupVer1.setDescription("A collection of objects providing configuration and operation of the crossbar switching fabric module and switching capable module.")

cc6kxbarChannelStatisticsGroupVer1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 7)
)
cc6kxbarChannelStatisticsGroupVer1.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsInErrors"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsOutErrors"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsOutDropped"))
)
if mibBuilder.loadTexts:
    cc6kxbarChannelStatisticsGroupVer1.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarChannelStatisticsGroupVer1.setDescription("A collection of objects providing statistics for the fabric channel.")

cc6kxbarLcdBannerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 8)
)
cc6kxbarLcdBannerGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerMaxSize"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerBanner"))
)
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarLcdBannerGroup.setDescription("A collection of objects providing configuration of the lcd Banner of the fabric module.")

cc6kxbarChannelUtilGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 9)
)
cc6kxbarChannelUtilGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsInUtil"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsOutUtil"))
)
if mibBuilder.loadTexts:
    cc6kxbarChannelUtilGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarChannelUtilGroup.setDescription("These object determines Input and Output Utilization of the fabric channel.")

cc6kxbarChannelSpeedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 10)
)
cc6kxbarChannelSpeedGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleChannelSpeed")
)
if mibBuilder.loadTexts:
    cc6kxbarChannelSpeedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarChannelSpeedGroup.setDescription("A collection of objects providing the speed of the fabric channel.")

cc6kxbarSwBusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 11)
)
cc6kxbarSwBusGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusSwitchingStatus"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusFailureDuration"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifEnable"))
)
if mibBuilder.loadTexts:
    cc6kxbarSwBusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusGroup.setDescription("A collection of objects for the switching bus switching detection feature.")

cc6kxbarTruncatedOperGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 13)
)
cc6kxbarTruncatedOperGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedModeOper")
)
if mibBuilder.loadTexts:
    cc6kxbarTruncatedOperGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTruncatedOperGroup.setDescription("A collection of objects providing the operational truncated mode.")

cc6kxbarIntBusNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 14)
)
cc6kxbarIntBusNotifControlGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusNotifEnable")
)
if mibBuilder.loadTexts:
    cc6kxbarIntBusNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarIntBusNotifControlGroup.setDescription("A collection of objects to control the notification generation for internal bus.")

cc6kxbarIntBusCRCErrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 16)
)
cc6kxbarIntBusCRCErrGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrExcdStatus"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrExcdCount"))
)
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrGroup.setDescription("A collection of objects to indicate the internal bus CRC error information on a physical entity.")

cc6kxbarDcefOnlyModeAllowedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 17)
)
cc6kxbarDcefOnlyModeAllowedGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarDcefOnlyModeAllowed")
)
if mibBuilder.loadTexts:
    cc6kxbarDcefOnlyModeAllowedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarDcefOnlyModeAllowedGroup.setDescription("A collection of objects providing the configuration and information about the dcef only mode feature.")

cc6kxbarForceBusModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 18)
)
cc6kxbarForceBusModeGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarForceBusMode")
)
if mibBuilder.loadTexts:
    cc6kxbarForceBusModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarForceBusModeGroup.setDescription("A collection of objects providing the configuration and information about the force bus mode feature.")

cc6kxbarFlowCtrlNotifCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 19)
)
cc6kxbarFlowCtrlNotifCtrlGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlNotifEnable")
)
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlNotifCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlNotifCtrlGroup.setDescription("A collection of objects to control the notification generation for the system flow control feature.")

cc6kxbarFlowCtrlBusThreshGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 20)
)
cc6kxbarFlowCtrlBusThreshGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusFIFOThrMode"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusFIFOThrValue"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusFIFOTransTime"))
)
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusThreshGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusThreshGroup.setDescription("A collection of objects providing configuration information about the system bus flow control FIFO threshold.")

cc6kxbarBusOnlyModeOperGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 22)
)
cc6kxbarBusOnlyModeOperGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyModeOper")
)
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyModeOperGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarBusOnlyModeOperGroup.setDescription("A collection of objects providing the operational bus mode.")

cc6kxbarSysCapPfcOperModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 23)
)
cc6kxbarSysCapPfcOperModeGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapPfcOperMode")
)
if mibBuilder.loadTexts:
    cc6kxbarSysCapPfcOperModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSysCapPfcOperModeGroup.setDescription("A collection of objects providing the system information of PFC operational mode.")

cc6kxbarSysCapSwitchResGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 24)
)
cc6kxbarSysCapSwitchResGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapSwitchResSeries"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapSwitchResCefMode"))
)
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSysCapSwitchResGroup.setDescription("A collection of objects providing the capacity information of switching resources in the system.")

cc6kxbarChannelUtilGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 25)
)
cc6kxbarChannelUtilGroup1.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsPeakInUtil"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsPeakTmInUtil"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsPeakOutUtil"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsPeakTmOutUtil"))
)
if mibBuilder.loadTexts:
    cc6kxbarChannelUtilGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarChannelUtilGroup1.setDescription("A collection of objects providing the information about peak input and output utilization of a specific fabric channel on a specific module.")

cc6kxbarSwBusGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 26)
)
cc6kxbarSwBusGroup1.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusUtilization"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusPeakUtilization"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusPeakTimeUtil"))
)
if mibBuilder.loadTexts:
    cc6kxbarSwBusGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarSwBusGroup1.setDescription("A collection of objects providing the information about switching bus utilization.")

cc6kxbarErrorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 27)
)
cc6kxbarErrorGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorModuleCrc"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorModuleHbeat"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorModuleSync"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorModuleDDRSync"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorChannelSync"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorChannelBuffer"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorChannelTimeout"))
)
if mibBuilder.loadTexts:
    cc6kxbarErrorGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrorGroup.setDescription("A collection of objects providing error statistics for a specific fabric channel on a specific module.")

cc6kxbarErrRcvryThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 28)
)
cc6kxbarErrRcvryThresholdGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryThreshLink"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryThreshPersLink"))
)
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryThresholdGroup.setDescription("A collection of objects providing the configuration of thresholds on fabric link errors for the fabric error recovery feature.")

cc6kxbarErrRcvrySwitchoverGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 29)
)
cc6kxbarErrRcvrySwitchoverGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvrySwitchoverEnable")
)
if mibBuilder.loadTexts:
    cc6kxbarErrRcvrySwitchoverGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvrySwitchoverGroup.setDescription("A collection of objects providing the configuration of fabric switchover on excessive fabric link errors for the fabric error recovery feature.")

cc6kxbarErrRcvryPersLinkResGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 30)
)
cc6kxbarErrRcvryPersLinkResGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryPersLinkResync")
)
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryPersLinkResGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryPersLinkResGroup.setDescription("A collection of objects providing the configuration of channel resync on excessive persistent fabric link errors for the fabric error recovery feature.")

cc6kxbarErrRcvryChResyncGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 31)
)
cc6kxbarErrRcvryChResyncGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryChResyncCount"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryChResyncInterval"))
)
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryChResyncGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarErrRcvryChResyncGroup.setDescription("A collection of objects providing the configuration for channel resync threshold for the fabric error recovery feature.")

cc6kxbarTMSwBusUtilGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 32)
)
cc6kxbarTMSwBusUtilGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilEnable"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilInterval"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilThreshold"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilLogCount"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilLastLogTime"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilLogInterval"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilGroup.setDescription("A collection of objects providing configuration information for traffic monitor feature on the switching bus.")

cc6kxbarTMSwBusUtilNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 33)
)
cc6kxbarTMSwBusUtilNotifControlGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilNotifEnable")
)
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifControlGroup.setDescription("A collection of objects to control the traffic monitor notification generation on the switching bus.")

cc6kxbarTMSwBusUtilNotifObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 34)
)
cc6kxbarTMSwBusUtilNotifObjectGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilUtilization")
)
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifObjectGroup.setDescription("A collection of objects included in the traffic monitor notifications on the switching bus.")

cc6kxbarTMChUtilGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 36)
)
cc6kxbarTMChUtilGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilEnable"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilInterval"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilThreshold"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilLogCount"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilLastLogTime"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilLogInterval"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilGroup.setDescription("A collection of objects providing the configuration information for traffic monitor feature on fabric channels.")

cc6kxbarTMChUtilNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 37)
)
cc6kxbarTMChUtilNotifControlGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilNotifEnable")
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifControlGroup.setDescription("A collection of objects to control the traffic monitor notification generation on fabric channels.")

cc6kxbarTMChUtilNotifObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 38)
)
cc6kxbarTMChUtilNotifObjectGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilUtilization")
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifObjectGroup.setDescription("A collection of objects included in the traffic monitor notifications on fabric channels.")

cc6kxbarStatisticsLbusDropGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 40)
)
cc6kxbarStatisticsLbusDropGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsLbusDrops")
)
if mibBuilder.loadTexts:
    cc6kxbarStatisticsLbusDropGroup.setStatus("current")
if mibBuilder.loadTexts:
    cc6kxbarStatisticsLbusDropGroup.setDescription("A collection of objects providing information for local bus drop packets statistics.")


# Notification objects

cc6kxbarSwBusStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 1)
)
cc6kxbarSwBusStatusChangeNotif.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusSwitchingStatus"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusFailureDuration"))
)
if mibBuilder.loadTexts:
    cc6kxbarSwBusStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarSwBusStatusChangeNotif.setDescription("A cc6kxbarSwBusStatusChangeNotif notification is sent by the device when there is change in switching status of the switching bus as monitored by cc6kxbarSwBusSwitchingStatus.")

cc6kxbarIntBusCRCErrExcdNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 2)
)
cc6kxbarIntBusCRCErrExcdNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalVendorType"))
)
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrExcdNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrExcdNotif.setDescription("A cc6kxbarIntBusCRCThreshExcdNotif notification is sent by the system when the system has detected that the internal bus CRC error on a physical entity (such as a module) as specified by entPhysicalName has exceeded the fatal threshold.")

cc6kxbarIntBusCRCErrRcvrdNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 3)
)
cc6kxbarIntBusCRCErrRcvrdNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalVendorType"))
)
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrRcvrdNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrRcvrdNotif.setDescription("A cc6kxbarIntBusCRCErrRcvrdNotif notification is sent by the system when the system has recovered as the internal bus CRC error on a physical entity (such as a module) as specified by entPhysicalName has fallen below the normal threshold.")

cc6kxbarFlowCtrlBusThrExcdNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 4)
)
cc6kxbarFlowCtrlBusThrExcdNotif.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalVendorType"))
)
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusThrExcdNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusThrExcdNotif.setDescription("A cc6kxbarFlowCtrlBusThrExcdNotif notification is sent by the system when the system detects the first occurrence of the system bus flow control FIFO threshold exceeding on a physical entity (such as a module) over the system allowed limit when the object value of cc6kxbarFlowCtrlBusFIFOThrMode is 'auto'.")

cc6kxbarTMSwBusUtilAboveNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 5)
)
cc6kxbarTMSwBusUtilAboveNotif.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilUtilization"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilThreshold"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilInterval"),
        ("ENTITY-MIB", "entPhysicalDescr"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilAboveNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilAboveNotif.setDescription("This notification is sent when the switching bus traffic utilization has risen above the configured threshold (as specified by cc6kxbarTMSwBusUtilThreshold), or has kept staying above the configured threshold at a logging interval (as specified by cc6kxbarTMSwBusUtilLogInterval). The varbind entPhysicalDescr specifies the physical entity (such as chassis) for which the cc6kxbarTMSwBusUtilAboveNotif is sent.")

cc6kxbarTMSwBusUtilBelowNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 6)
)
cc6kxbarTMSwBusUtilBelowNotif.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilUtilization"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilThreshold"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilInterval"),
        ("ENTITY-MIB", "entPhysicalDescr"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilBelowNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilBelowNotif.setDescription("This notification is sent when the switching bus traffic utilization has fallen below the configured threshold (as specified by cc6kxbarTMSwBusUtilThreshold). The varbind entPhysicalDescr specifies the physical entity (such as chassis) for which the cc6kxbarTMSwBusUtilBelowNotif is sent.")

cc6kxbarTMChUtilAboveNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 7)
)
cc6kxbarTMChUtilAboveNotif.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilUtilization"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilThreshold"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilInterval"),
        ("ENTITY-MIB", "entPhysicalDescr"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilAboveNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilAboveNotif.setDescription("This notification is sent when the traffic utilization on a fabric channel for a given traffic direction has risen above its corresponding configured threshold (as specified by cc6kxbarTMChUtilThreshold), or has kept staying above the configured threshold at a logging interval (as specified by cc6kxbarTMChUtilLogInterval). The varbind entPhysicalDescr specifies the physical entity (such as chassis) for which the cc6kxbarTMChUtilAboveNotif is sent.")

cc6kxbarTMChUtilBelowNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 0, 8)
)
cc6kxbarTMChUtilBelowNotif.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilUtilization"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilThreshold"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilInterval"),
        ("ENTITY-MIB", "entPhysicalDescr"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilBelowNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilBelowNotif.setDescription("This notification is sent when the traffic utilization on a fabric channel for a given traffic direction has fallen below its corresponding configured threshold (as specified by cc6kxbarTMChUtilThreshold). The varbind entPhysicalDescr specifies the physical entity (such as chassis) for which the cc6kxbarTMChUtilBelowNotif is sent.")


# Notifications groups

cc6kxbarSwBusNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 12)
)
cc6kxbarSwBusNotifGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusStatusChangeNotif")
)
if mibBuilder.loadTexts:
    cc6kxbarSwBusNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarSwBusNotifGroup.setDescription("A collection of notifications for the switching bus switching detection feature.")

cc6kxbarIntBusCRCErrNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 15)
)
cc6kxbarIntBusCRCErrNotifGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrExcdNotif"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrRcvrdNotif"))
)
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarIntBusCRCErrNotifGroup.setDescription("A collection of notifications for the internal bus CRC error.")

cc6kxbarFlowCtrlBusThrNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 21)
)
cc6kxbarFlowCtrlBusThrNotifGroup.setObjects(
    ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThrExcdNotif")
)
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusThrNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarFlowCtrlBusThrNotifGroup.setDescription("A collection of notifications for the system bus flow control FIFO threshold exceeding.")

cc6kxbarTMSwBusUtilNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 35)
)
cc6kxbarTMSwBusUtilNotifGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilAboveNotif"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilBelowNotif"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarTMSwBusUtilNotifGroup.setDescription("A collection of traffic monitor notifications on the switching bus.")

cc6kxbarTMChUtilNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 2, 39)
)
cc6kxbarTMChUtilNotifGroup.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilAboveNotif"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilBelowNotif"))
)
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarTMChUtilNotifGroup.setDescription("A collection of traffic monitor notifications on fabric channels.")


# Agent capabilities


# Module compliance

cc6kxbarMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 2)
)
cc6kxbarMIBCompliance.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBCompliance.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 3)
)
cc6kxbarMIBComplianceVer1.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer1.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 4)
)
cc6kxbarMIBComplianceVer2.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedOperGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer2.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 5)
)
cc6kxbarMIBComplianceVer3.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrNotifGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer3.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 6)
)
cc6kxbarMIBComplianceVer4.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer4.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 7)
)
cc6kxbarMIBComplianceVer5.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarDcefOnlyModeAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarForceBusModeGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlNotifCtrlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThreshGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyModeOperGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer5.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 8)
)
cc6kxbarMIBComplianceVer6.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarDcefOnlyModeAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarForceBusModeGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlNotifCtrlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThreshGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyModeOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapPfcOperModeGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapSwitchResGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryThresholdGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvrySwitchoverGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer6.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 9)
)
cc6kxbarMIBComplianceVer7.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarDcefOnlyModeAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarForceBusModeGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlNotifCtrlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThreshGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyModeOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapPfcOperModeGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapSwitchResGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryThresholdGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvrySwitchoverGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryPersLinkResGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryChResyncGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilNotifObjectGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilNotifObjectGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilNotifGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer7.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")

cc6kxbarMIBComplianceVer8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 217, 3, 1, 10)
)
cc6kxbarMIBComplianceVer8.setObjects(
      *(("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarModuleStatusGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelStatisticsGroupVer1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFallbackGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarLcdBannerGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelSpeedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTruncatedOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarIntBusCRCErrGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarDcefOnlyModeAllowedGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarForceBusModeGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlNotifCtrlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThreshGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarFlowCtrlBusThrNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarBusOnlyModeOperGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapPfcOperModeGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSysCapSwitchResGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarChannelUtilGroup1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarSwBusGroup1"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrorGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryThresholdGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvrySwitchoverGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryPersLinkResGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarErrRcvryChResyncGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilNotifObjectGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMSwBusUtilNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilNotifControlGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilNotifObjectGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarTMChUtilNotifGroup"),
        ("CISCO-CAT6K-CROSSBAR-MIB", "cc6kxbarStatisticsLbusDropGroup"))
)
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer8.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cc6kxbarMIBComplianceVer8.setDescription("The compliance statement for the CISCO-CAT6K-CROSSBAR-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CAT6K-CROSSBAR-MIB",
    **{"ModuleSlotNumber": ModuleSlotNumber,
       "FabricChannelNumber": FabricChannelNumber,
       "ChannelStatus": ChannelStatus,
       "ciscoCat6kCrossbarMIB": ciscoCat6kCrossbarMIB,
       "ciscoCat6kXbarMIBNotifs": ciscoCat6kXbarMIBNotifs,
       "cc6kxbarSwBusStatusChangeNotif": cc6kxbarSwBusStatusChangeNotif,
       "cc6kxbarIntBusCRCErrExcdNotif": cc6kxbarIntBusCRCErrExcdNotif,
       "cc6kxbarIntBusCRCErrRcvrdNotif": cc6kxbarIntBusCRCErrRcvrdNotif,
       "cc6kxbarFlowCtrlBusThrExcdNotif": cc6kxbarFlowCtrlBusThrExcdNotif,
       "cc6kxbarTMSwBusUtilAboveNotif": cc6kxbarTMSwBusUtilAboveNotif,
       "cc6kxbarTMSwBusUtilBelowNotif": cc6kxbarTMSwBusUtilBelowNotif,
       "cc6kxbarTMChUtilAboveNotif": cc6kxbarTMChUtilAboveNotif,
       "cc6kxbarTMChUtilBelowNotif": cc6kxbarTMChUtilBelowNotif,
       "ciscoCat6kXbarMIBObjects": ciscoCat6kXbarMIBObjects,
       "cc6kxbarConfiguration": cc6kxbarConfiguration,
       "cc6kxbarFallbackMode": cc6kxbarFallbackMode,
       "cc6kxbarBusOnlyModeAllowed": cc6kxbarBusOnlyModeAllowed,
       "cc6kxbarTruncatedModeAllowed": cc6kxbarTruncatedModeAllowed,
       "cc6kxbarMinFabricPresent": cc6kxbarMinFabricPresent,
       "cc6kxbarLcdBannerTable": cc6kxbarLcdBannerTable,
       "cc6kxbarLcdBannerEntry": cc6kxbarLcdBannerEntry,
       "cc6kxbarLcdBannerIndex": cc6kxbarLcdBannerIndex,
       "cc6kxbarLcdBannerBanner": cc6kxbarLcdBannerBanner,
       "cc6kxbarLcdBannerMaxSize": cc6kxbarLcdBannerMaxSize,
       "cc6kxbarTruncatedModeOper": cc6kxbarTruncatedModeOper,
       "cc6kxbarDcefOnlyModeAllowed": cc6kxbarDcefOnlyModeAllowed,
       "cc6kxbarForceBusMode": cc6kxbarForceBusMode,
       "cc6kxbarBusOnlyModeOper": cc6kxbarBusOnlyModeOper,
       "cc6kxbarStatus": cc6kxbarStatus,
       "cc6kxbarFabricActiveSlot": cc6kxbarFabricActiveSlot,
       "cc6kxbarFabricBackupSlot": cc6kxbarFabricBackupSlot,
       "cc6kxbarModuleModeTable": cc6kxbarModuleModeTable,
       "cc6kxbarModuleModeEntry": cc6kxbarModuleModeEntry,
       "cc6kxbarModuleModeModule": cc6kxbarModuleModeModule,
       "cc6kxbarModuleModeSwitchingMode": cc6kxbarModuleModeSwitchingMode,
       "cc6kxbarModuleChannelTable": cc6kxbarModuleChannelTable,
       "cc6kxbarModuleChannelEntry": cc6kxbarModuleChannelEntry,
       "cc6kxbarModuleChannelModule": cc6kxbarModuleChannelModule,
       "cc6kxbarModuleChannelChannel": cc6kxbarModuleChannelChannel,
       "cc6kxbarModuleChannelModStatus": cc6kxbarModuleChannelModStatus,
       "cc6kxbarModuleChannelFabStatus": cc6kxbarModuleChannelFabStatus,
       "cc6kxbarModuleChannelSpeed": cc6kxbarModuleChannelSpeed,
       "cc6kxbarStatistics": cc6kxbarStatistics,
       "cc6kxbarStatisticsTable": cc6kxbarStatisticsTable,
       "cc6kxbarStatisticsEntry": cc6kxbarStatisticsEntry,
       "cc6kxbarStatisticsModule": cc6kxbarStatisticsModule,
       "cc6kxbarStatisticsChannel": cc6kxbarStatisticsChannel,
       "cc6kxbarStatisticsInErrors": cc6kxbarStatisticsInErrors,
       "cc6kxbarStatisticsOutErrors": cc6kxbarStatisticsOutErrors,
       "cc6kxbarStatisticsOutDropped": cc6kxbarStatisticsOutDropped,
       "cc6kxbarStatisticsInUtil": cc6kxbarStatisticsInUtil,
       "cc6kxbarStatisticsOutUtil": cc6kxbarStatisticsOutUtil,
       "cc6kxbarStatisticsPeakInUtil": cc6kxbarStatisticsPeakInUtil,
       "cc6kxbarStatisticsPeakTmInUtil": cc6kxbarStatisticsPeakTmInUtil,
       "cc6kxbarStatisticsPeakOutUtil": cc6kxbarStatisticsPeakOutUtil,
       "cc6kxbarStatisticsPeakTmOutUtil": cc6kxbarStatisticsPeakTmOutUtil,
       "cc6kxbarStatisticsLbusDrops": cc6kxbarStatisticsLbusDrops,
       "cc6kxbarErrorTable": cc6kxbarErrorTable,
       "cc6kxbarErrorEntry": cc6kxbarErrorEntry,
       "cc6kxbarErrorModule": cc6kxbarErrorModule,
       "cc6kxbarErrorChannel": cc6kxbarErrorChannel,
       "cc6kxbarErrorModuleCrc": cc6kxbarErrorModuleCrc,
       "cc6kxbarErrorModuleHbeat": cc6kxbarErrorModuleHbeat,
       "cc6kxbarErrorModuleSync": cc6kxbarErrorModuleSync,
       "cc6kxbarErrorModuleDDRSync": cc6kxbarErrorModuleDDRSync,
       "cc6kxbarErrorChannelSync": cc6kxbarErrorChannelSync,
       "cc6kxbarErrorChannelBuffer": cc6kxbarErrorChannelBuffer,
       "cc6kxbarErrorChannelTimeout": cc6kxbarErrorChannelTimeout,
       "cc6kxbarSwBusObjects": cc6kxbarSwBusObjects,
       "cc6kxbarSwBusSwitchingStatus": cc6kxbarSwBusSwitchingStatus,
       "cc6kxbarSwBusFailureDuration": cc6kxbarSwBusFailureDuration,
       "cc6kxbarSwBusNotifEnable": cc6kxbarSwBusNotifEnable,
       "cc6kxbarSwBusUtilization": cc6kxbarSwBusUtilization,
       "cc6kxbarSwBusPeakUtilization": cc6kxbarSwBusPeakUtilization,
       "cc6kxbarSwBusPeakTimeUtil": cc6kxbarSwBusPeakTimeUtil,
       "cc6kxbarIntBusObjects": cc6kxbarIntBusObjects,
       "cc6kxbarIntBusNotifEnable": cc6kxbarIntBusNotifEnable,
       "cc6kxbarIntBusCRCErrTable": cc6kxbarIntBusCRCErrTable,
       "cc6kxbarIntBusCRCErrEntry": cc6kxbarIntBusCRCErrEntry,
       "cc6kxbarIntBusCRCErrExcdStatus": cc6kxbarIntBusCRCErrExcdStatus,
       "cc6kxbarIntBusCRCErrExcdCount": cc6kxbarIntBusCRCErrExcdCount,
       "cc6kxbarFlowCtrlObjects": cc6kxbarFlowCtrlObjects,
       "cc6kxbarFlowCtrlNotifEnable": cc6kxbarFlowCtrlNotifEnable,
       "cc6kxbarFlowCtrlBusFIFOThrMode": cc6kxbarFlowCtrlBusFIFOThrMode,
       "cc6kxbarFlowCtrlBusFIFOThrValue": cc6kxbarFlowCtrlBusFIFOThrValue,
       "cc6kxbarFlowCtrlBusFIFOTransTime": cc6kxbarFlowCtrlBusFIFOTransTime,
       "cc6kxbarSystemCapacityObjects": cc6kxbarSystemCapacityObjects,
       "cc6kxbarSysCapPfcOperMode": cc6kxbarSysCapPfcOperMode,
       "cc6kxbarSysCapSwitchResTable": cc6kxbarSysCapSwitchResTable,
       "cc6kxbarSysCapSwitchResEntry": cc6kxbarSysCapSwitchResEntry,
       "cc6kxbarSysCapSwitchResSeries": cc6kxbarSysCapSwitchResSeries,
       "cc6kxbarSysCapSwitchResCefMode": cc6kxbarSysCapSwitchResCefMode,
       "cc6kxbarErrorRecoveryObjects": cc6kxbarErrorRecoveryObjects,
       "cc6kxbarErrRcvryThreshLink": cc6kxbarErrRcvryThreshLink,
       "cc6kxbarErrRcvryThreshPersLink": cc6kxbarErrRcvryThreshPersLink,
       "cc6kxbarErrRcvrySwitchoverEnable": cc6kxbarErrRcvrySwitchoverEnable,
       "cc6kxbarErrRcvryPersLinkResync": cc6kxbarErrRcvryPersLinkResync,
       "cc6kxbarErrRcvryChResyncCount": cc6kxbarErrRcvryChResyncCount,
       "cc6kxbarErrRcvryChResyncInterval": cc6kxbarErrRcvryChResyncInterval,
       "cc6kxbarTrafficMonitorObjects": cc6kxbarTrafficMonitorObjects,
       "cc6kxbarTrafficMonitorSwBusObjects": cc6kxbarTrafficMonitorSwBusObjects,
       "cc6kxbarTMSwBusUtilEnable": cc6kxbarTMSwBusUtilEnable,
       "cc6kxbarTMSwBusUtilInterval": cc6kxbarTMSwBusUtilInterval,
       "cc6kxbarTMSwBusUtilThreshold": cc6kxbarTMSwBusUtilThreshold,
       "cc6kxbarTMSwBusUtilLogCount": cc6kxbarTMSwBusUtilLogCount,
       "cc6kxbarTMSwBusUtilLastLogTime": cc6kxbarTMSwBusUtilLastLogTime,
       "cc6kxbarTMSwBusUtilLogInterval": cc6kxbarTMSwBusUtilLogInterval,
       "cc6kxbarTMSwBusUtilUtilization": cc6kxbarTMSwBusUtilUtilization,
       "cc6kxbarTMSwBusUtilNotifEnable": cc6kxbarTMSwBusUtilNotifEnable,
       "cc6kxbarTrafficMonitorChObjects": cc6kxbarTrafficMonitorChObjects,
       "cc6kxbarTMChUtilTable": cc6kxbarTMChUtilTable,
       "cc6kxbarTMChUtilEntry": cc6kxbarTMChUtilEntry,
       "cc6kxbarTMChUtilModule": cc6kxbarTMChUtilModule,
       "cc6kxbarTMChUtilChannel": cc6kxbarTMChUtilChannel,
       "cc6kxbarTMChUtilDirection": cc6kxbarTMChUtilDirection,
       "cc6kxbarTMChUtilEnable": cc6kxbarTMChUtilEnable,
       "cc6kxbarTMChUtilInterval": cc6kxbarTMChUtilInterval,
       "cc6kxbarTMChUtilThreshold": cc6kxbarTMChUtilThreshold,
       "cc6kxbarTMChUtilLogCount": cc6kxbarTMChUtilLogCount,
       "cc6kxbarTMChUtilLastLogTime": cc6kxbarTMChUtilLastLogTime,
       "cc6kxbarTMChUtilLogInterval": cc6kxbarTMChUtilLogInterval,
       "cc6kxbarTMChUtilUtilization": cc6kxbarTMChUtilUtilization,
       "cc6kxbarTMChUtilNotifEnable": cc6kxbarTMChUtilNotifEnable,
       "cc6kxbarMIBConformance": cc6kxbarMIBConformance,
       "cc6kxbarMIBCompliances": cc6kxbarMIBCompliances,
       "cc6kxbarMIBCompliance": cc6kxbarMIBCompliance,
       "cc6kxbarMIBComplianceVer1": cc6kxbarMIBComplianceVer1,
       "cc6kxbarMIBComplianceVer2": cc6kxbarMIBComplianceVer2,
       "cc6kxbarMIBComplianceVer3": cc6kxbarMIBComplianceVer3,
       "cc6kxbarMIBComplianceVer4": cc6kxbarMIBComplianceVer4,
       "cc6kxbarMIBComplianceVer5": cc6kxbarMIBComplianceVer5,
       "cc6kxbarMIBComplianceVer6": cc6kxbarMIBComplianceVer6,
       "cc6kxbarMIBComplianceVer7": cc6kxbarMIBComplianceVer7,
       "cc6kxbarMIBComplianceVer8": cc6kxbarMIBComplianceVer8,
       "cc6kxbarMIBGroups": cc6kxbarMIBGroups,
       "cc6kxbarModuleStatusGroup": cc6kxbarModuleStatusGroup,
       "cc6kxbarChannelStatusGroup": cc6kxbarChannelStatusGroup,
       "cc6kxbarChannelStatisticsGroup": cc6kxbarChannelStatisticsGroup,
       "cc6kxbarFallbackGroup": cc6kxbarFallbackGroup,
       "cc6kxbarBusOnlyAllowedGroup": cc6kxbarBusOnlyAllowedGroup,
       "cc6kxbarModuleStatusGroupVer1": cc6kxbarModuleStatusGroupVer1,
       "cc6kxbarChannelStatisticsGroupVer1": cc6kxbarChannelStatisticsGroupVer1,
       "cc6kxbarLcdBannerGroup": cc6kxbarLcdBannerGroup,
       "cc6kxbarChannelUtilGroup": cc6kxbarChannelUtilGroup,
       "cc6kxbarChannelSpeedGroup": cc6kxbarChannelSpeedGroup,
       "cc6kxbarSwBusGroup": cc6kxbarSwBusGroup,
       "cc6kxbarSwBusNotifGroup": cc6kxbarSwBusNotifGroup,
       "cc6kxbarTruncatedOperGroup": cc6kxbarTruncatedOperGroup,
       "cc6kxbarIntBusNotifControlGroup": cc6kxbarIntBusNotifControlGroup,
       "cc6kxbarIntBusCRCErrNotifGroup": cc6kxbarIntBusCRCErrNotifGroup,
       "cc6kxbarIntBusCRCErrGroup": cc6kxbarIntBusCRCErrGroup,
       "cc6kxbarDcefOnlyModeAllowedGroup": cc6kxbarDcefOnlyModeAllowedGroup,
       "cc6kxbarForceBusModeGroup": cc6kxbarForceBusModeGroup,
       "cc6kxbarFlowCtrlNotifCtrlGroup": cc6kxbarFlowCtrlNotifCtrlGroup,
       "cc6kxbarFlowCtrlBusThreshGroup": cc6kxbarFlowCtrlBusThreshGroup,
       "cc6kxbarFlowCtrlBusThrNotifGroup": cc6kxbarFlowCtrlBusThrNotifGroup,
       "cc6kxbarBusOnlyModeOperGroup": cc6kxbarBusOnlyModeOperGroup,
       "cc6kxbarSysCapPfcOperModeGroup": cc6kxbarSysCapPfcOperModeGroup,
       "cc6kxbarSysCapSwitchResGroup": cc6kxbarSysCapSwitchResGroup,
       "cc6kxbarChannelUtilGroup1": cc6kxbarChannelUtilGroup1,
       "cc6kxbarSwBusGroup1": cc6kxbarSwBusGroup1,
       "cc6kxbarErrorGroup": cc6kxbarErrorGroup,
       "cc6kxbarErrRcvryThresholdGroup": cc6kxbarErrRcvryThresholdGroup,
       "cc6kxbarErrRcvrySwitchoverGroup": cc6kxbarErrRcvrySwitchoverGroup,
       "cc6kxbarErrRcvryPersLinkResGroup": cc6kxbarErrRcvryPersLinkResGroup,
       "cc6kxbarErrRcvryChResyncGroup": cc6kxbarErrRcvryChResyncGroup,
       "cc6kxbarTMSwBusUtilGroup": cc6kxbarTMSwBusUtilGroup,
       "cc6kxbarTMSwBusUtilNotifControlGroup": cc6kxbarTMSwBusUtilNotifControlGroup,
       "cc6kxbarTMSwBusUtilNotifObjectGroup": cc6kxbarTMSwBusUtilNotifObjectGroup,
       "cc6kxbarTMSwBusUtilNotifGroup": cc6kxbarTMSwBusUtilNotifGroup,
       "cc6kxbarTMChUtilGroup": cc6kxbarTMChUtilGroup,
       "cc6kxbarTMChUtilNotifControlGroup": cc6kxbarTMChUtilNotifControlGroup,
       "cc6kxbarTMChUtilNotifObjectGroup": cc6kxbarTMChUtilNotifObjectGroup,
       "cc6kxbarTMChUtilNotifGroup": cc6kxbarTMChUtilNotifGroup,
       "cc6kxbarStatisticsLbusDropGroup": cc6kxbarStatisticsLbusDropGroup}
)
