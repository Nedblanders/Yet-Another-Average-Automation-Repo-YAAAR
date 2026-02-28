# SNMP MIB module (CISCO-VSI-CONTROLLER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VSI-CONTROLLER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:17:36 2026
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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVSIControllerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 141)
)
if mibBuilder.loadTexts:
    ciscoVSIControllerMIB.setLastUpdated("9906080000Z")
if mibBuilder.loadTexts:
    ciscoVSIControllerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVSIControllerMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVSIControllerMIB.setDescription("This MIB module is used for configuring ATM Capable Switch to be aware of VSI Controller information. Terminolgies used: VSI - Virtual Switch Interface, a hardware-independent switch control protocol. This allows a Switch(node) to be controlled by a multiple controllers such as PNNI,LSC. These control planes can be internal or external to the switch.The VSI interface defines the messages and associated functions which allow communication between the controller and the switch.This interface is expected to support all types of connections (voice,data,frame relay,ATM) for PVCs, SPVCs and SVCs. VSI Master - software component which requests connections and receives switch generic information. This controls one or more VSI Slaves. This may run on the switch or a dedicated controller platform. This is the master module.It performs the interface to the higher layer networking software and handles all VSI related functions. VSI Slave - software component which converts generic connection requests into hardware specific requests and hardware specific information into generic information. This runs on the switch.a A centralized slave has a single point of control for making connections and controlling interfaces, while a distributed slave allows for multiple slaves to coexist on the same switch. Controller - Software ( and possibly hardware) which manages topology and network resources and performs VSI Master fucntion. This performs source routing for ent-to-end SVCs, including general call acceptance GCAC,setup calls with other controllers. PNNI and MPLS are examples for the Controller. Controller Shelf - A controller shelf is a switch containing atleast one VSI Controller which is controlling a different switch.It will also, typically, contain 'local' controllers for itself.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CvcControllerShelfLocation(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("external", 2))
    )

    if mibBuilder.loadTexts:
        description = "The location of the Controller Shelf. internal(1) - controller resides on the same shelf as the switch. external(2) - controller resides on the external platform. The controller shelf is connected to the switch by an ATM link."


class CvcControllerType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("par", 1),
          ("pnni", 2),
          ("lsc", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type of the controller which is a VSI Master. The Possible values are : par(1) - Portable Auto Route(PAR). This is a VSI Master controller implementing Cisco Proprietary protocol for network routing and topology in a Network containing only Cisco Switches. pnni(2) - Private Network-to-Network Interface (PNNI) controller. The PNNI protocol is used between private ATM Switches and between groups of ATM switches. This protocol is defined for distributing topology information between switches and clusters of switches. lsc(3) - Label Switch Controller(TSC).The LSC Implements MPLS (Multi Protocol Label Switching) protocol. The LSC is a router which is capable of controlling the operation of a separate ATM switch so that the two of them together function as a single ATM-LSR(ATM Label Switch Router). The LSC controls the operation of the ATM Switch using a 'Switch Control Protocol', which allows the LSC to setup and remove cross-connects on the ATM switch, to discover the configuration and capabilities of the controlled switch, and to gather statistics from the controlled switch."


# MIB Managed Objects in the order of their OIDs

_CvcMIBObjects_ObjectIdentity = ObjectIdentity
cvcMIBObjects = _CvcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1)
)
_CvcConfController_ObjectIdentity = ObjectIdentity
cvcConfController = _CvcConfController_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1)
)
_CvcConfTable_Object = MibTable
cvcConfTable = _CvcConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvcConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfTable.setDescription("This table contains the entries for VSI Controllers. This table is used for informing the VSI Slaves about the existence of VSI Controllers and how the VSI slaves can reach the controller. The information in these entries are advertised to all the VSI Slaves using a system dependent implementation when an entry is created/activated.")
_CvcConfEntry_Object = MibTableRow
cvcConfEntry = _CvcConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1)
)
cvcConfEntry.setIndexNames(
    (0, "CISCO-VSI-CONTROLLER-MIB", "cvcConfControllerID"),
)
if mibBuilder.loadTexts:
    cvcConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfEntry.setDescription("An entry for a VSI Controller. The entries in this table are created by setting the cvcConfRowStatus object to 'createAndGo(4)'. The entries in this table are deleted by setting the cvcConfRowStatus object to 'destroy(6)'. The entries are can be created/modified/deleted through the Command Line Interface(CLI) also.")


