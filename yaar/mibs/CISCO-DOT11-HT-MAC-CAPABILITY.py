# SNMP MIB module (CISCO-DOT11-HT-MAC-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-HT-MAC-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:12:53 2026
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

cDot11HtMacCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 550)
)
if mibBuilder.loadTexts:
    cDot11HtMacCapability.setRevisions(
        ("2007-07-26 00:00",)
    )
if mibBuilder.loadTexts:
    cDot11HtMacCapability.setLastUpdated("200707260000Z")
if mibBuilder.loadTexts:
    cDot11HtMacCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cDot11HtMacCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    cDot11HtMacCapability.setDescription("Agent capabilities for CISCO-DOT11-HT-MAC-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cDot11HtMacCapabilityV12R0410BJA = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 550, 1)
)
if mibBuilder.loadTexts:
    cDot11HtMacCapabilityV12R0410BJA.setProductRelease("""\
Cisco IOS 12.4(10b)JA for the AP1250 802.11 
                         Access Points""")
if mibBuilder.loadTexts:
    cDot11HtMacCapabilityV12R0410BJA.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDot11HtMacCapabilityV12R0410BJA.setDescription("Cisco DOT11 HT MAC MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-HT-MAC-CAPABILITY",
    **{"cDot11HtMacCapability": cDot11HtMacCapability,
       "cDot11HtMacCapabilityV12R0410BJA": cDot11HtMacCapabilityV12R0410BJA}
)
