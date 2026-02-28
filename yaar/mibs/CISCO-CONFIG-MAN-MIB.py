# SNMP MIB module (CISCO-CONFIG-MAN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CONFIG-MAN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:45 2026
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

(Unsigned64,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Unsigned64")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoConfigManMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43)
)
if mibBuilder.loadTexts:
    ciscoConfigManMIB.setRevisions(
        ("2019-03-11 00:00",
         "2006-08-17 00:00",
         "2004-06-18 00:00",
         "2002-06-07 00:00",
         "2002-03-12 00:00",
         "1995-11-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoConfigManMIB.setLastUpdated("200608220000Z")
if mibBuilder.loadTexts:
    ciscoConfigManMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoConfigManMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoConfigManMIB.setDescription("Configuration management MIB. The MIB represents a model of configuration data that exists in various locations: running in use by the running system terminal operator's mind or attached hardware local saved locally in NVRAM or flash remote saved to some server on the network Although some of the system functions that relate here can be used for general file storage and transfer, this MIB intends to include only such operations as clearly relate to configuration. Its primary emphasis is to track changes and saves of the running configuration. As saved data moves further from startup use, such as into different local flash files or onto the network, tracking becomes difficult to impossible, so the MIB's interest and functions are confined in that area. Information from ccmCLIHistoryCommandTable can be used to track the exact configuration changes that took place within a particular Configuration History event. NMS' can use this information to update the related components. For example: If commands related only to MPLS are entered then the NMS need to update only the MPLS related management information rather than updating all of its management information. Acronyms and terms: CLI Command Line Interface.")


# Types definitions


# TEXTUAL-CONVENTIONS



class HistoryEventMedium(TextualConvention, Integer32):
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
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("erase", 1),
          ("commandSource", 2),
          ("running", 3),
          ("startup", 4),
          ("local", 5),
          ("networkTftp", 6),
          ("networkRcp", 7),
          ("networkFtp", 8),
          ("networkScp", 9))
    )

    if mibBuilder.loadTexts:
        description = "The source or destination of a configuration change, save, or copy. erase erasing destination (source only) running live operational data commandSource the command source itself startup what the system will use next reboot local local NVRAM or flash networkTftp network host via Trivial File Transfer networkRcp network host via Remote Copy networkFtp network host via File transfer networkScp network host via Secure Copy "


# MIB Managed Objects in the order of their OIDs

_CiscoConfigManMIBObjects_ObjectIdentity = ObjectIdentity
ciscoConfigManMIBObjects = _CiscoConfigManMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1)
)
_CcmHistory_ObjectIdentity = ObjectIdentity
ccmHistory = _CcmHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1)
)
_CcmHistoryRunningLastChanged_Type = TimeTicks
_CcmHistoryRunningLastChanged_Object = MibScalar
ccmHistoryRunningLastChanged = _CcmHistoryRunningLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 1),
    _CcmHistoryRunningLastChanged_Type()
)
ccmHistoryRunningLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryRunningLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryRunningLastChanged.setDescription("The value of sysUpTime when the running configuration was last changed. If the value of ccmHistoryRunningLastChanged is greater than ccmHistoryRunningLastSaved, the configuration has been changed but not saved.")
_CcmHistoryRunningLastSaved_Type = TimeTicks
_CcmHistoryRunningLastSaved_Object = MibScalar
ccmHistoryRunningLastSaved = _CcmHistoryRunningLastSaved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 2),
    _CcmHistoryRunningLastSaved_Type()
)
ccmHistoryRunningLastSaved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryRunningLastSaved.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryRunningLastSaved.setDescription("The value of sysUpTime when the running configuration was last saved (written). If the value of ccmHistoryRunningLastChanged is greater than ccmHistoryRunningLastSaved, the configuration has been changed but not saved. What constitutes a safe saving of the running configuration is a management policy issue beyond the scope of this MIB. For some installations, writing the running configuration to a terminal may be a way of capturing and saving it. Others may use local or remote storage. Thus ANY write is considered saving for the purposes of the MIB.")
_CcmHistoryStartupLastChanged_Type = TimeTicks
_CcmHistoryStartupLastChanged_Object = MibScalar
ccmHistoryStartupLastChanged = _CcmHistoryStartupLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 3),
    _CcmHistoryStartupLastChanged_Type()
)
ccmHistoryStartupLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryStartupLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryStartupLastChanged.setDescription("The value of sysUpTime when the startup configuration was last written to. In general this is the default configuration used when cold starting the system. It may have been changed by a save of the running configuration or by a copy from elsewhere.")