class _CvcConfControllerID_Type(Integer32):
    """Custom type cvcConfControllerID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvcConfControllerID_Type.__name__ = "Integer32"
_CvcConfControllerID_Object = MibTableColumn
cvcConfControllerID = _CvcConfControllerID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 1),
    _CvcConfControllerID_Type()
)
cvcConfControllerID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvcConfControllerID.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfControllerID.setDescription("This is the unique value for VSI Controller(VSI Master). The VSI Slave uses this value in the message to identify the VSI Master controller.")
_CvcConfControllerType_Type = CvcControllerType
_CvcConfControllerType_Object = MibTableColumn
cvcConfControllerType = _CvcConfControllerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 2),
    _CvcConfControllerType_Type()
)
cvcConfControllerType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcConfControllerType.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfControllerType.setDescription("This object identifies the controller type. This object may not be modified if the associated cvcConfRowStatus is equal to 'active(1)'.")
_CvcConfControllerShelfLocation_Type = CvcControllerShelfLocation
_CvcConfControllerShelfLocation_Object = MibTableColumn
cvcConfControllerShelfLocation = _CvcConfControllerShelfLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 3),
    _CvcConfControllerShelfLocation_Type()
)
cvcConfControllerShelfLocation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcConfControllerShelfLocation.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfControllerShelfLocation.setDescription("This identifies the location of the controller shelf. This Object can be set only during row creation.")


class _CvcConfControllerLocation_Type(Integer32):
    """Custom type cvcConfControllerLocation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CvcConfControllerLocation_Type.__name__ = "Integer32"
_CvcConfControllerLocation_Object = MibTableColumn
cvcConfControllerLocation = _CvcConfControllerLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 4),
    _CvcConfControllerLocation_Type()
)
cvcConfControllerLocation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcConfControllerLocation.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfControllerLocation.setDescription("This identifies the location of the controller. This object might contain the logical slot number of the Module where the controller is running on the same shelf as the switch. This object might contain the value of the interface on the module where the controller is running on an external shelf connected to the switch. This object may not be modified if the associated cvcConfRowStatus is equal to 'active(1)'.")
_CvcConfControllerName_Type = DisplayString
_CvcConfControllerName_Object = MibTableColumn
cvcConfControllerName = _CvcConfControllerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 5),
    _CvcConfControllerName_Type()
)
cvcConfControllerName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcConfControllerName.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfControllerName.setDescription("This is the name choosen by the user for the VSI Controller. This object contains Octet string of length zero, if the user does not set the value for this object. This object may not be modified if the associated cvcConfRowStatus is equal to 'active(1)'.")


class _CvcConfVpi_Type(Integer32):
    """Custom type cvcConfVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CvcConfVpi_Type.__name__ = "Integer32"
_CvcConfVpi_Object = MibTableColumn
cvcConfVpi = _CvcConfVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 6),
    _CvcConfVpi_Type()
)
cvcConfVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcConfVpi.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfVpi.setDescription("This is the Virtual Path Identifier(VPI) used for connecting to the controller which is external to the switch. This object has significance only if cvcConfControllerShelfLocation is 'external(2)'. This object may not be modified if the associated cvcConfRowStatus is equal to 'active(1)'.")


class _CvcConfVci_Type(Integer32):
    """Custom type cvcConfVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(32, 65535),
    )


