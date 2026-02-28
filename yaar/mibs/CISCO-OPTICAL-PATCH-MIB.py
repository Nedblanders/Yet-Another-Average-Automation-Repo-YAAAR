# SNMP MIB module (CISCO-OPTICAL-PATCH-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OPTICAL-PATCH-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:43 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoOpticalPatchMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 67)
)
if mibBuilder.loadTexts:
    ciscoOpticalPatchMIB.setRevisions(
        ("2002-03-18 00:00",
         "2001-09-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoOpticalPatchMIB.setLastUpdated("200203180000Z")
if mibBuilder.loadTexts:
    ciscoOpticalPatchMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOpticalPatchMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoOpticalPatchMIB.setDescription("This MIB module is used to configure and monitor the network element view of optical patches between two ports or fibers on the same network element. It is up to the user to keep the provisioned information that is reflected in this MIB module in sync with the actual patches present between ports or fibers on the network element. Provisioning of a patch does not cause a patch to be inserted; it only informs the network element that a patch has been, or is soon to be, added or removed.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_COPatchMIBObjects_ObjectIdentity = ObjectIdentity
cOPatchMIBObjects = _COPatchMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1)
)
_COPatchInterfaceTable_Object = MibTable
cOPatchInterfaceTable = _COPatchInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 1)
)
if mibBuilder.loadTexts:
    cOPatchInterfaceTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cOPatchInterfaceTable.setDescription("This table lists all interfaces that are provisioned to indicate that they are patched to other interfaces on the same network element. The table is used to find patches that include a particular interface. This table is deprecated since it only includes bidirectional patches. The new cOPatchIntfTable includes both unidirectional patches (in the transmit or receive direction) and bidirectional patches.")
_COPatchInterfaceEntry_Object = MibTableRow
cOPatchInterfaceEntry = _COPatchInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 1, 1)
)
cOPatchInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cOPatchInterfaceEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cOPatchInterfaceEntry.setDescription("An entry is created only when an interface is provisioned to indicate that it is patched to another interface on the same network element (i.e. when the associated entry in the cOPatchTable has been created). An entry is deleted when the interface is removed from a patch, or when the patch is deleted from the cOPatchTable.")


class _COPatchIdentifier_Type(Integer32):
    """Custom type cOPatchIdentifier based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483547),
    )


_COPatchIdentifier_Type.__name__ = "Integer32"
_COPatchIdentifier_Object = MibTableColumn
cOPatchIdentifier = _COPatchIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 1, 1, 1),
    _COPatchIdentifier_Type()
)
cOPatchIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchIdentifier.setStatus("deprecated")
if mibBuilder.loadTexts:
    cOPatchIdentifier.setDescription("The value of cOPatchIndex used in the cOPatchTable to identify a patch that includes this interface. The other interface included in that patch has an entry in this table with the same value of this object, in addition to the entry in the cOPatchTable with this value of cOPatchIndex.")


class _COPatchIndexNext_Type(Integer32):
    """Custom type cOPatchIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_COPatchIndexNext_Type.__name__ = "Integer32"
_COPatchIndexNext_Object = MibScalar
cOPatchIndexNext = _COPatchIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 2),
    _COPatchIndexNext_Type()
)
cOPatchIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchIndexNext.setDescription("This object contains an appropriate value to be used for cOPatchIndex when creating entries in the cOPatchTable. The value 0 indicates that no unassigned entries are available. To obtain the cOPatchIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. The agent will modify the value to the next unassigned index, when a new row is created in cOPatchTable with the current value of this object. After deletion of a row in cOPatchTable the agent will determine through its local policy when its index value will be made available for reuse.")
_COPatchLastChange_Type = TimeStamp
_COPatchLastChange_Object = MibScalar
cOPatchLastChange = _COPatchLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 3),
    _COPatchLastChange_Type()
)
cOPatchLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchLastChange.setDescription("The value of sysUpTime at the time of the last creation, deletion or modification of an entry in the cOPatchTable. If the cOPatchTable entries has been unchanged since the last re-initialization of the local network management subsystem, then this object contains a zero value.")


