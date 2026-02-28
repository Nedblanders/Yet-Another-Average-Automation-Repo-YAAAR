# SNMP MIB module (CISCO-SLB-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SLB-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:40 2026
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

ciscoSlbExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 496)
)
if mibBuilder.loadTexts:
    ciscoSlbExtCapability.setRevisions(
        ("2008-07-02 00:00",
         "2008-02-07 00:00",
         "2006-12-08 00:00",
         "2006-02-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSlbExtCapability.setLastUpdated("200807020000Z")
if mibBuilder.loadTexts:
    ciscoSlbExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSlbExtCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoSlbExtCapability.setDescription("The capabilities description of CISCO-SLB-EXT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSlbExtCapabilityACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 496, 1)
)
if mibBuilder.loadTexts:
    ciscoSlbExtCapabilityACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoSlbExtCapabilityACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbExtCapabilityACSWV03R000.setDescription("ACSW (Application Control Software) 3.0 CISCO SLB MIB capabilities")

ciscoSlbExtCapabilityACSWV300RA12 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 496, 2)
)
if mibBuilder.loadTexts:
    ciscoSlbExtCapabilityACSWV300RA12.setProductRelease("""\
ACSW (Application Control Software)
                version 3.0(0)A1(2).""")
if mibBuilder.loadTexts:
    ciscoSlbExtCapabilityACSWV300RA12.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbExtCapabilityACSWV300RA12.setDescription("Agent capability for CISCO-SLB-EXT-MIB for ACE(Application Control Engine) module.")

ciscoSlbExtCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 496, 3)
)
if mibBuilder.loadTexts:
    ciscoSlbExtCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                    for ACE 4710 Application Control Engine 
                    Appliance""")
if mibBuilder.loadTexts:
    ciscoSlbExtCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbExtCapc4710aceVA1R700.setDescription("Agent capability for CISCO-SLB-EXT-MIB for ACE(Application Control Engine) appliance.")

ciscoSlbExtCapc4710aceVA3R100 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 496, 4)
)
if mibBuilder.loadTexts:
    ciscoSlbExtCapc4710aceVA3R100.setProductRelease("""\
ACSW (Application Control Software) A3(1.0)
                    for ACE 4710 Application Control Engine 
                    Appliance""")
if mibBuilder.loadTexts:
    ciscoSlbExtCapc4710aceVA3R100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbExtCapc4710aceVA3R100.setDescription("Agent capability for CISCO-SLB-EXT-MIB for ACE(Application Control Engine) appliance.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SLB-EXT-CAPABILITY",
    **{"ciscoSlbExtCapability": ciscoSlbExtCapability,
       "ciscoSlbExtCapabilityACSWV03R000": ciscoSlbExtCapabilityACSWV03R000,
       "ciscoSlbExtCapabilityACSWV300RA12": ciscoSlbExtCapabilityACSWV300RA12,
       "ciscoSlbExtCapc4710aceVA1R700": ciscoSlbExtCapc4710aceVA1R700,
       "ciscoSlbExtCapc4710aceVA3R100": ciscoSlbExtCapc4710aceVA3R100}
)
