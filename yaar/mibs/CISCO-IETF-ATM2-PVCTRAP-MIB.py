# SNMP MIB module (CISCO-IETF-ATM2-PVCTRAP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-ATM2-PVCTRAP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:17 2026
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

(atmInterfaceConfEntry,
 atmVclVci,
 atmVclVpi) = mibBuilder.importSymbols(
    "ATM-MIB",
    "atmInterfaceConfEntry",
    "atmVclVci",
    "atmVclVpi")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIetfAtm2PvctrapMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29)
)
if mibBuilder.loadTexts:
    ciscoIetfAtm2PvctrapMIB.setLastUpdated("9802030000Z")
if mibBuilder.loadTexts:
    ciscoIetfAtm2PvctrapMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfAtm2PvctrapMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfAtm2PvctrapMIB.setDescription("This MIB Module is a supplement to the ATM-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Atm2MIBObjects_ObjectIdentity = ObjectIdentity
atm2MIBObjects = _Atm2MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1)
)
_AtmInterfaceExtTable_Object = MibTable
atmInterfaceExtTable = _AtmInterfaceExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 14)
)
if mibBuilder.loadTexts:
    atmInterfaceExtTable.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceExtTable.setDescription("This table contains ATM interface monitoring information not defined in the atmInterfaceConfTable from the ATM-MIB.")
_AtmInterfaceExtEntry_Object = MibTableRow
atmInterfaceExtEntry = _AtmInterfaceExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 14, 1)
)
if mibBuilder.loadTexts:
    atmInterfaceExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmInterfaceExtEntry.setDescription("An entry extends the atmInterfaceConfEntry defined in ATM MIB. Each entry corresponds to an ATM interface.")
_AtmIntfPvcFailures_Type = Counter32
_AtmIntfPvcFailures_Object = MibTableColumn
atmIntfPvcFailures = _AtmIntfPvcFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 14, 1, 20),
    _AtmIntfPvcFailures_Type()
)
atmIntfPvcFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmIntfPvcFailures.setStatus("current")
if mibBuilder.loadTexts:
    atmIntfPvcFailures.setDescription("The number of times the operational status of a PVCL on this interface has gone down.")
_AtmIntfCurrentlyFailingPVcls_Type = Gauge32
_AtmIntfCurrentlyFailingPVcls_Object = MibTableColumn
atmIntfCurrentlyFailingPVcls = _AtmIntfCurrentlyFailingPVcls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 14, 1, 22),
    _AtmIntfCurrentlyFailingPVcls_Type()
)
atmIntfCurrentlyFailingPVcls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmIntfCurrentlyFailingPVcls.setStatus("current")
if mibBuilder.loadTexts:
    atmIntfCurrentlyFailingPVcls.setDescription("The current number of VCLs on this interface for which there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and an atmVclOperStatus with a value other than `up'.")


class _AtmIntfPvcFailuresTrapEnable_Type(TruthValue):
    """Custom type atmIntfPvcFailuresTrapEnable based on TruthValue"""
    defaultValue = 2


_AtmIntfPvcFailuresTrapEnable_Type.__name__ = "TruthValue"
_AtmIntfPvcFailuresTrapEnable_Object = MibTableColumn
atmIntfPvcFailuresTrapEnable = _AtmIntfPvcFailuresTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 14, 1, 23),
    _AtmIntfPvcFailuresTrapEnable_Type()
)
atmIntfPvcFailuresTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmIntfPvcFailuresTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    atmIntfPvcFailuresTrapEnable.setDescription("Allows the generation of traps in response to PVCL failures on this interface.")


class _AtmIntfPvcNotificationInterval_Type(Integer32):
    """Custom type atmIntfPvcNotificationInterval based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3600),
    )


_AtmIntfPvcNotificationInterval_Type.__name__ = "Integer32"
_AtmIntfPvcNotificationInterval_Object = MibTableColumn
atmIntfPvcNotificationInterval = _AtmIntfPvcNotificationInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 14, 1, 24),
    _AtmIntfPvcNotificationInterval_Type()
)
atmIntfPvcNotificationInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmIntfPvcNotificationInterval.setStatus("current")
if mibBuilder.loadTexts:
    atmIntfPvcNotificationInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    atmIntfPvcNotificationInterval.setDescription("The minimum interval between the sending of cIntfPvcFailuresTrap notifications for this interface.")


class _AtmPreviouslyFailedPVclInterval_Type(Integer32):
    """Custom type atmPreviouslyFailedPVclInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_AtmPreviouslyFailedPVclInterval_Type.__name__ = "Integer32"