class _COPatchEventType_Type(Integer32):
    """Custom type cOPatchEventType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("create", 1),
          ("delete", 2),
          ("modify", 3))
    )


_COPatchEventType_Type.__name__ = "Integer32"
_COPatchEventType_Object = MibScalar
cOPatchEventType = _COPatchEventType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 4),
    _COPatchEventType_Type()
)
cOPatchEventType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchEventType.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchEventType.setDescription("The event type of the patch. The use is as follows: create(1) The value of this object when cOPatchEvent is generated upon creation of a patch. delete(2) The value of this object when cOPatchEvent is generated upon deletion of a patch. modify(3) The value of this object when cOPatchEvent is generated upon modification of a patch.")
_COPatchTable_Object = MibTable
cOPatchTable = _COPatchTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5)
)
if mibBuilder.loadTexts:
    cOPatchTable.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchTable.setDescription("This table contains the network element view of optical patches between two interfaces on the same network element. It is up to the user to keep the provisioned information that is reflected in this table in sync with the actual patches present between interfaces on the network element. Provisioning of a patch in this table does not cause a patch to be inserted; it only informs the network element that a patch has been, or is soon to be, added or removed. Each entry in the table models a unidirectional or bidirectional patch between two interfaces on the same network element. When one interface is patched to two different interfaces, one in the receive direction and the other in the transmit direction, the interface will appear in two different entries in the table. The terms low and high are chosen to represent numerical ordering of the two interfaces associated with a patch. That is, the interface with the lower value of ifIndex is termed 'low', while the other interface associated with the patch is termed 'high'.")
_COPatchEntry_Object = MibTableRow
cOPatchEntry = _COPatchEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1)
)
cOPatchEntry.setIndexNames(
    (0, "CISCO-OPTICAL-PATCH-MIB", "cOPatchIndex"),
)
if mibBuilder.loadTexts:
    cOPatchEntry.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchEntry.setDescription("This entry is used to model a unidirectional or bidirectional patch between two interfaces on the same network element. An entry is created when the network element is provisioned to indicate that two interfaces on the network element have been patched together using an optical patch cord. Prior to creating an entry in the table, the manager should obtain a unique value of cOPatchIndex by reading the cOPatchIndexNext object. When an entry in the table is created, the cOPatchIntfPatchId values in the corresponding cOPatchIntfTable rows are filled in by the agent.")


class _COPatchIndex_Type(Integer32):
    """Custom type cOPatchIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_COPatchIndex_Type.__name__ = "Integer32"
_COPatchIndex_Object = MibTableColumn
cOPatchIndex = _COPatchIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 1),
    _COPatchIndex_Type()
)
cOPatchIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cOPatchIndex.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchIndex.setDescription("A unique value used to identify this patch. For each interface associated with this patch, the agent reports this patch index value in the cOPatchIntfPatchId object of the corresponding cOPatchIntfTable entries. When the value of this index is equal to the current value of cOPatchIndexNext, the agent will modify the value of cOPatchIndexNext to the next unassigned index.")
_COPatchLowIfIndex_Type = InterfaceIndex
_COPatchLowIfIndex_Object = MibTableColumn
cOPatchLowIfIndex = _COPatchLowIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 2),
    _COPatchLowIfIndex_Type()
)
cOPatchLowIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cOPatchLowIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchLowIfIndex.setDescription("The value of this object is equal to MIB II's ifIndex value of the interface for this patch. The term low implies that this interface has the numerically lower ifIndex value than the other interface identified in the same cOPatchEntry. The value of this object is specified during row creation, and can never be changed.")
_COPatchHighIfIndex_Type = InterfaceIndex
_COPatchHighIfIndex_Object = MibTableColumn
cOPatchHighIfIndex = _COPatchHighIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 3),
    _COPatchHighIfIndex_Type()
)
cOPatchHighIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cOPatchHighIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchHighIfIndex.setDescription("The value of this object is equal to MIB II's ifIndex value of the interface for this patch. The term high implies that this interface has the numerically higher ifIndex value than the other interface identified in the same cOPatchEntry. The value of this object is specified during row creation, and can never be changed.")


