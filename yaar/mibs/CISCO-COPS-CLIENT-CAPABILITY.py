# SNMP MIB module (CISCO-COPS-CLIENT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-COPS-CLIENT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:07 2026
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

ciscoCopsClientCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 313)
)
if mibBuilder.loadTexts:
    ciscoCopsClientCapability.setRevisions(
        ("2004-03-30 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCopsClientCapability.setLastUpdated("200403300000Z")
if mibBuilder.loadTexts:
    ciscoCopsClientCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCopsClientCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCopsClientCapability.setDescription("The capabilities description of CISCO-COPS-CLIENT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ccopsClientCapCatOSV53R2Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 313, 1)
)
if mibBuilder.loadTexts:
    ccopsClientCapCatOSV53R2Cat6k.setProductRelease("Cisco CatOS 5.3(2).")
if mibBuilder.loadTexts:
    ccopsClientCapCatOSV53R2Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccopsClientCapCatOSV53R2Cat6k.setDescription("CISCO-COPS-CLIENT-MIB capabilities.")

ccopsClientCapCatOSV61R1Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 313, 2)
)
if mibBuilder.loadTexts:
    ccopsClientCapCatOSV61R1Cat6k.setProductRelease("Cisco CatOS 6.1(1).")
if mibBuilder.loadTexts:
    ccopsClientCapCatOSV61R1Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccopsClientCapCatOSV61R1Cat6k.setDescription("CISCO-COPS-CLIENT-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-COPS-CLIENT-CAPABILITY",
    **{"ciscoCopsClientCapability": ciscoCopsClientCapability,
       "ccopsClientCapCatOSV53R2Cat6k": ccopsClientCapCatOSV53R2Cat6k,
       "ccopsClientCapCatOSV61R1Cat6k": ccopsClientCapCatOSV61R1Cat6k}
)
