# SNMP MIB module (CISCO-SYSLOG-EVENT-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SYSLOG-EVENT-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:05 2026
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

(SyslogSeverity,) = mibBuilder.importSymbols(
    "CISCO-SYSLOG-MIB",
    "SyslogSeverity")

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

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSyslogEventExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 270)
)
if mibBuilder.loadTexts:
    ciscoSyslogEventExtMIB.setRevisions(
        ("2002-02-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSyslogEventExtMIB.setLastUpdated("200202120000Z")
if mibBuilder.loadTexts:
    ciscoSyslogEventExtMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoSyslogEventExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSyslogEventExtMIB.setDescription("This MIB module extends the Cisco Syslog MIB and provides network management support to handle and process Syslog messages as device events.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CslogEventDisposition(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("none", 0),
          ("count", 1),
          ("display", 2),
          ("notify", 3))
    )
    if mibBuilder.loadTexts:
        description = "This definition specifies the manner in which a Syslog message should be handled by the system as a device event. Events are first recorded by the Syslog subsystem, and then they can be counted, displayed on the console, or forward to external device. The four disposition mechanisms are: none(0) - Record only, no further handling. count(1) - All Syslog messages received after this bit is set will be counted according to their corresponding event types. display(2) - All Syslog messages received after this bit is set will be displayed on the device console, HTML console or WEB pages (pending on severity level configuration of each display types). notify(3) - All Syslog messages received after this bit is set will cause notification to be sent."


# MIB Managed Objects in the order of their OIDs

_CiscoSyslogEventExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSyslogEventExtMIBObjects = _CiscoSyslogEventExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1)
)
_CslogEventConfig_ObjectIdentity = ObjectIdentity
cslogEventConfig = _CslogEventConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1)
)