class _COPatchType_Type(Integer32):
    """Custom type cOPatchType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("provisioned", 1),
          ("automatic", 2),
          ("other", 3))
    )


_COPatchType_Type.__name__ = "Integer32"
_COPatchType_Object = MibTableColumn
cOPatchType = _COPatchType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 4),
    _COPatchType_Type()
)
cOPatchType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchType.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchType.setDescription("The creation type of the patch. The use is as follows: provisioned(1) Provisioned by the user or by a management system using the Command Line Interface, SNMP, or other means of management access to the network element. automatic(2) Created automatically by the network element, without user or management intervention. In particular, this is used to represent fixed patches due to the presence of entities such as optical backplanes.")


class _COPatchStatus_Type(Integer32):
    """Custom type cOPatchStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("noError", 1),
          ("otherError", 2),
          ("interfaceError", 3),
          ("interfaceChannelError", 4))
    )


_COPatchStatus_Type.__name__ = "Integer32"
_COPatchStatus_Object = MibTableColumn
cOPatchStatus = _COPatchStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 5),
    _COPatchStatus_Type()
)
cOPatchStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchStatus.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchStatus.setDescription("This object indicates the error status of the patch. The use is as follows: noError(1) This value indicates a patch with no error. otherError(2) This value indicates an unknown patch error. interfaceError(3) This value indicates one or both interfaces are of the wrong type for a patch or the two interfaces are not supposed to be patched together. interfaceChannelError(4) This value indicates the frequency channel of the two interfaces in this patch entry do not match.")
_COPatchCreationTime_Type = TimeStamp
_COPatchCreationTime_Object = MibTableColumn
cOPatchCreationTime = _COPatchCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 6),
    _COPatchCreationTime_Type()
)
cOPatchCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchCreationTime.setDescription("The value of MIB II's sysUpTime object at the time this patch was created. If the current state was entered prior to the last re-initialization of the agent then this object contains a zero value.")
_COPatchRowStatus_Type = RowStatus
_COPatchRowStatus_Object = MibTableColumn
cOPatchRowStatus = _COPatchRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 7),
    _COPatchRowStatus_Type()
)
cOPatchRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cOPatchRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchRowStatus.setDescription("The status of this entry in the cOPatchTable. This object is used to create an entry indicating that two interfaces on the network element have been patched together, or to modify or delete an existing entry.")


class _COPatchDirOnLowIf_Type(Integer32):
    """Custom type cOPatchDirOnLowIf based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("lowIfDirReceive", 1),
          ("lowIfDirTransmit", 2),
          ("lowIfDirBoth", 3))
    )


_COPatchDirOnLowIf_Type.__name__ = "Integer32"
_COPatchDirOnLowIf_Object = MibTableColumn
cOPatchDirOnLowIf = _COPatchDirOnLowIf_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 5, 1, 8),
    _COPatchDirOnLowIf_Type()
)
cOPatchDirOnLowIf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cOPatchDirOnLowIf.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchDirOnLowIf.setDescription("In case of an optical interface where the transmitted and received signals travel on two different strands of fiber, it is possible that each fiber is patched to a different interface. This object identifies the patch direction for this entry relative to the interface with low ifIndex. The direction in which the interface with high ifIndex is patched can be deduced based on this object value. If the interface with low ifIndex is patched in the receive direction, the associated high interface has to be patched in the transmit direction and vice versa. If the low interface is patched in both directions, the same should hold true on the interface with high ifIndex. ")


class _COPatchEventEnabled_Type(TruthValue):
    """Custom type cOPatchEventEnabled based on TruthValue"""
    defaultValue = 2


_COPatchEventEnabled_Type.__name__ = "TruthValue"
_COPatchEventEnabled_Object = MibScalar
cOPatchEventEnabled = _COPatchEventEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 6),
    _COPatchEventEnabled_Type()
)
cOPatchEventEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cOPatchEventEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchEventEnabled.setDescription("Notifications that a patch between two interfaces is created, modified or deleted are enabled if this value is set to 'true'.")
_COPatchIntfTable_Object = MibTable
cOPatchIntfTable = _COPatchIntfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 7)
)
if mibBuilder.loadTexts:
    cOPatchIntfTable.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchIntfTable.setDescription("This table lists all interfaces that are provisioned to indicate that they are patched to other interfaces on the same network element. The table is used to find patches that include a particular interface. An interface can be patched to another interface in the receive direction, the transmit direction or both directions. The cOPatchIntfDirection object identifies the direction.")
_COPatchIntfEntry_Object = MibTableRow
cOPatchIntfEntry = _COPatchIntfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 7, 1)
)
cOPatchIntfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OPTICAL-PATCH-MIB", "cOPatchIntfDirection"),
)
if mibBuilder.loadTexts:
    cOPatchIntfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchIntfEntry.setDescription("An entry is created only when an interface is provisioned to indicate that it is patched to another interface on the same network element (i.e. when the associated entry in the cOPatchTable has been created). An entry is deleted when the interface is removed from a patch, or when the patch is deleted from the cOPatchTable.")


class _COPatchIntfDirection_Type(Integer32):
    """Custom type cOPatchIntfDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("receive", 1),
          ("transmit", 2),
          ("both", 3))
    )


