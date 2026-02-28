# SNMP MIB module (CISCO-VOICE-ANALOG-IF-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-ANALOG-IF-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:15:17 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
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

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVoiceAnalogIfCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 82)
)
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapability.setRevisions(
        ("2003-04-28 00:00",
         "1997-06-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapability.setLastUpdated("200304280000Z")
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapability.setDescription("Agent capabilities for CISCO-VOICE-ANALOG-IF-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoVoiceAnalogIfCapabilityV11R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 82, 1)
)
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapabilityV11R03.setProductRelease("Cisco IOS 11.3")
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapabilityV11R03.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfCapabilityV11R03.setDescription("Cisco Voice Analog Interface MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-ANALOG-IF-CAPABILITY",
    **{"ciscoVoiceAnalogIfCapability": ciscoVoiceAnalogIfCapability,
       "ciscoVoiceAnalogIfCapabilityV11R03": ciscoVoiceAnalogIfCapabilityV11R03}
)