class _CcmHistoryMaxEventEntries_Type(Integer32):
    """Custom type ccmHistoryMaxEventEntries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CcmHistoryMaxEventEntries_Type.__name__ = "Integer32"
_CcmHistoryMaxEventEntries_Object = MibScalar
ccmHistoryMaxEventEntries = _CcmHistoryMaxEventEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 4),
    _CcmHistoryMaxEventEntries_Type()
)
ccmHistoryMaxEventEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryMaxEventEntries.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryMaxEventEntries.setDescription("The maximum number of entries that can be held in ccmHistoryEventTable. The recommended value for implementations is 10.")
_CcmHistoryEventEntriesBumped_Type = Counter32
_CcmHistoryEventEntriesBumped_Object = MibScalar
ccmHistoryEventEntriesBumped = _CcmHistoryEventEntriesBumped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 5),
    _CcmHistoryEventEntriesBumped_Type()
)
ccmHistoryEventEntriesBumped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventEntriesBumped.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventEntriesBumped.setDescription("The number of times the oldest entry in ccmHistoryEventTable was deleted to make room for a new entry.")
_CcmHistoryEventTable_Object = MibTable
ccmHistoryEventTable = _CcmHistoryEventTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ccmHistoryEventTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventTable.setDescription("A table of configuration events on this router.")
_CcmHistoryEventEntry_Object = MibTableRow
ccmHistoryEventEntry = _CcmHistoryEventEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1)
)
ccmHistoryEventEntry.setIndexNames(
    (0, "CISCO-CONFIG-MAN-MIB", "ccmHistoryEventIndex"),
)
if mibBuilder.loadTexts:
    ccmHistoryEventEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventEntry.setDescription("Information about a configuration event on this router.")


class _CcmHistoryEventIndex_Type(Integer32):
    """Custom type ccmHistoryEventIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcmHistoryEventIndex_Type.__name__ = "Integer32"
_CcmHistoryEventIndex_Object = MibTableColumn
ccmHistoryEventIndex = _CcmHistoryEventIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 1),
    _CcmHistoryEventIndex_Type()
)
ccmHistoryEventIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmHistoryEventIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing events. When it reaches the maximum value, an extremely unlikely event, the agent wraps the value back to 1 and may flush existing entries.")
_CcmHistoryEventTime_Type = TimeTicks
_CcmHistoryEventTime_Object = MibTableColumn
ccmHistoryEventTime = _CcmHistoryEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 2),
    _CcmHistoryEventTime_Type()
)
ccmHistoryEventTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventTime.setDescription("The value of sysUpTime when the event occurred.")


class _CcmHistoryEventCommandSource_Type(Integer32):
    """Custom type ccmHistoryEventCommandSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("commandLine", 1),
          ("snmp", 2))
    )


_CcmHistoryEventCommandSource_Type.__name__ = "Integer32"
_CcmHistoryEventCommandSource_Object = MibTableColumn
ccmHistoryEventCommandSource = _CcmHistoryEventCommandSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 3),
    _CcmHistoryEventCommandSource_Type()
)
ccmHistoryEventCommandSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSource.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSource.setDescription("The source of the command that instigated the event.")
_CcmHistoryEventConfigSource_Type = HistoryEventMedium
_CcmHistoryEventConfigSource_Object = MibTableColumn
ccmHistoryEventConfigSource = _CcmHistoryEventConfigSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 4),
    _CcmHistoryEventConfigSource_Type()
)
ccmHistoryEventConfigSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventConfigSource.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventConfigSource.setDescription("The configuration data source for the event.")
_CcmHistoryEventConfigDestination_Type = HistoryEventMedium
_CcmHistoryEventConfigDestination_Object = MibTableColumn
ccmHistoryEventConfigDestination = _CcmHistoryEventConfigDestination_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 5),
    _CcmHistoryEventConfigDestination_Type()
)
ccmHistoryEventConfigDestination.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventConfigDestination.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventConfigDestination.setDescription("The configuration data destination for the event.")


class _CcmHistoryEventTerminalType_Type(Integer32):
    """Custom type ccmHistoryEventTerminalType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("unknown", 2),
          ("console", 3),
          ("terminal", 4),
          ("virtual", 5),
          ("auxiliary", 6))
    )


_CcmHistoryEventTerminalType_Type.__name__ = "Integer32"
_CcmHistoryEventTerminalType_Object = MibTableColumn
ccmHistoryEventTerminalType = _CcmHistoryEventTerminalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 6),
    _CcmHistoryEventTerminalType_Type()
)
ccmHistoryEventTerminalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalType.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalType.setDescription("If ccmHistoryEventCommandSource is 'commandLine', the terminal type, otherwise 'notApplicable'.")