_AtmPreviouslyFailedPVclInterval_Object = MibTableColumn
atmPreviouslyFailedPVclInterval = _AtmPreviouslyFailedPVclInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 14, 1, 25),
    _AtmPreviouslyFailedPVclInterval_Type()
)
atmPreviouslyFailedPVclInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmPreviouslyFailedPVclInterval.setStatus("current")
if mibBuilder.loadTexts:
    atmPreviouslyFailedPVclInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    atmPreviouslyFailedPVclInterval.setDescription("The interval for storing the failed time in atmPreviouslyFailedPVclTimeStamp")
_AtmCurrentlyFailingPVclTable_Object = MibTable
atmCurrentlyFailingPVclTable = _AtmCurrentlyFailingPVclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 21)
)
if mibBuilder.loadTexts:
    atmCurrentlyFailingPVclTable.setStatus("current")
if mibBuilder.loadTexts:
    atmCurrentlyFailingPVclTable.setDescription("A table indicating all VCLs for which there is an active row in the atmVclTable having an atmVclConnKind value of `pvc' and an atmVclOperStatus with a value other than `up'.")
_AtmCurrentlyFailingPVclEntry_Object = MibTableRow
atmCurrentlyFailingPVclEntry = _AtmCurrentlyFailingPVclEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 21, 1)
)
atmCurrentlyFailingPVclEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "ATM-MIB", "atmVclVpi"),
    (0, "ATM-MIB", "atmVclVci"),
)
if mibBuilder.loadTexts:
    atmCurrentlyFailingPVclEntry.setStatus("current")
if mibBuilder.loadTexts:
    atmCurrentlyFailingPVclEntry.setDescription("Each entry in this table represents a VCL for which the atmVclRowStatus is `active', the atmVclConnKind is `pvc', and the atmVclOperStatus is other than `up'.")
_AtmCurrentlyFailingPVclTimeStamp_Type = TimeStamp
_AtmCurrentlyFailingPVclTimeStamp_Object = MibTableColumn
atmCurrentlyFailingPVclTimeStamp = _AtmCurrentlyFailingPVclTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 21, 1, 1),
    _AtmCurrentlyFailingPVclTimeStamp_Type()
)
atmCurrentlyFailingPVclTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmCurrentlyFailingPVclTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    atmCurrentlyFailingPVclTimeStamp.setDescription("The time at which this PVCL began to fail.")
_AtmPreviouslyFailedPVclTimeStamp_Type = TimeStamp
_AtmPreviouslyFailedPVclTimeStamp_Object = MibTableColumn
atmPreviouslyFailedPVclTimeStamp = _AtmPreviouslyFailedPVclTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 1, 21, 1, 2),
    _AtmPreviouslyFailedPVclTimeStamp_Type()
)
atmPreviouslyFailedPVclTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    atmPreviouslyFailedPVclTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    atmPreviouslyFailedPVclTimeStamp.setDescription("The time at which this PVCL began to fail during the PVC Notification interval.")
_Atm2MIBTraps_ObjectIdentity = ObjectIdentity
atm2MIBTraps = _Atm2MIBTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 2)
)
_AtmPvcTraps_ObjectIdentity = ObjectIdentity
atmPvcTraps = _AtmPvcTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 2, 1)
)
_AtmPvcTrapsPrefix_ObjectIdentity = ObjectIdentity
atmPvcTrapsPrefix = _AtmPvcTrapsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 2, 1, 0)
)
_Atm2MIBConformance_ObjectIdentity = ObjectIdentity
atm2MIBConformance = _Atm2MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 3)
)
_Atm2MIBGroups_ObjectIdentity = ObjectIdentity
atm2MIBGroups = _Atm2MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 3, 1)
)
_Atm2MIBCompliances_ObjectIdentity = ObjectIdentity
atm2MIBCompliances = _Atm2MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 3, 2)
)
atmInterfaceConfEntry.registerAugmentions(
    ("CISCO-IETF-ATM2-PVCTRAP-MIB",
     "atmInterfaceExtEntry")
)
atmInterfaceExtEntry.setIndexNames(*atmInterfaceConfEntry.getIndexNames())

