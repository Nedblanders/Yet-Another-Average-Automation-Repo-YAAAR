# SNMP MIB module (CISCO-VOICE-DIAL-CONTROL-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-DIAL-CONTROL-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:15:57 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVoiceDialControlCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 83)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapability.setRevisions(
        ("2009-03-31 00:00",
         "2006-11-16 00:00",
         "2005-07-25 00:00",
         "1999-07-12 00:00",
         "1998-01-09 00:00",
         "1997-06-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapability.setLastUpdated("200903310000Z")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapability.setDescription("Agent capabilities for CISCO-VOICE-DIAL-CONTROL-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoVoiceDialControlCapabilityV11R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 83, 1)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV11R03.setProductRelease("Cisco IOS 11.3")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV11R03.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV11R03.setDescription("Cisco Voice Dial Control MIB capabilities.")

ciscoVoiceDialControlCapabilityV11R03Rev1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 83, 2)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV11R03Rev1.setProductRelease("Cisco IOS 11.3")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV11R03Rev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV11R03Rev1.setDescription("Cisco Voice Dial Control MIB capabilities.")

ciscoVoiceDialControlCapabilityV12R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 83, 3)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV12R00.setProductRelease("Cisco IOS 12.0(5)")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV12R00.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV12R00.setDescription("Cisco Voice Dial Control MIB capabilities.")

ciscoVoiceDialControlCapabilityV12R00Rev1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 83, 4)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV12R00Rev1.setProductRelease("Cisco IOS 12.0(5)")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV12R00Rev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV12R00Rev1.setDescription("Cisco Voice Dial Control MIB capabilities.")

ciscoVoiceDialControlCapabilityV124R03T5400 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 83, 5)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV124R03T5400.setProductRelease("Cisco IOS 12.4(3)T on AS5400")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV124R03T5400.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapabilityV124R03T5400.setDescription("Cisco Voice Dial Control MIB capabilities supporting GSM AMR-NB codec.")

ciscoVoiceDialControlCapV12R04 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 83, 6)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapV12R04.setProductRelease("Cisco IOS 12.4 for all platforms except IAD2420")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapV12R04.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapV12R04.setDescription("Cisco Voice Dial Control MIB capabilities.")

ciscoVoiceDialControlCapV12R04Rev1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 83, 7)
)
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapV12R04Rev1.setProductRelease("Cisco IOS 12.4T")
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapV12R04Rev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceDialControlCapV12R04Rev1.setDescription("Cisco Voice Dial Control MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-DIAL-CONTROL-CAPABILITY",
    **{"ciscoVoiceDialControlCapability": ciscoVoiceDialControlCapability,
       "ciscoVoiceDialControlCapabilityV11R03": ciscoVoiceDialControlCapabilityV11R03,
       "ciscoVoiceDialControlCapabilityV11R03Rev1": ciscoVoiceDialControlCapabilityV11R03Rev1,
       "ciscoVoiceDialControlCapabilityV12R00": ciscoVoiceDialControlCapabilityV12R00,
       "ciscoVoiceDialControlCapabilityV12R00Rev1": ciscoVoiceDialControlCapabilityV12R00Rev1,
       "ciscoVoiceDialControlCapabilityV124R03T5400": ciscoVoiceDialControlCapabilityV124R03T5400,
       "ciscoVoiceDialControlCapV12R04": ciscoVoiceDialControlCapV12R04,
       "ciscoVoiceDialControlCapV12R04Rev1": ciscoVoiceDialControlCapV12R04Rev1}
)
