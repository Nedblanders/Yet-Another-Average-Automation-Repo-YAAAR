# SNMP MIB module (CLAB-TOPO-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CLAB-TOPO-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:23:57 2026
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

(clabCommonMibs,) = mibBuilder.importSymbols(
    "CLAB-DEF-MIB",
    "clabCommonMibs")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

clabTopoMib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2)
)
if mibBuilder.loadTexts:
    clabTopoMib.setRevisions(
        ("2006-12-07 17:00",)
    )
if mibBuilder.loadTexts:
    clabTopoMib.setLastUpdated("200612071700Z")
if mibBuilder.loadTexts:
    clabTopoMib.setOrganization("Cable Television Laboratories, Inc.")
if mibBuilder.loadTexts:
    clabTopoMib.setContactInfo(" Postal: Cable Television Laboratories, Inc. 858 Coal Creek Circle Louisville, Colorado 80027-9750 U.S.A. Phone: +1 303-661-9100 Fax: +1 303-661-9199 E-mail: mibs@cablelabs.com")
if mibBuilder.loadTexts:
    clabTopoMib.setDescription("This MIB module contains the management objects for the management of fiber nodes in the Cable plant.")


# Types definitions


# TEXTUAL-CONVENTIONS



class NodeName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )

    if mibBuilder.loadTexts:
        description = "This data type is a human readable string that represents the name of a fiber node. Internationalization is supported by conforming to the SNMP textual convention SnmpAdminString."
    if mibBuilder.loadTexts:
        reference = "RFC 3411."


# MIB Managed Objects in the order of their OIDs

_ClabTopoMibObjects_ObjectIdentity = ObjectIdentity
clabTopoMibObjects = _ClabTopoMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1)
)
_ClabTopoFiberNodeCfgTable_Object = MibTable
clabTopoFiberNodeCfgTable = _ClabTopoFiberNodeCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 1)
)
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgTable.setDescription("This object defines the cable HFC plant Fiber Nodes known at a CMTS. This object supports the creation and deletion of multiple instances.")
_ClabTopoFiberNodeCfgEntry_Object = MibTableRow
clabTopoFiberNodeCfgEntry = _ClabTopoFiberNodeCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 1, 1)
)
clabTopoFiberNodeCfgEntry.setIndexNames(
    (0, "CLAB-TOPO-MIB", "clabTopoFiberNodeCfgNodeName"),
)
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgEntry.setDescription("The conceptual row of clabTopoFiberNodeCfg. The CMTS persists all instances of FiberNodeCfg across reinitializations.")


class _ClabTopoFiberNodeCfgNodeName_Type(NodeName):
    """Custom type clabTopoFiberNodeCfgNodeName based on NodeName"""
    subtypeSpec = NodeName.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_ClabTopoFiberNodeCfgNodeName_Type.__name__ = "NodeName"
_ClabTopoFiberNodeCfgNodeName_Object = MibTableColumn
clabTopoFiberNodeCfgNodeName = _ClabTopoFiberNodeCfgNodeName_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 1, 1, 1),
    _ClabTopoFiberNodeCfgNodeName_Type()
)
clabTopoFiberNodeCfgNodeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgNodeName.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgNodeName.setReference("DOCSIS 3.0 MAC and Upper Layer Protocols Interface Specification CM-SP-MULPIv3.0-I01-060804, RF Topology Configuration section.")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgNodeName.setDescription("This key represents a human-readable name for a fiber node.")


class _ClabTopoFiberNodeCfgNodeDescr_Type(SnmpAdminString):
    """Custom type clabTopoFiberNodeCfgNodeDescr based on SnmpAdminString"""
    defaultHexValue = ""


_ClabTopoFiberNodeCfgNodeDescr_Type.__name__ = "SnmpAdminString"
_ClabTopoFiberNodeCfgNodeDescr_Object = MibTableColumn
clabTopoFiberNodeCfgNodeDescr = _ClabTopoFiberNodeCfgNodeDescr_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 1, 1, 2),
    _ClabTopoFiberNodeCfgNodeDescr_Type()
)
clabTopoFiberNodeCfgNodeDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgNodeDescr.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgNodeDescr.setDescription("Administratively configured human-readable description of the fiber node")
_ClabTopoFiberNodeCfgRowStatus_Type = RowStatus
_ClabTopoFiberNodeCfgRowStatus_Object = MibTableColumn
clabTopoFiberNodeCfgRowStatus = _ClabTopoFiberNodeCfgRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 1, 1, 3),
    _ClabTopoFiberNodeCfgRowStatus_Type()
)
clabTopoFiberNodeCfgRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoFiberNodeCfgRowStatus.setDescription("The status of this instance.")
_ClabTopoChFnCfgTable_Object = MibTable
clabTopoChFnCfgTable = _ClabTopoChFnCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 2)
)
if mibBuilder.loadTexts:
    clabTopoChFnCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoChFnCfgTable.setDescription("This object defines the RF topology by defining the connectivity of a CMTS's downstream and upstream channels to the fiber nodes. Each instance of this object describes connectivity of one downstream or upstream channel with a single fiber node. This object supports the creation and deletion of multiple instances.")