# Managed Objects groups

atmSwitchServcHostGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 3, 1, 1)
)
atmSwitchServcHostGroup.setObjects(
      *(("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfPvcFailures"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfCurrentlyFailingPVcls"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfPvcFailuresTrapEnable"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfPvcNotificationInterval"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmPreviouslyFailedPVclInterval"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmCurrentlyFailingPVclTimeStamp"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmPreviouslyFailedPVclTimeStamp"))
)
if mibBuilder.loadTexts:
    atmSwitchServcHostGroup.setStatus("current")
if mibBuilder.loadTexts:
    atmSwitchServcHostGroup.setDescription("A collection of objects providing information for a Switch/Service/Host that implements PVC traps for an ATM interfaces.")


# Notification objects

atmIntfPvcFailuresTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 2, 1, 0, 1)
)
atmIntfPvcFailuresTrap.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfPvcFailures"),
        ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmIntfCurrentlyFailingPVcls"))
)
if mibBuilder.loadTexts:
    atmIntfPvcFailuresTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    atmIntfPvcFailuresTrap.setDescription("A notification indicating that one or more PVCLs on this interface has failed since the last cIntfPvcFailuresTrap was sent. If this trap has not been sent for the last cIntfPvcNotificationInterval, then it will be sent on the next increment of cIntfPvcFailures.")


# Notifications groups


# Agent capabilities


# Module compliance

atm2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 29, 3, 2, 1)
)
atm2MIBCompliance.setObjects(
    ("CISCO-IETF-ATM2-PVCTRAP-MIB", "atmSwitchServcHostGroup")
)
if mibBuilder.loadTexts:
    atm2MIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    atm2MIBCompliance.setDescription("The compliance statement for SNMP entities which implement PVC traps.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-ATM2-PVCTRAP-MIB",
    **{"ciscoIetfAtm2PvctrapMIB": ciscoIetfAtm2PvctrapMIB,
       "atm2MIBObjects": atm2MIBObjects,
       "atmInterfaceExtTable": atmInterfaceExtTable,
       "atmInterfaceExtEntry": atmInterfaceExtEntry,
       "atmIntfPvcFailures": atmIntfPvcFailures,
       "atmIntfCurrentlyFailingPVcls": atmIntfCurrentlyFailingPVcls,
       "atmIntfPvcFailuresTrapEnable": atmIntfPvcFailuresTrapEnable,
       "atmIntfPvcNotificationInterval": atmIntfPvcNotificationInterval,
       "atmPreviouslyFailedPVclInterval": atmPreviouslyFailedPVclInterval,
       "atmCurrentlyFailingPVclTable": atmCurrentlyFailingPVclTable,
       "atmCurrentlyFailingPVclEntry": atmCurrentlyFailingPVclEntry,
       "atmCurrentlyFailingPVclTimeStamp": atmCurrentlyFailingPVclTimeStamp,
       "atmPreviouslyFailedPVclTimeStamp": atmPreviouslyFailedPVclTimeStamp,
       "atm2MIBTraps": atm2MIBTraps,
       "atmPvcTraps": atmPvcTraps,
       "atmPvcTrapsPrefix": atmPvcTrapsPrefix,
       "atmIntfPvcFailuresTrap": atmIntfPvcFailuresTrap,
       "atm2MIBConformance": atm2MIBConformance,
       "atm2MIBGroups": atm2MIBGroups,
       "atmSwitchServcHostGroup": atmSwitchServcHostGroup,
       "atm2MIBCompliances": atm2MIBCompliances,
       "atm2MIBCompliance": atm2MIBCompliance}
)