class _CcmHistoryEventTerminalNumber_Type(Integer32):
    """Custom type ccmHistoryEventTerminalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CcmHistoryEventTerminalNumber_Type.__name__ = "Integer32"
_CcmHistoryEventTerminalNumber_Object = MibTableColumn
ccmHistoryEventTerminalNumber = _CcmHistoryEventTerminalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 7),
    _CcmHistoryEventTerminalNumber_Type()
)
ccmHistoryEventTerminalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalNumber.setDescription("If ccmHistoryEventCommandSource is 'commandLine', the terminal number. The value is -1 if not available or not applicable.")


class _CcmHistoryEventTerminalUser_Type(DisplayString):
    """Custom type ccmHistoryEventTerminalUser based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmHistoryEventTerminalUser_Type.__name__ = "DisplayString"
_CcmHistoryEventTerminalUser_Object = MibTableColumn
ccmHistoryEventTerminalUser = _CcmHistoryEventTerminalUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 8),
    _CcmHistoryEventTerminalUser_Type()
)
ccmHistoryEventTerminalUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalUser.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalUser.setDescription("If ccmHistoryEventCommandSource is 'commandLine', the name of the logged in user. The length is zero if not available or not applicable.")


class _CcmHistoryEventTerminalLocation_Type(DisplayString):
    """Custom type ccmHistoryEventTerminalLocation based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmHistoryEventTerminalLocation_Type.__name__ = "DisplayString"
_CcmHistoryEventTerminalLocation_Object = MibTableColumn
ccmHistoryEventTerminalLocation = _CcmHistoryEventTerminalLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 9),
    _CcmHistoryEventTerminalLocation_Type()
)
ccmHistoryEventTerminalLocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalLocation.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventTerminalLocation.setDescription("If ccmHistoryEventCommandSource is 'commandLine', the hard-wired location of the terminal or the remote host for an incoming connection. The length is zero if not available or not applicable.")
_CcmHistoryEventCommandSourceAddress_Type = IpAddress
_CcmHistoryEventCommandSourceAddress_Object = MibTableColumn
ccmHistoryEventCommandSourceAddress = _CcmHistoryEventCommandSourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 10),
    _CcmHistoryEventCommandSourceAddress_Type()
)
ccmHistoryEventCommandSourceAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSourceAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSourceAddress.setDescription("If ccmHistoryEventTerminalType is 'virtual', the internet address of the connected system. If ccmHistoryEventCommandSource is 'snmp', the internet address of the requester. The value is 0.0.0.0 if not available or not applicable. This object is deprecated by ccmHistoryEventCommandSourceAddrRev1")


class _CcmHistoryEventVirtualHostName_Type(DisplayString):
    """Custom type ccmHistoryEventVirtualHostName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmHistoryEventVirtualHostName_Type.__name__ = "DisplayString"
_CcmHistoryEventVirtualHostName_Object = MibTableColumn
ccmHistoryEventVirtualHostName = _CcmHistoryEventVirtualHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 11),
    _CcmHistoryEventVirtualHostName_Type()
)
ccmHistoryEventVirtualHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventVirtualHostName.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventVirtualHostName.setDescription("If ccmHistoryEventTerminalType is 'virtual', the host name of the connected system. The length is zero if not available or not applicable.")
_CcmHistoryEventServerAddress_Type = IpAddress
_CcmHistoryEventServerAddress_Object = MibTableColumn
ccmHistoryEventServerAddress = _CcmHistoryEventServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 12),
    _CcmHistoryEventServerAddress_Type()
)
ccmHistoryEventServerAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventServerAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccmHistoryEventServerAddress.setDescription("If ccmHistoryEventConfigSource or ccmHistoryEventConfigDestination is 'networkTftp' or 'networkRcp', the internet address of the storage file server. The value is 0.0.0.0 if not applicable or not available. This object is deprecated by ccmHistoryEventServerAddrRev1")


class _CcmHistoryEventFile_Type(DisplayString):
    """Custom type ccmHistoryEventFile based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmHistoryEventFile_Type.__name__ = "DisplayString"
_CcmHistoryEventFile_Object = MibTableColumn
ccmHistoryEventFile = _CcmHistoryEventFile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 13),
    _CcmHistoryEventFile_Type()
)
ccmHistoryEventFile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventFile.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventFile.setDescription("If ccmHistoryEventConfigSource or ccmHistoryEventConfigDestination is 'networkTftp' or 'networkRcp', the configuration file name at the storage file server. The length is zero if not available or not applicable.")


class _CcmHistoryEventRcpUser_Type(DisplayString):
    """Custom type ccmHistoryEventRcpUser based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CcmHistoryEventRcpUser_Type.__name__ = "DisplayString"