_ClabTopoChFnCfgEntry_Object = MibTableRow
clabTopoChFnCfgEntry = _ClabTopoChFnCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 2, 1)
)
clabTopoChFnCfgEntry.setIndexNames(
    (0, "CLAB-TOPO-MIB", "clabTopoFiberNodeCfgNodeName"),
    (0, "CLAB-TOPO-MIB", "clabTopoChFnCfgChIfIndex"),
)
if mibBuilder.loadTexts:
    clabTopoChFnCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoChFnCfgEntry.setDescription("The conceptual row of clabTopoChFnCfg. The CMTS persists all instances of ChFnCfg across reinitializations.")
_ClabTopoChFnCfgChIfIndex_Type = InterfaceIndex
_ClabTopoChFnCfgChIfIndex_Object = MibTableColumn
clabTopoChFnCfgChIfIndex = _ClabTopoChFnCfgChIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 2, 1, 1),
    _ClabTopoChFnCfgChIfIndex_Type()
)
clabTopoChFnCfgChIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clabTopoChFnCfgChIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoChFnCfgChIfIndex.setDescription("This key represents the interface index of an upstream or downstream channel associated with this fiber node. In the upstream direction, only ifIndices docsCableUpstream channels are reflected.")
_ClabTopoChFnCfgRowStatus_Type = RowStatus
_ClabTopoChFnCfgRowStatus_Object = MibTableColumn
clabTopoChFnCfgRowStatus = _ClabTopoChFnCfgRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 1, 2, 1, 2),
    _ClabTopoChFnCfgRowStatus_Type()
)
clabTopoChFnCfgRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clabTopoChFnCfgRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoChFnCfgRowStatus.setDescription("The status of this instance.")
_ClabTopoMibConformance_ObjectIdentity = ObjectIdentity
clabTopoMibConformance = _ClabTopoMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 2)
)
_ClabTopoMibCompliances_ObjectIdentity = ObjectIdentity
clabTopoMibCompliances = _ClabTopoMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 2, 1)
)
_ClabTopoMibGroups_ObjectIdentity = ObjectIdentity
clabTopoMibGroups = _ClabTopoMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 2, 2)
)

# Managed Objects groups

clabTopoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 2, 2, 1)
)
clabTopoGroup.setObjects(
      *(("CLAB-TOPO-MIB", "clabTopoFiberNodeCfgNodeDescr"),
        ("CLAB-TOPO-MIB", "clabTopoFiberNodeCfgRowStatus"),
        ("CLAB-TOPO-MIB", "clabTopoChFnCfgRowStatus"))
)
if mibBuilder.loadTexts:
    clabTopoGroup.setStatus("current")
if mibBuilder.loadTexts:
    clabTopoGroup.setDescription("Group of objects implemented in the CMTS.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

clabTopoCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2, 2, 1, 1)
)
clabTopoCompliance.setObjects(
    ("CLAB-TOPO-MIB", "clabTopoGroup")
)
if mibBuilder.loadTexts:
    clabTopoCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clabTopoCompliance.setDescription("The compliance statement for devices that implement the CableLabs Topology MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CLAB-TOPO-MIB",
    **{"NodeName": NodeName,
       "clabTopoMib": clabTopoMib,
       "clabTopoMibObjects": clabTopoMibObjects,
       "clabTopoFiberNodeCfgTable": clabTopoFiberNodeCfgTable,
       "clabTopoFiberNodeCfgEntry": clabTopoFiberNodeCfgEntry,
       "clabTopoFiberNodeCfgNodeName": clabTopoFiberNodeCfgNodeName,
       "clabTopoFiberNodeCfgNodeDescr": clabTopoFiberNodeCfgNodeDescr,
       "clabTopoFiberNodeCfgRowStatus": clabTopoFiberNodeCfgRowStatus,
       "clabTopoChFnCfgTable": clabTopoChFnCfgTable,
       "clabTopoChFnCfgEntry": clabTopoChFnCfgEntry,
       "clabTopoChFnCfgChIfIndex": clabTopoChFnCfgChIfIndex,
       "clabTopoChFnCfgRowStatus": clabTopoChFnCfgRowStatus,
       "clabTopoMibConformance": clabTopoMibConformance,
       "clabTopoMibCompliances": clabTopoMibCompliances,
       "clabTopoCompliance": clabTopoCompliance,
       "clabTopoMibGroups": clabTopoMibGroups,
       "clabTopoGroup": clabTopoGroup}
)