class _CslogEventDetailDefault_Type(Integer32):
    """Custom type cslogEventDetailDefault based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("noDisplay", 1),
          ("sparseDetail", 2),
          ("normalDetail", 3),
          ("verboseDetail", 4),
          ("exhaustiveDetail", 5))
    )


_CslogEventDetailDefault_Type.__name__ = "Integer32"
_CslogEventDetailDefault_Object = MibScalar
cslogEventDetailDefault = _CslogEventDetailDefault_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 1),
    _CslogEventDetailDefault_Type()
)
cslogEventDetailDefault.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslogEventDetailDefault.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventDetailDefault.setDescription("This object defines the detail level at which Syslog messages are displayed on the console or HTML user interface. Detail level classifications are: noDisplay(1) - No display at all. sparseDetail(2) - Minimum detail. normalDetail(3) - General detail. verboseDetail(4) - Verbose detail. exhaustiveDetail(5) - Full detail.")


class _CslogEventSeverityDispConsole_Type(SyslogSeverity):
    """Custom type cslogEventSeverityDispConsole based on SyslogSeverity"""
    defaultValue = 7


_CslogEventSeverityDispConsole_Type.__name__ = "SyslogSeverity"
_CslogEventSeverityDispConsole_Object = MibScalar
cslogEventSeverityDispConsole = _CslogEventSeverityDispConsole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 2),
    _CslogEventSeverityDispConsole_Type()
)
cslogEventSeverityDispConsole.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslogEventSeverityDispConsole.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventSeverityDispConsole.setDescription("This object indicates which syslog severity level messages can be displayed on the console. A high severity value implies a low severity. If the display bit on the object cslogEventDisposition is set for this severity, all messages have severity values less than or equal to clogMaxSeverity and this object will be displayed on the console.")


class _CslogEventSeverityDispHtmlGUI_Type(SyslogSeverity):
    """Custom type cslogEventSeverityDispHtmlGUI based on SyslogSeverity"""
    defaultValue = 7


_CslogEventSeverityDispHtmlGUI_Type.__name__ = "SyslogSeverity"
_CslogEventSeverityDispHtmlGUI_Object = MibScalar
cslogEventSeverityDispHtmlGUI = _CslogEventSeverityDispHtmlGUI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 3),
    _CslogEventSeverityDispHtmlGUI_Type()
)
cslogEventSeverityDispHtmlGUI.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslogEventSeverityDispHtmlGUI.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventSeverityDispHtmlGUI.setDescription("This object indicates which syslog severity level messages can be displayed on the event log GUI. A high severity value implies a low severity. If the display bit on the object cslogEventDisposition is set for this severity, all messages have severity values less than or equal to clogMaxSeverity and this object will be displayed on the event log GUI web pages.")


class _CslogEventSeverityDispHtmlConsol_Type(SyslogSeverity):
    """Custom type cslogEventSeverityDispHtmlConsol based on SyslogSeverity"""
    defaultValue = 7


_CslogEventSeverityDispHtmlConsol_Type.__name__ = "SyslogSeverity"
_CslogEventSeverityDispHtmlConsol_Object = MibScalar
cslogEventSeverityDispHtmlConsol = _CslogEventSeverityDispHtmlConsol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 4),
    _CslogEventSeverityDispHtmlConsol_Type()
)
cslogEventSeverityDispHtmlConsol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslogEventSeverityDispHtmlConsol.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventSeverityDispHtmlConsol.setDescription("This object indicates which syslog severity level messages can be displayed on the HTML event log console. A high severity value implies a low severity. If the display bit on the object cslogEventDisposition is set for this severity, all messages have severity values less than or equal to clogMaxSeverity and this object will be displayed on the GUI browser console page.")
_CslogEventDispositionTable_Object = MibTable
cslogEventDispositionTable = _CslogEventDispositionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cslogEventDispositionTable.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventDispositionTable.setDescription("This table contains parameters to configure Syslog message disposition mechanisms and keep message counts.")
_CslogEventDispositionEntry_Object = MibTableRow
cslogEventDispositionEntry = _CslogEventDispositionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 5, 1)
)
cslogEventDispositionEntry.setIndexNames(
    (0, "CISCO-SYSLOG-EVENT-EXT-MIB", "cslogEventDispositionSeverity"),
)
if mibBuilder.loadTexts:
    cslogEventDispositionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventDispositionEntry.setDescription("There is one entry per Syslog severity in the cslogEventDispositionTable. Each entry contains parameters for message disposition and count.")
_CslogEventDispositionSeverity_Type = SyslogSeverity
_CslogEventDispositionSeverity_Object = MibTableColumn
cslogEventDispositionSeverity = _CslogEventDispositionSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 5, 1, 1),
    _CslogEventDispositionSeverity_Type()
)
cslogEventDispositionSeverity.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslogEventDispositionSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventDispositionSeverity.setDescription("This object defines the Syslog serverity.")


class _CslogEventDisposition_Type(CslogEventDisposition):
    """Custom type cslogEventDisposition based on CslogEventDisposition"""
    defaultBinValue = "1"


_CslogEventDisposition_Type.__name__ = "CslogEventDisposition"
_CslogEventDisposition_Object = MibTableColumn
cslogEventDisposition = _CslogEventDisposition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 5, 1, 2),
    _CslogEventDisposition_Type()
)
cslogEventDisposition.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslogEventDisposition.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventDisposition.setDescription("This object defines the disposition method for Syslog messages of a specific severity.")
_CslogEventDispositionCount_Type = Counter32
_CslogEventDispositionCount_Object = MibTableColumn
cslogEventDispositionCount = _CslogEventDispositionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 1, 1, 5, 1, 3),
    _CslogEventDispositionCount_Type()
)
cslogEventDispositionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslogEventDispositionCount.setStatus("current")
if mibBuilder.loadTexts:
    cslogEventDispositionCount.setDescription("This is the number of Syslog messages of a specific severity.")
_CiscoSlogEventExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSlogEventExtMIBConformance = _CiscoSlogEventExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 2)
)
_CiscoSlogEventExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSlogEventExtMIBCompliances = _CiscoSlogEventExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 2, 1)
)
_CiscoSlogEventExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSlogEventExtMIBGroups = _CiscoSlogEventExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 2, 2)
)

# Managed Objects groups

ciscoSlogEventExtConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 2, 2, 1)
)
ciscoSlogEventExtConfigGroup.setObjects(
      *(("CISCO-SYSLOG-EVENT-EXT-MIB", "cslogEventDetailDefault"),
        ("CISCO-SYSLOG-EVENT-EXT-MIB", "cslogEventSeverityDispConsole"),
        ("CISCO-SYSLOG-EVENT-EXT-MIB", "cslogEventSeverityDispHtmlGUI"),
        ("CISCO-SYSLOG-EVENT-EXT-MIB", "cslogEventSeverityDispHtmlConsol"),
        ("CISCO-SYSLOG-EVENT-EXT-MIB", "cslogEventDisposition"))
)
if mibBuilder.loadTexts:
    ciscoSlogEventExtConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlogEventExtConfigGroup.setDescription("These are objects supporting Syslog event configuration.")

ciscoSlogEventExtStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 2, 2, 2)
)
ciscoSlogEventExtStatsGroup.setObjects(
    ("CISCO-SYSLOG-EVENT-EXT-MIB", "cslogEventDispositionCount")
)
if mibBuilder.loadTexts:
    ciscoSlogEventExtStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSlogEventExtStatsGroup.setDescription("These are objects to provide Syslog event statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSlogEventExtCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 270, 2, 1, 1)
)
ciscoSlogEventExtCompliance.setObjects(
      *(("CISCO-SYSLOG-EVENT-EXT-MIB", "ciscoSlogEventExtConfigGroup"),
        ("CISCO-SYSLOG-EVENT-EXT-MIB", "ciscoSlogEventExtStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlogEventExtCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlogEventExtCompliance.setDescription("The compliance statement for the cslogEventExt groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SYSLOG-EVENT-EXT-MIB",
    **{"CslogEventDisposition": CslogEventDisposition,
       "ciscoSyslogEventExtMIB": ciscoSyslogEventExtMIB,
       "ciscoSyslogEventExtMIBObjects": ciscoSyslogEventExtMIBObjects,
       "cslogEventConfig": cslogEventConfig,
       "cslogEventDetailDefault": cslogEventDetailDefault,
       "cslogEventSeverityDispConsole": cslogEventSeverityDispConsole,
       "cslogEventSeverityDispHtmlGUI": cslogEventSeverityDispHtmlGUI,
       "cslogEventSeverityDispHtmlConsol": cslogEventSeverityDispHtmlConsol,
       "cslogEventDispositionTable": cslogEventDispositionTable,
       "cslogEventDispositionEntry": cslogEventDispositionEntry,
       "cslogEventDispositionSeverity": cslogEventDispositionSeverity,
       "cslogEventDisposition": cslogEventDisposition,
       "cslogEventDispositionCount": cslogEventDispositionCount,
       "ciscoSlogEventExtMIBConformance": ciscoSlogEventExtMIBConformance,
       "ciscoSlogEventExtMIBCompliances": ciscoSlogEventExtMIBCompliances,
       "ciscoSlogEventExtCompliance": ciscoSlogEventExtCompliance,
       "ciscoSlogEventExtMIBGroups": ciscoSlogEventExtMIBGroups,
       "ciscoSlogEventExtConfigGroup": ciscoSlogEventExtConfigGroup,
       "ciscoSlogEventExtStatsGroup": ciscoSlogEventExtStatsGroup}
)
