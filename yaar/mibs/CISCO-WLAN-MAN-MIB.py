# SNMP MIB module (CISCO-WLAN-MAN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WLAN-MAN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:22:31 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoWlanManMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415)
)
if mibBuilder.loadTexts:
    ciscoWlanManMIB.setRevisions(
        ("2004-03-22 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWlanManMIB.setLastUpdated("200403220000Z")
if mibBuilder.loadTexts:
    ciscoWlanManMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoWlanManMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS Email: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoWlanManMIB.setDescription("This MIB module provides network management and configuration support for IEEE 802.11 Wireless LAN devices. ACRONYMS HTTP Hypertext Transfer Protocol.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWlanManMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoWlanManMIBNotifs = _CiscoWlanManMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 0)
)
_CiscoWlanManMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWlanManMIBObjects = _CiscoWlanManMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 1)
)
_CwmDeviceConfig_ObjectIdentity = ObjectIdentity
cwmDeviceConfig = _CwmDeviceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 1, 1)
)
_CwmHttpServerEnabled_Type = TruthValue
_CwmHttpServerEnabled_Object = MibScalar
cwmHttpServerEnabled = _CwmHttpServerEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 1, 1, 1),
    _CwmHttpServerEnabled_Type()
)
cwmHttpServerEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmHttpServerEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cwmHttpServerEnabled.setDescription("This object enables the HTTP Web server as follows: 'true' - HTTP Web server function is enabled, 'false' - HTTP Web server function is disabled.")
_CwmTelnetLoginEnabled_Type = TruthValue
_CwmTelnetLoginEnabled_Object = MibScalar
cwmTelnetLoginEnabled = _CwmTelnetLoginEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 1, 1, 2),
    _CwmTelnetLoginEnabled_Type()
)
cwmTelnetLoginEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwmTelnetLoginEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cwmTelnetLoginEnabled.setDescription("This object enables the telnet console login as follows: 'true' - telnet console login is enabled, 'false' - telnet console login is disabled.")
_CwmNetworkConfig_ObjectIdentity = ObjectIdentity
cwmNetworkConfig = _CwmNetworkConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 1, 2)
)
_CiscoWlanManMIBConform_ObjectIdentity = ObjectIdentity
ciscoWlanManMIBConform = _CiscoWlanManMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 2)
)
_CiscoWlanManMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWlanManMIBCompliances = _CiscoWlanManMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 2, 1)
)
_CiscoWlanManMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWlanManMIBGroups = _CiscoWlanManMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 2, 2)
)

# Managed Objects groups

cwmWirelessDeviceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 2, 2, 1)
)
cwmWirelessDeviceGroup.setObjects(
      *(("CISCO-WLAN-MAN-MIB", "cwmHttpServerEnabled"),
        ("CISCO-WLAN-MAN-MIB", "cwmTelnetLoginEnabled"))
)
if mibBuilder.loadTexts:
    cwmWirelessDeviceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwmWirelessDeviceGroup.setDescription("Configuration for Wireless LAN Access Points and bridges.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWlanManMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 415, 2, 1, 1)
)
ciscoWlanManMIBCompliance.setObjects(
    ("CISCO-WLAN-MAN-MIB", "cwmWirelessDeviceGroup")
)
if mibBuilder.loadTexts:
    ciscoWlanManMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWlanManMIBCompliance.setDescription("The compliance statement for the ciscoWlanManMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WLAN-MAN-MIB",
    **{"ciscoWlanManMIB": ciscoWlanManMIB,
       "ciscoWlanManMIBNotifs": ciscoWlanManMIBNotifs,
       "ciscoWlanManMIBObjects": ciscoWlanManMIBObjects,
       "cwmDeviceConfig": cwmDeviceConfig,
       "cwmHttpServerEnabled": cwmHttpServerEnabled,
       "cwmTelnetLoginEnabled": cwmTelnetLoginEnabled,
       "cwmNetworkConfig": cwmNetworkConfig,
       "ciscoWlanManMIBConform": ciscoWlanManMIBConform,
       "ciscoWlanManMIBCompliances": ciscoWlanManMIBCompliances,
       "ciscoWlanManMIBCompliance": ciscoWlanManMIBCompliance,
       "ciscoWlanManMIBGroups": ciscoWlanManMIBGroups,
       "cwmWirelessDeviceGroup": cwmWirelessDeviceGroup}
)