_CcmHistoryEventRcpUser_Object = MibTableColumn
ccmHistoryEventRcpUser = _CcmHistoryEventRcpUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 14),
    _CcmHistoryEventRcpUser_Type()
)
ccmHistoryEventRcpUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventRcpUser.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventRcpUser.setDescription("If ccmHistoryEventConfigSource or ccmHistoryEventConfigDestination is 'networkRcp', the remote user name. The length is zero if not applicable or not available.")
_CcmHistoryCLICmdEntriesBumped_Type = Counter32
_CcmHistoryCLICmdEntriesBumped_Object = MibTableColumn
ccmHistoryCLICmdEntriesBumped = _CcmHistoryCLICmdEntriesBumped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 15),
    _CcmHistoryCLICmdEntriesBumped_Type()
)
ccmHistoryCLICmdEntriesBumped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryCLICmdEntriesBumped.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryCLICmdEntriesBumped.setDescription("The number of times the oldest entry in ccmCLIHistoryCommandTable with first index as ccmHistoryEventIndex was deleted to make room for a new entry. This object is applicable only if ccmHistoryEventCommandSource has a value of 'commandLine'.")
_CcmHistoryEventCommandSourceAddrType_Type = InetAddressType
_CcmHistoryEventCommandSourceAddrType_Object = MibTableColumn
ccmHistoryEventCommandSourceAddrType = _CcmHistoryEventCommandSourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 16),
    _CcmHistoryEventCommandSourceAddrType_Type()
)
ccmHistoryEventCommandSourceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSourceAddrType.setDescription("This object indicates the transport type of the address contained in ccmHistoryEventCommandSourceAddrRev1. The value will be zero if not available or not applicable.")
_CcmHistoryEventCommandSourceAddrRev1_Type = InetAddress
_CcmHistoryEventCommandSourceAddrRev1_Object = MibTableColumn
ccmHistoryEventCommandSourceAddrRev1 = _CcmHistoryEventCommandSourceAddrRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 17),
    _CcmHistoryEventCommandSourceAddrRev1_Type()
)
ccmHistoryEventCommandSourceAddrRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSourceAddrRev1.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventCommandSourceAddrRev1.setDescription("If ccmHistoryEventTerminalType is 'virtual', the internet address of the connected system. If ccmHistoryEventCommandSource is 'snmp', the internet address of the requester. The value of all bit's is zero if not available or not applicable. The Format of this address depends on the value of the ccmHistoryEventCommandSourceAddrType object. This object deprecates ccmHistoryEventCommandSourceAddress")
_CcmHistoryEventServerAddrType_Type = InetAddressType
_CcmHistoryEventServerAddrType_Object = MibTableColumn
ccmHistoryEventServerAddrType = _CcmHistoryEventServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 18),
    _CcmHistoryEventServerAddrType_Type()
)
ccmHistoryEventServerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventServerAddrType.setDescription("This object indicates the transport type of the address contained in ccmHistoryEventServerAddrRev1. The value will be zero if not available or not aplicable.")
_CcmHistoryEventServerAddrRev1_Type = InetAddress
_CcmHistoryEventServerAddrRev1_Object = MibTableColumn
ccmHistoryEventServerAddrRev1 = _CcmHistoryEventServerAddrRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 1, 6, 1, 19),
    _CcmHistoryEventServerAddrRev1_Type()
)
ccmHistoryEventServerAddrRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmHistoryEventServerAddrRev1.setStatus("current")
if mibBuilder.loadTexts:
    ccmHistoryEventServerAddrRev1.setDescription("If ccmHistoryEventConfigSource or ccmHistoryEventConfigDestination is 'networkTftp' or 'networkRcp', the internet address of the storage file server. The value of all bits is 0s if not applicable or not available. The Format of this address depends on the value of the ccmHistoryEventServerAddrType object. This object deprecates ccmHistoryEventServerAddress.")
_CcmCLIHistory_ObjectIdentity = ObjectIdentity
ccmCLIHistory = _CcmCLIHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2)
)


