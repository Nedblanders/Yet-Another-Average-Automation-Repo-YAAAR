# SNMP MIB module (CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:11 2026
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

ciscoTelepresenceExchangeSystemCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 615)
)
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemCapability.setRevisions(
        ("2013-04-11 00:00",
         "2012-08-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemCapability.setLastUpdated("201304150000Z")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-txbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTelepresenceExchangeSystemCapability.setDescription("Agent capabilities for CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoTelepresenceCapabilityCTXV120 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 615, 1)
)
if mibBuilder.loadTexts:
    ciscoTelepresenceCapabilityCTXV120.setProductRelease("""\
OS=TELEPRESENCE EXCHANGE SYSTEM
                     OSVERSION=1.2.0
                     PLATFORM=TelePresence (TP)
                     INTERFACE=None""")
if mibBuilder.loadTexts:
    ciscoTelepresenceCapabilityCTXV120.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceCapabilityCTXV120.setDescription("TELEPRESENCE EXCHANGE SYSTEM MIB Capabilities")

ciscoTelepresenceCapabilityCTXV130 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 615, 2)
)
if mibBuilder.loadTexts:
    ciscoTelepresenceCapabilityCTXV130.setProductRelease("""\
OS=TELEPRESENCE EXCHANGE SYSTEM
                     OSVERSION=1.3.0
                     PLATFORM=TelePresence (TP)
                     INTERFACE=None""")
if mibBuilder.loadTexts:
    ciscoTelepresenceCapabilityCTXV130.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceCapabilityCTXV130.setDescription("TELEPRESENCE EXCHANGE SYSTEM MIB Capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TELEPRESENCE-EXCHANGE-SYSTEM-CAPABILITY",
    **{"ciscoTelepresenceExchangeSystemCapability": ciscoTelepresenceExchangeSystemCapability,
       "ciscoTelepresenceCapabilityCTXV120": ciscoTelepresenceCapabilityCTXV120,
       "ciscoTelepresenceCapabilityCTXV130": ciscoTelepresenceCapabilityCTXV130}
)