_CvcConfVci_Type.__name__ = "Integer32"
_CvcConfVci_Object = MibTableColumn
cvcConfVci = _CvcConfVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 7),
    _CvcConfVci_Type()
)
cvcConfVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcConfVci.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfVci.setDescription("This is the start value of Virtual Channel Identifier(VCI) used for connecting to the controller which is external to the switch. This object has significance only if cvcConfControllerShelfLocation is 'external(2)'. This object may not be modified if the associated cvcConfRowStatus is equal to 'active(1)'.")
_CvcConfRowStatus_Type = RowStatus
_CvcConfRowStatus_Object = MibTableColumn
cvcConfRowStatus = _CvcConfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 1, 1, 1, 1, 8),
    _CvcConfRowStatus_Type()
)
cvcConfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvcConfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfRowStatus.setDescription("This object is used for adding,deleting and modifying the controller configuration. The row can be created by setting this object to 'createAndGo(4)'. The row can be deleted by setting this object to 'destroy(6)'. The objects in the row can not be modified when this object contains value 'active(1)'.")
_CvcMIBConformance_ObjectIdentity = ObjectIdentity
cvcMIBConformance = _CvcMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 3)
)
_CvcMIBCompliances_ObjectIdentity = ObjectIdentity
cvcMIBCompliances = _CvcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 3, 1)
)
_CvcMIBGroups_ObjectIdentity = ObjectIdentity
cvcMIBGroups = _CvcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 3, 2)
)

# Managed Objects groups

cvcConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 3, 2, 1)
)
cvcConfGroup.setObjects(
      *(("CISCO-VSI-CONTROLLER-MIB", "cvcConfControllerType"),
        ("CISCO-VSI-CONTROLLER-MIB", "cvcConfControllerShelfLocation"),
        ("CISCO-VSI-CONTROLLER-MIB", "cvcConfControllerLocation"),
        ("CISCO-VSI-CONTROLLER-MIB", "cvcConfControllerName"),
        ("CISCO-VSI-CONTROLLER-MIB", "cvcConfRowStatus"))
)
if mibBuilder.loadTexts:
    cvcConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfGroup.setDescription("The objects related to configuring VSI controllers running on the same shelf as the switch. ")

cvcConfGroupExternal = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 3, 2, 2)
)
cvcConfGroupExternal.setObjects(
      *(("CISCO-VSI-CONTROLLER-MIB", "cvcConfVpi"),
        ("CISCO-VSI-CONTROLLER-MIB", "cvcConfVci"))
)
if mibBuilder.loadTexts:
    cvcConfGroupExternal.setStatus("current")
if mibBuilder.loadTexts:
    cvcConfGroupExternal.setDescription("The objects related to configuring VSI controllers running on the shelf external to the switch. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvcMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 141, 3, 1, 1)
)
cvcMIBCompliance.setObjects(
      *(("CISCO-VSI-CONTROLLER-MIB", "cvcConfGroup"),
        ("CISCO-VSI-CONTROLLER-MIB", "cvcConfGroupExternal"))
)
if mibBuilder.loadTexts:
    cvcMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvcMIBCompliance.setDescription("The Compliance statement for cisco VSI Controller group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VSI-CONTROLLER-MIB",
    **{"CvcControllerShelfLocation": CvcControllerShelfLocation,
       "CvcControllerType": CvcControllerType,
       "ciscoVSIControllerMIB": ciscoVSIControllerMIB,
       "cvcMIBObjects": cvcMIBObjects,
       "cvcConfController": cvcConfController,
       "cvcConfTable": cvcConfTable,
       "cvcConfEntry": cvcConfEntry,
       "cvcConfControllerID": cvcConfControllerID,
       "cvcConfControllerType": cvcConfControllerType,
       "cvcConfControllerShelfLocation": cvcConfControllerShelfLocation,
       "cvcConfControllerLocation": cvcConfControllerLocation,
       "cvcConfControllerName": cvcConfControllerName,
       "cvcConfVpi": cvcConfVpi,
       "cvcConfVci": cvcConfVci,
       "cvcConfRowStatus": cvcConfRowStatus,
       "cvcMIBConformance": cvcMIBConformance,
       "cvcMIBCompliances": cvcMIBCompliances,
       "cvcMIBCompliance": cvcMIBCompliance,
       "cvcMIBGroups": cvcMIBGroups,
       "cvcConfGroup": cvcConfGroup,
       "cvcConfGroupExternal": cvcConfGroupExternal}
)