class _CcmCLIHistoryMaxCmdEntries_Type(Unsigned32):
    """Custom type ccmCLIHistoryMaxCmdEntries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CcmCLIHistoryMaxCmdEntries_Type.__name__ = "Unsigned32"
_CcmCLIHistoryMaxCmdEntries_Object = MibScalar
ccmCLIHistoryMaxCmdEntries = _CcmCLIHistoryMaxCmdEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2, 1),
    _CcmCLIHistoryMaxCmdEntries_Type()
)
ccmCLIHistoryMaxCmdEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCLIHistoryMaxCmdEntries.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLIHistoryMaxCmdEntries.setDescription("The maximum number of entries that can be held in ccmCLIHistoryCommandTable. The recommended value for implementations is 100. If the number of entries in ccmCLIHistoryCommandTable exceeds the value of this object, old entries will be bumped to make room for new entries. The ccmCLIHistoryCommandTable will not be populated if the value of this object is 0.")
_CcmCLIHistoryCmdEntries_Type = Gauge32
_CcmCLIHistoryCmdEntries_Object = MibScalar
ccmCLIHistoryCmdEntries = _CcmCLIHistoryCmdEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2, 2),
    _CcmCLIHistoryCmdEntries_Type()
)
ccmCLIHistoryCmdEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCLIHistoryCmdEntries.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLIHistoryCmdEntries.setDescription("The current number of entries in ccmCLIHistoryCommandTable.")
_CcmCLIHistoryCmdEntriesAllowed_Type = Unsigned32
_CcmCLIHistoryCmdEntriesAllowed_Object = MibScalar
ccmCLIHistoryCmdEntriesAllowed = _CcmCLIHistoryCmdEntriesAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2, 3),
    _CcmCLIHistoryCmdEntriesAllowed_Type()
)
ccmCLIHistoryCmdEntriesAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCLIHistoryCmdEntriesAllowed.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLIHistoryCmdEntriesAllowed.setDescription("This object indicates the upper limit on the number of entries allowed in ccmCLIHistoryCommandTable by the managed system.")
_CcmCLIHistoryCommandTable_Object = MibTable
ccmCLIHistoryCommandTable = _CcmCLIHistoryCommandTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2, 4)
)
if mibBuilder.loadTexts:
    ccmCLIHistoryCommandTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLIHistoryCommandTable.setDescription("A table of CLI commands that took effect during configuration events.")
_CcmCLIHistoryCommandEntry_Object = MibTableRow
ccmCLIHistoryCommandEntry = _CcmCLIHistoryCommandEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2, 4, 1)
)
ccmCLIHistoryCommandEntry.setIndexNames(
    (0, "CISCO-CONFIG-MAN-MIB", "ccmHistoryEventIndex"),
    (0, "CISCO-CONFIG-MAN-MIB", "ccmCLIHistoryCommandIndex"),
)
if mibBuilder.loadTexts:
    ccmCLIHistoryCommandEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLIHistoryCommandEntry.setDescription("Information about the CLI commands that took effect during the configuration event pointed by ccmCLIHistoryEventIndex. A set of rows in this table having the first index as ccmHistoryEventIndex will store the CLI commands entered during the corresponding configuration event in ccmHistoryEventTable. An entry will be created in this table only if the corresponding entry in ccmHistoryEventTable has a value of 'commandLine' for ccmHistoryEventCommandSource.")


class _CcmCLIHistoryCommandIndex_Type(Unsigned32):
    """Custom type ccmCLIHistoryCommandIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CcmCLIHistoryCommandIndex_Type.__name__ = "Unsigned32"
_CcmCLIHistoryCommandIndex_Object = MibTableColumn
ccmCLIHistoryCommandIndex = _CcmCLIHistoryCommandIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2, 4, 1, 1),
    _CcmCLIHistoryCommandIndex_Type()
)
ccmCLIHistoryCommandIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmCLIHistoryCommandIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLIHistoryCommandIndex.setDescription("A monotonically increasing integer for the purpose of indexing CLI commands which took effect during a configuration event.")
_CcmCLIHistoryCommand_Type = DisplayString
_CcmCLIHistoryCommand_Object = MibTableColumn
ccmCLIHistoryCommand = _CcmCLIHistoryCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 2, 4, 1, 2),
    _CcmCLIHistoryCommand_Type()
)
ccmCLIHistoryCommand.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCLIHistoryCommand.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLIHistoryCommand.setDescription("The CLI command entered which took effect during the configuration event pointed by ccmHistoryEventIndex.")
_CcmCLICfg_ObjectIdentity = ObjectIdentity
ccmCLICfg = _CcmCLICfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 3)
)


class _CcmCLICfgRunConfNotifEnable_Type(TruthValue):
    """Custom type ccmCLICfgRunConfNotifEnable based on TruthValue"""
    defaultValue = 2


_CcmCLICfgRunConfNotifEnable_Type.__name__ = "TruthValue"
_CcmCLICfgRunConfNotifEnable_Object = MibScalar
ccmCLICfgRunConfNotifEnable = _CcmCLICfgRunConfNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 3, 1),
    _CcmCLICfgRunConfNotifEnable_Type()
)
ccmCLICfgRunConfNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCLICfgRunConfNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCLICfgRunConfNotifEnable.setDescription("This variable indicates whether the system produces the ccmCLIRunningConfigChanged notification. A false value will prevent notifications from being generated by this system.")
_CcmCTIDObjects_ObjectIdentity = ObjectIdentity
ccmCTIDObjects = _CcmCTIDObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 4)
)
_CcmCTID_Type = Unsigned64
_CcmCTID_Object = MibScalar
ccmCTID = _CcmCTID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 4, 1),
    _CcmCTID_Type()
)
ccmCTID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTID.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTID.setDescription("This object indicates the Config Change Tracking ID which uniquely represents version-incrementing changes to the IOS running configuration.")
_CcmCTIDLastChangeTime_Type = DateAndTime
_CcmCTIDLastChangeTime_Object = MibScalar
ccmCTIDLastChangeTime = _CcmCTIDLastChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 4, 2),
    _CcmCTIDLastChangeTime_Type()
)
ccmCTIDLastChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDLastChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDLastChangeTime.setDescription("This object indicates the time when the Config Change Tracking ID last changed.")
_CcmCTIDWhoChanged_Type = SnmpAdminString
_CcmCTIDWhoChanged_Object = MibScalar
ccmCTIDWhoChanged = _CcmCTIDWhoChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 4, 3),
    _CcmCTIDWhoChanged_Type()
)
ccmCTIDWhoChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCTIDWhoChanged.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDWhoChanged.setDescription("This object indicates the user who last reset the Config Change Tracking ID.")


