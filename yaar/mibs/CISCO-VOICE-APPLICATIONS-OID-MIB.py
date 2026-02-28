# SNMP MIB module (CISCO-VOICE-APPLICATIONS-OID-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-APPLICATIONS-OID-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:15:24 2026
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

(ciscoModules,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoModules")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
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

ciscoVoiceApplicationsOIDMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 5)
)
if mibBuilder.loadTexts:
    ciscoVoiceApplicationsOIDMIB.setRevisions(
        ("2004-06-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVoiceApplicationsOIDMIB.setLastUpdated("200406170000Z")
if mibBuilder.loadTexts:
    ciscoVoiceApplicationsOIDMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceApplicationsOIDMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-itm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceApplicationsOIDMIB.setDescription("This module defines the object identifiers that are assigned to various Cisco voice applications. Voice applications include call agents and other voice application products. Call agents are call processing components of a device in a IP telephony and VoIP network.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CvaMIBOids_ObjectIdentity = ObjectIdentity
cvaMIBOids = _CvaMIBOids_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 5, 1)
)
_CiscoCallManager_ObjectIdentity = ObjectIdentity
ciscoCallManager = _CiscoCallManager_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 5, 1, 1)
)
_CiscoCallManagerExpress_ObjectIdentity = ObjectIdentity
ciscoCallManagerExpress = _CiscoCallManagerExpress_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 5, 1, 2)
)
_CiscoSRST_ObjectIdentity = ObjectIdentity
ciscoSRST = _CiscoSRST_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 5, 1, 3)
)
_CiscoBTS_ObjectIdentity = ObjectIdentity
ciscoBTS = _CiscoBTS_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 5, 1, 4)
)
_CiscoCSPS_ObjectIdentity = ObjectIdentity
ciscoCSPS = _CiscoCSPS_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 5, 1, 5)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-APPLICATIONS-OID-MIB",
    **{"ciscoVoiceApplicationsOIDMIB": ciscoVoiceApplicationsOIDMIB,
       "cvaMIBOids": cvaMIBOids,
       "ciscoCallManager": ciscoCallManager,
       "ciscoCallManagerExpress": ciscoCallManagerExpress,
       "ciscoSRST": ciscoSRST,
       "ciscoBTS": ciscoBTS,
       "ciscoCSPS": ciscoCSPS}
)