_COPatchIntfDirection_Type.__name__ = "Integer32"
_COPatchIntfDirection_Object = MibTableColumn
cOPatchIntfDirection = _COPatchIntfDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 7, 1, 1),
    _COPatchIntfDirection_Type()
)
cOPatchIntfDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cOPatchIntfDirection.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchIntfDirection.setDescription("In case of an optical interface where the transmitted and received signals travel on two different strands of fiber, it is possible that each fiber is patched to a different interface. For example, the transmit and receive fibers of this interface may have unidirectional connections to different optical amplifiers. This object indicates whether this entry describes a patch in the receive direction, the transmit direction or both directions. If both the transmit and receive fibers of this interface are patched to the same interface, then this object is set to 'both'. Individual entries for 'transmit' and 'receive' should not be created in this case.")


class _COPatchIntfPatchId_Type(Integer32):
    """Custom type cOPatchIntfPatchId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483547),
    )


_COPatchIntfPatchId_Type.__name__ = "Integer32"
_COPatchIntfPatchId_Object = MibTableColumn
cOPatchIntfPatchId = _COPatchIntfPatchId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 1, 7, 1, 2),
    _COPatchIntfPatchId_Type()
)
cOPatchIntfPatchId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cOPatchIntfPatchId.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchIntfPatchId.setDescription("The value of cOPatchIndex used in the cOPatchTable to identify a patch that includes this interface. The other interface included in that patch has an entry in this table with the same value of this object, in addition to the entry in the cOPatchTable with this value of cOPatchIndex.")
_COPatchMIBNotifications_ObjectIdentity = ObjectIdentity
cOPatchMIBNotifications = _COPatchMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 2)
)
_COPatchMIBConformance_ObjectIdentity = ObjectIdentity
cOPatchMIBConformance = _COPatchMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3)
)
_COPatchMIBCompliances_ObjectIdentity = ObjectIdentity
cOPatchMIBCompliances = _COPatchMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 1)
)
_COPatchMIBGroups_ObjectIdentity = ObjectIdentity
cOPatchMIBGroups = _COPatchMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 2)
)

# Managed Objects groups

cOPatchInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 2, 1)
)
cOPatchInterfaceGroup.setObjects(
    ("CISCO-OPTICAL-PATCH-MIB", "cOPatchIdentifier")
)
if mibBuilder.loadTexts:
    cOPatchInterfaceGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cOPatchInterfaceGroup.setDescription("Object needed to implement Interfaces with Patches.")

cOPatchGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 2, 2)
)
cOPatchGroup.setObjects(
      *(("CISCO-OPTICAL-PATCH-MIB", "cOPatchIndexNext"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchLastChange"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchEventType"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchEventEnabled"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchLowIfIndex"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchHighIfIndex"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchType"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchStatus"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchCreationTime"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchRowStatus"))
)
if mibBuilder.loadTexts:
    cOPatchGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cOPatchGroup.setDescription("Collection of objects needed to implement Patches.")

cOPatchIntfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 2, 4)
)
cOPatchIntfGroup.setObjects(
    ("CISCO-OPTICAL-PATCH-MIB", "cOPatchIntfPatchId")
)
if mibBuilder.loadTexts:
    cOPatchIntfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchIntfGroup.setDescription("Object needed to implement Interfaces with Patches.")

cOPatchGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 2, 5)
)
cOPatchGroup1.setObjects(
      *(("CISCO-OPTICAL-PATCH-MIB", "cOPatchIndexNext"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchLastChange"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchEventType"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchEventEnabled"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchLowIfIndex"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchHighIfIndex"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchType"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchStatus"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchCreationTime"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchRowStatus"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchDirOnLowIf"))
)
if mibBuilder.loadTexts:
    cOPatchGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cOPatchGroup1.setDescription("Collection of objects needed to implement Patches in transmit, receive or both directions.")


# Notification objects

cOPatchEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 2, 1)
)
cOPatchEvent.setObjects(
      *(("CISCO-OPTICAL-PATCH-MIB", "cOPatchLowIfIndex"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchHighIfIndex"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchType"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchStatus"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchEventType"))
)
if mibBuilder.loadTexts:
    cOPatchEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cOPatchEvent.setDescription("This notification is generated when ever a patch is created, modified or deleted.")


# Notifications groups

cOPatchNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 2, 3)
)
cOPatchNotifyGroup.setObjects(
    ("CISCO-OPTICAL-PATCH-MIB", "cOPatchEvent")
)
if mibBuilder.loadTexts:
    cOPatchNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cOPatchNotifyGroup.setDescription("Patch error notifications.")


# Agent capabilities


# Module compliance

cOPatchMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 1, 1)
)
cOPatchMIBCompliance.setObjects(
      *(("CISCO-OPTICAL-PATCH-MIB", "cOPatchInterfaceGroup"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchGroup"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchNotifyGroup"))
)
if mibBuilder.loadTexts:
    cOPatchMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cOPatchMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Patch MIB")

cOPatchMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 67, 3, 1, 2)
)
cOPatchMIBCompliance1.setObjects(
      *(("CISCO-OPTICAL-PATCH-MIB", "cOPatchIntfGroup"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchGroup1"),
        ("CISCO-OPTICAL-PATCH-MIB", "cOPatchNotifyGroup"))
)
if mibBuilder.loadTexts:
    cOPatchMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cOPatchMIBCompliance1.setDescription("The compliance statement for entities which implement the Cisco Patch MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OPTICAL-PATCH-MIB",
    **{"ciscoOpticalPatchMIB": ciscoOpticalPatchMIB,
       "cOPatchMIBObjects": cOPatchMIBObjects,
       "cOPatchInterfaceTable": cOPatchInterfaceTable,
       "cOPatchInterfaceEntry": cOPatchInterfaceEntry,
       "cOPatchIdentifier": cOPatchIdentifier,
       "cOPatchIndexNext": cOPatchIndexNext,
       "cOPatchLastChange": cOPatchLastChange,
       "cOPatchEventType": cOPatchEventType,
       "cOPatchTable": cOPatchTable,
       "cOPatchEntry": cOPatchEntry,
       "cOPatchIndex": cOPatchIndex,
       "cOPatchLowIfIndex": cOPatchLowIfIndex,
       "cOPatchHighIfIndex": cOPatchHighIfIndex,
       "cOPatchType": cOPatchType,
       "cOPatchStatus": cOPatchStatus,
       "cOPatchCreationTime": cOPatchCreationTime,
       "cOPatchRowStatus": cOPatchRowStatus,
       "cOPatchDirOnLowIf": cOPatchDirOnLowIf,
       "cOPatchEventEnabled": cOPatchEventEnabled,
       "cOPatchIntfTable": cOPatchIntfTable,
       "cOPatchIntfEntry": cOPatchIntfEntry,
       "cOPatchIntfDirection": cOPatchIntfDirection,
       "cOPatchIntfPatchId": cOPatchIntfPatchId,
       "cOPatchMIBNotifications": cOPatchMIBNotifications,
       "cOPatchEvent": cOPatchEvent,
       "cOPatchMIBConformance": cOPatchMIBConformance,
       "cOPatchMIBCompliances": cOPatchMIBCompliances,
       "cOPatchMIBCompliance": cOPatchMIBCompliance,
       "cOPatchMIBCompliance1": cOPatchMIBCompliance1,
       "cOPatchMIBGroups": cOPatchMIBGroups,
       "cOPatchInterfaceGroup": cOPatchInterfaceGroup,
       "cOPatchGroup": cOPatchGroup,
       "cOPatchNotifyGroup": cOPatchNotifyGroup,
       "cOPatchIntfGroup": cOPatchIntfGroup,
       "cOPatchGroup1": cOPatchGroup1}
)