class _CcmCTIDRolledOverNotifEnable_Type(TruthValue):
    """Custom type ccmCTIDRolledOverNotifEnable based on TruthValue"""
    defaultValue = 2


_CcmCTIDRolledOverNotifEnable_Type.__name__ = "TruthValue"
_CcmCTIDRolledOverNotifEnable_Object = MibScalar
ccmCTIDRolledOverNotifEnable = _CcmCTIDRolledOverNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 1, 4, 4),
    _CcmCTIDRolledOverNotifEnable_Type()
)
ccmCTIDRolledOverNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCTIDRolledOverNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCTIDRolledOverNotifEnable.setDescription("This variable indicates whether the system produces the ccmCTIDRolledOver notification. A false value will prevent notifications from being generated by this system.")
_CiscoConfigManMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoConfigManMIBNotificationPrefix = _CiscoConfigManMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 2)
)
_CiscoConfigManMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoConfigManMIBNotifications = _CiscoConfigManMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 2, 0)
)
_CiscoConfigManMIBConformance_ObjectIdentity = ObjectIdentity
ciscoConfigManMIBConformance = _CiscoConfigManMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3)
)
_CiscoConfigManMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoConfigManMIBCompliances = _CiscoConfigManMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 1)
)
_CiscoConfigManMIBGroups_ObjectIdentity = ObjectIdentity
ciscoConfigManMIBGroups = _CiscoConfigManMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2)
)

# Managed Objects groups

ciscoConfigManHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2, 1)
)
ciscoConfigManHistoryGroup.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ccmHistoryRunningLastChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryRunningLastSaved"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryStartupLastChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryMaxEventEntries"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventEntriesBumped"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTime"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigDestination"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalType"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalNumber"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalUser"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalLocation"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSourceAddress"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventVirtualHostName"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventServerAddress"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventFile"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventRcpUser"))
)
if mibBuilder.loadTexts:
    ciscoConfigManHistoryGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoConfigManHistoryGroup.setDescription("Configuration history.")

ciscoConfigManHistoryGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2, 2)
)
ciscoConfigManHistoryGroupRev1.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ccmHistoryRunningLastChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryRunningLastSaved"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryStartupLastChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryMaxEventEntries"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventEntriesBumped"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTime"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigDestination"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalType"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalNumber"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalUser"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalLocation"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSourceAddress"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventVirtualHostName"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventServerAddress"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventFile"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventRcpUser"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryCLICmdEntriesBumped"))
)
if mibBuilder.loadTexts:
    ciscoConfigManHistoryGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoConfigManHistoryGroupRev1.setDescription("Configuration history.")

ciscoConfigManCLIHistCmdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2, 4)
)
ciscoConfigManCLIHistCmdGroup.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ccmCLIHistoryMaxCmdEntries"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCLIHistoryCmdEntries"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCLIHistoryCmdEntriesAllowed"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCLIHistoryCommand"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCLICfgRunConfNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoConfigManCLIHistCmdGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoConfigManCLIHistCmdGroup.setDescription("CLI commands entered during a configuration history event.")

ciscoConfigManHistoryGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2, 5)
)
ciscoConfigManHistoryGroupRev2.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ccmHistoryRunningLastChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryRunningLastSaved"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryStartupLastChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryMaxEventEntries"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventEntriesBumped"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTime"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigDestination"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalType"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalNumber"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalUser"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalLocation"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventVirtualHostName"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventFile"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventRcpUser"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryCLICmdEntriesBumped"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSourceAddrType"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSourceAddrRev1"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventServerAddrType"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventServerAddrRev1"))
)
if mibBuilder.loadTexts:
    ciscoConfigManHistoryGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoConfigManHistoryGroupRev2.setDescription("Configuration history. This group deprecates the old group ciscoConfigManHistoryGroupRev1")

ciscoConfigManCTIDObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2, 7)
)
ciscoConfigManCTIDObjectGroup.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ccmCTID"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCTIDLastChangeTime"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCTIDWhoChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCTIDRolledOverNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoConfigManCTIDObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoConfigManCTIDObjectGroup.setDescription("Information about the current CTID value, when CTID last changed, and who last changed the CTID.")


# Notification objects

ciscoConfigManEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 2, 0, 1)
)
ciscoConfigManEvent.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventCommandSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigSource"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventConfigDestination"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalUser"))
)
if mibBuilder.loadTexts:
    ciscoConfigManEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoConfigManEvent.setDescription("Notification of a configuration management event as recorded in ccmHistoryEventTable.")

ccmCLIRunningConfigChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 2, 0, 2)
)
ccmCLIRunningConfigChanged.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ccmHistoryRunningLastChanged"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalType"),
        ("CISCO-CONFIG-MAN-MIB", "ccmHistoryEventTerminalUser"))
)
if mibBuilder.loadTexts:
    ccmCLIRunningConfigChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmCLIRunningConfigChanged.setDescription("This notification indicates that the running configuration of the managed system has changed from the CLI. If the managed system supports a separate configuration mode(where the configuration commands are entered under a configuration session which affects the running configuration of the system), then this notification is sent when the configuration mode is exited. During this configuration session there can be one or more running configuration changes.")

ccmCTIDRolledOver = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 2, 0, 3)
)
if mibBuilder.loadTexts:
    ccmCTIDRolledOver.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmCTIDRolledOver.setDescription("This notification indicates that the Config Change Tracking ID has rolled over and will be reset.")


# Notifications groups

ciscoConfigManHistNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2, 3)
)
ciscoConfigManHistNotifyGroup.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ciscoConfigManEvent"),
        ("CISCO-CONFIG-MAN-MIB", "ccmCLIRunningConfigChanged"))
)
if mibBuilder.loadTexts:
    ciscoConfigManHistNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoConfigManHistNotifyGroup.setDescription("Notifications of a configuration management event.")

ciscoConfigManCTIDNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 2, 6)
)
ciscoConfigManCTIDNotifyGroup.setObjects(
    ("CISCO-CONFIG-MAN-MIB", "ccmCTIDRolledOver")
)
if mibBuilder.loadTexts:
    ciscoConfigManCTIDNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoConfigManCTIDNotifyGroup.setDescription("Notifications of a Config Change Tracking ID event.")


# Agent capabilities


# Module compliance

ciscoConfigManMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 1, 1)
)
ciscoConfigManMIBCompliance.setObjects(
    ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManHistoryGroup")
)
if mibBuilder.loadTexts:
    ciscoConfigManMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoConfigManMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Configuration Management MIB")

ciscoConfigManMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 1, 2)
)
ciscoConfigManMIBComplianceRev2.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ciscoConfigManHistoryGroupRev1"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManCLIHistCmdGroup"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManHistNotifyGroup"))
)
if mibBuilder.loadTexts:
    ciscoConfigManMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoConfigManMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco Configuration Management MIB")

ciscoConfigManMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 1, 3)
)
ciscoConfigManMIBComplianceRev3.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ciscoConfigManHistoryGroupRev2"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManCLIHistCmdGroup"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManHistNotifyGroup"))
)
if mibBuilder.loadTexts:
    ciscoConfigManMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoConfigManMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco Configuration Management MIB. This compliance module deprecates ciscoConfigManMIBCompliance.")

ciscoConfigManMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 43, 3, 1, 4)
)
ciscoConfigManMIBComplianceRev4.setObjects(
      *(("CISCO-CONFIG-MAN-MIB", "ciscoConfigManHistoryGroupRev2"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManCLIHistCmdGroup"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManHistNotifyGroup"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManCTIDNotifyGroup"),
        ("CISCO-CONFIG-MAN-MIB", "ciscoConfigManCTIDObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoConfigManMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoConfigManMIBComplianceRev4.setDescription("The compliance statement for entities which implement the Cisco Configuration Management MIB. This compliance module deprecates ciscoConfigManMIBCompliance.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CONFIG-MAN-MIB",
    **{"HistoryEventMedium": HistoryEventMedium,
       "ciscoConfigManMIB": ciscoConfigManMIB,
       "ciscoConfigManMIBObjects": ciscoConfigManMIBObjects,
       "ccmHistory": ccmHistory,
       "ccmHistoryRunningLastChanged": ccmHistoryRunningLastChanged,
       "ccmHistoryRunningLastSaved": ccmHistoryRunningLastSaved,
       "ccmHistoryStartupLastChanged": ccmHistoryStartupLastChanged,
       "ccmHistoryMaxEventEntries": ccmHistoryMaxEventEntries,
       "ccmHistoryEventEntriesBumped": ccmHistoryEventEntriesBumped,
       "ccmHistoryEventTable": ccmHistoryEventTable,
       "ccmHistoryEventEntry": ccmHistoryEventEntry,
       "ccmHistoryEventIndex": ccmHistoryEventIndex,
       "ccmHistoryEventTime": ccmHistoryEventTime,
       "ccmHistoryEventCommandSource": ccmHistoryEventCommandSource,
       "ccmHistoryEventConfigSource": ccmHistoryEventConfigSource,
       "ccmHistoryEventConfigDestination": ccmHistoryEventConfigDestination,
       "ccmHistoryEventTerminalType": ccmHistoryEventTerminalType,
       "ccmHistoryEventTerminalNumber": ccmHistoryEventTerminalNumber,
       "ccmHistoryEventTerminalUser": ccmHistoryEventTerminalUser,
       "ccmHistoryEventTerminalLocation": ccmHistoryEventTerminalLocation,
       "ccmHistoryEventCommandSourceAddress": ccmHistoryEventCommandSourceAddress,
       "ccmHistoryEventVirtualHostName": ccmHistoryEventVirtualHostName,
       "ccmHistoryEventServerAddress": ccmHistoryEventServerAddress,
       "ccmHistoryEventFile": ccmHistoryEventFile,
       "ccmHistoryEventRcpUser": ccmHistoryEventRcpUser,
       "ccmHistoryCLICmdEntriesBumped": ccmHistoryCLICmdEntriesBumped,
       "ccmHistoryEventCommandSourceAddrType": ccmHistoryEventCommandSourceAddrType,
       "ccmHistoryEventCommandSourceAddrRev1": ccmHistoryEventCommandSourceAddrRev1,
       "ccmHistoryEventServerAddrType": ccmHistoryEventServerAddrType,
       "ccmHistoryEventServerAddrRev1": ccmHistoryEventServerAddrRev1,
       "ccmCLIHistory": ccmCLIHistory,
       "ccmCLIHistoryMaxCmdEntries": ccmCLIHistoryMaxCmdEntries,
       "ccmCLIHistoryCmdEntries": ccmCLIHistoryCmdEntries,
       "ccmCLIHistoryCmdEntriesAllowed": ccmCLIHistoryCmdEntriesAllowed,
       "ccmCLIHistoryCommandTable": ccmCLIHistoryCommandTable,
       "ccmCLIHistoryCommandEntry": ccmCLIHistoryCommandEntry,
       "ccmCLIHistoryCommandIndex": ccmCLIHistoryCommandIndex,
       "ccmCLIHistoryCommand": ccmCLIHistoryCommand,
       "ccmCLICfg": ccmCLICfg,
       "ccmCLICfgRunConfNotifEnable": ccmCLICfgRunConfNotifEnable,
       "ccmCTIDObjects": ccmCTIDObjects,
       "ccmCTID": ccmCTID,
       "ccmCTIDLastChangeTime": ccmCTIDLastChangeTime,
       "ccmCTIDWhoChanged": ccmCTIDWhoChanged,
       "ccmCTIDRolledOverNotifEnable": ccmCTIDRolledOverNotifEnable,
       "ciscoConfigManMIBNotificationPrefix": ciscoConfigManMIBNotificationPrefix,
       "ciscoConfigManMIBNotifications": ciscoConfigManMIBNotifications,
       "ciscoConfigManEvent": ciscoConfigManEvent,
       "ccmCLIRunningConfigChanged": ccmCLIRunningConfigChanged,
       "ccmCTIDRolledOver": ccmCTIDRolledOver,
       "ciscoConfigManMIBConformance": ciscoConfigManMIBConformance,
       "ciscoConfigManMIBCompliances": ciscoConfigManMIBCompliances,
       "ciscoConfigManMIBCompliance": ciscoConfigManMIBCompliance,
       "ciscoConfigManMIBComplianceRev2": ciscoConfigManMIBComplianceRev2,
       "ciscoConfigManMIBComplianceRev3": ciscoConfigManMIBComplianceRev3,
       "ciscoConfigManMIBComplianceRev4": ciscoConfigManMIBComplianceRev4,
       "ciscoConfigManMIBGroups": ciscoConfigManMIBGroups,
       "ciscoConfigManHistoryGroup": ciscoConfigManHistoryGroup,
       "ciscoConfigManHistoryGroupRev1": ciscoConfigManHistoryGroupRev1,
       "ciscoConfigManHistNotifyGroup": ciscoConfigManHistNotifyGroup,
       "ciscoConfigManCLIHistCmdGroup": ciscoConfigManCLIHistCmdGroup,
       "ciscoConfigManHistoryGroupRev2": ciscoConfigManHistoryGroupRev2,
       "ciscoConfigManCTIDNotifyGroup": ciscoConfigManCTIDNotifyGroup,
       "ciscoConfigManCTIDObjectGroup": ciscoConfigManCTIDObjectGroup}
)
