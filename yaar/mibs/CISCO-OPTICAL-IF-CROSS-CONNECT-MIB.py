# SNMP MIB module (CISCO-OPTICAL-IF-CROSS-CONNECT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OPTICAL-IF-CROSS-CONNECT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:15 2026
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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoOpticalIfCrossConnectMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 68)
)
if mibBuilder.loadTexts:
    ciscoOpticalIfCrossConnectMIB.setRevisions(
        ("2002-03-13 00:00",
         "2001-04-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoOpticalIfCrossConnectMIB.setLastUpdated("200203130000Z")
if mibBuilder.loadTexts:
    ciscoOpticalIfCrossConnectMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOpticalIfCrossConnectMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoOpticalIfCrossConnectMIB.setDescription("This MIB module is used to create and monitor cross-connects (horizontal relationships) between peer interfaces on the same network element. Vertical relationships (e.g. between lambdas and the optical fiber in which the lambdas are carried) are represented in the ifStackTable from the IF-MIB. This MIB can be used to model various types of cross-connects between peer interfaces, including time-division (e.g. SDH/SONET, PDH), wavelength (lambda), and spatial switching (e.g. incoming port or fiber to outgoing port or fiber). This MIB does not apply to cross-connects between packet flows (e.g. packets in the same forwarding equivalence class at a MPLS-capable switch or router) or cell flows (e.g. ATM Virtual Path connections or ATM Virtual Channel connections), since there are scalability issues in modeling each packet flow or cell flow as a logical interface. The switching element performing the cross-connect function can be electrical (e.g. SDH/SONET switch) or optical (e.g. passive optical add/drop multiplexer) Cross-connects can be created through provisioning, automatically by the network element, or dynamically by using control protocols (e.g. GMPLS). The cross-connect model includes support for pairs of interfaces used to protect each other (e.g. SONET 1+1 Automatic Protection Switching). Cross-connects to protection interfaces may be shown in this MIB module.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CoifccCrossConnectOperStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("up", 1),
          ("down", 2),
          ("dormant", 3),
          ("unknown", 4))
    )

    if mibBuilder.loadTexts:
        description = "The operational status in one direction of a cross-connect between two interfaces. The 'up' state indicates that the traffic flow is enabled on the cross-connect. The 'down' state indicates that the traffic flow is disabled on the cross-connect, since it is either administratively down or there is a fault that prevents it from going to the 'up' state. The 'dormant' state indicates that the traffic flow is disabled, but it is administratively up and there is no fault that prevents it from going to the 'up' state. The 'dormant' state is used when the interface from which the traffic flows across the cross-connect is the standby interface of a protected pair. The 'dormant' state may also apply when the protection mode is other than 1+1 and the high interface is the standby interface of a protected pair. The 'unknown' state indicates that the state of the cross-connect cannot be determined. The state will be 'down' or 'unknown' if one or both of the interfaces are 'down' or 'unknown', respectively."


# MIB Managed Objects in the order of their OIDs

_CoifccMIBObjects_ObjectIdentity = ObjectIdentity
coifccMIBObjects = _CoifccMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1)
)
_CoifccInterface_ObjectIdentity = ObjectIdentity
coifccInterface = _CoifccInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 1)
)
_CoifccInterfaceTable_Object = MibTable
coifccInterfaceTable = _CoifccInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 1, 1)
)
if mibBuilder.loadTexts:
    coifccInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    coifccInterfaceTable.setDescription("This table lists all interfaces that are cross-connected to one or more other interfaces. The table is used to find cross-connects that include a particular interface.")
_CoifccInterfaceEntry_Object = MibTableRow
coifccInterfaceEntry = _CoifccInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 1, 1, 1)
)
coifccInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coifccInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    coifccInterfaceEntry.setDescription("An entry is created only when an interface is cross-connected to one or more other interfaces (i.e. when the associated entries in the coifccCrossConnectTable have been created). An entry is deleted when an interface is removed from a cross-connect, or when the cross-connect that includes the interface is deleted from the coifccCrossConnectTable.")


class _CoifccIfCrossConnectIdentifier_Type(Integer32):
    """Custom type coifccIfCrossConnectIdentifier based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483547),
    )


_CoifccIfCrossConnectIdentifier_Type.__name__ = "Integer32"
_CoifccIfCrossConnectIdentifier_Object = MibTableColumn
coifccIfCrossConnectIdentifier = _CoifccIfCrossConnectIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 1, 1, 1, 1),
    _CoifccIfCrossConnectIdentifier_Type()
)
coifccIfCrossConnectIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccIfCrossConnectIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    coifccIfCrossConnectIdentifier.setDescription("The value of coifccCcIndex used in the coifccCrossConnectTable to identify a cross-connect that includes this interface. Each interface included in that cross-connect has an entry in this table with the same value of this object, in addition to the entries in the coifccCrossConnectTable with this value of coifccCcIndex.")
_CoifccCrossConnect_ObjectIdentity = ObjectIdentity
coifccCrossConnect = _CoifccCrossConnect_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2)
)


class _CoifccCcIndexNext_Type(Integer32):
    """Custom type coifccCcIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CoifccCcIndexNext_Type.__name__ = "Integer32"
_CoifccCcIndexNext_Object = MibScalar
coifccCcIndexNext = _CoifccCcIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 1),
    _CoifccCcIndexNext_Type()
)
coifccCcIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccCcIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcIndexNext.setDescription("This object contains an appropriate value to be used for coifccCcIndex when creating entries in the coifccCrossConnectTable. The value 0 indicates that no unassigned entries are available. To obtain the coifccCcIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. The agent will modify the value to the next unassigned index, when a new row is created in coifccCrossConnectTable with coifccCcIndex value equal to the current value of this object. After deletion of a row in coifccCrossConnectTable the agent will determine through its local policy when its index value will be made available for reuse.")
_CoifccCcLastChange_Type = TimeStamp
_CoifccCcLastChange_Object = MibScalar
coifccCcLastChange = _CoifccCcLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 2),
    _CoifccCcLastChange_Type()
)
coifccCcLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccCcLastChange.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcLastChange.setDescription("The value of sysUpTime at the time of the last creation, deletion or modification of an entry in the coifccCrossConnectTable. If the coifccCrossConnectTable entries has been unchanged since the last re-initialization of the local network management subsystem, then this object contains a zero value.")
_CoifccCrossConnectTable_Object = MibTable
coifccCrossConnectTable = _CoifccCrossConnectTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3)
)
if mibBuilder.loadTexts:
    coifccCrossConnectTable.setStatus("current")
if mibBuilder.loadTexts:
    coifccCrossConnectTable.setDescription("This table contains configuration and state information of point-to-point and point-to-multipoint interface cross-connects. Each entry in the table models two bi-directional interfaces on opposite sides of a bi-directional cross-connect. For a point-to-point cross-connect, there can be up to four entries in the table with the same value of coifccCcIndex, due to the presence of protection interfaces. All four entries are associated with each other due to APS configuration (for now, this would be done through the CISCO-APS-MIB). If both sides A and B are configured for 1+1 APS protection, and a cross-connect between interfaces A and B is created, then the following cross-connect entries will be present: The cross-connect with coifccCcKind value 'provisioned' is the one that is created through cross-connect configuration and the cross-connects with coifccCcKind value 'protection' are those that are created automatically due to APS configuration. Low interface High interface coifccCcKind A B provisioned A B' protection A' B protection A' B' protection When the cross-connect between A and B is deleted, all four cross-connect entries will disappear. Each side of the point-to-point cross-connect can have up to two interfaces, for example when SONET 1+1 Automatic Protection Switching (APS) is used. Any one of the four entries of a point-to-point cross-connect can be created, and the remaining three entries will be created automatically. However only the 'provisioned' entry can be explicitly deleted, which also causes the corresponding 'protection' entries to be deleted. Note that use of the word 'protection' is different from its usage in SONET 1+1 APS. In particular, there is no requirement that the 'provisioned' cross-connect must be between the SONET 'working' interfaces. A point-to-multipoint connection consists of one root and many leaves. Copies of the traffic received at the root interface are transmitted out each of the leaf interfaces. For a point-to-multipoint cross-connect with N leafs, the manager creates N 'provisioned' entries in this table. Where N is determined by the manager based on some application. In the presence of APS configuration, the same point-to-multipoint (N leafs) cross-connect, in addition to having N 'provisioned' entries in this table, can have upto an additional 3N 'protection' entries automatically configured. The terms low and high are chosen to represent numerical ordering of the two interfaces associated with a cross-connect. That is, the interface with the lower value of ifIndex is termed 'low', while the other interface associated with the cross-connect is termed 'high'. This terminology is used to provide directional information; for example, the coifccCcL2HOperStatus applies to the low->high direction, and coifccCcH2LOperStatus applies to the high->low direction.")
_CoifccCrossConnectEntry_Object = MibTableRow
coifccCrossConnectEntry = _CoifccCrossConnectEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1)
)
coifccCrossConnectEntry.setIndexNames(
    (0, "CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcIndex"),
    (0, "CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcLowIfIndex"),
    (0, "CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcHighIfIndex"),
)
if mibBuilder.loadTexts:
    coifccCrossConnectEntry.setStatus("current")
if mibBuilder.loadTexts:
    coifccCrossConnectEntry.setDescription("This entry is used to model two bi-directional cross-connected interfaces. Cross-connects can be created through provisioning, automatically by the network element, dynamically by using control protocols (e.g. GMPLS), or due to the presence of protection interfaces. When creating an entry through provisioning, the following procedures are used to cross-connect two interfaces: (1) The manager obtains a unique coifccCcIndex by reading the coifccCcIndexNext object. (2) Next, the manager creates a set of one or more rows in the Cross Connect Table. For a point-to-point connection, one row is created by the manager. For a point-to-multipoint connection, one row is created for each leaf to an unprotected interface, or one row is created for each leaf to a pair of protected interfaces. Additional rows for protection interfaces are created automatically by the agent. Each row is indexed by the ifIndex values of the two interfaces at the ends of that cross-connection. This set of rows is identified by a single value of coifccCcIndex. As each row is created, the agent checks if the requested topology is supported and also checks for internal errors in building the cross-connect. The coifccIfCrossConnectIdentifier values in the corresponding coifccInterfaceTable rows are filled in by the agent at this point. The traffic flow is turned on when the manager sets coifccCcRowStatus to active(1) or createAndGo(4). A cross-connect identified by a particular value of coifccCcIndex is released by setting coifccCcRowStatus of all rows identified by this value of coifccCcIndex, other than the rows with a coifccCcKind value of 'protection', to destroy(6). The agent may release associated resources, and the coifccIfCrossConnectIdentifier values in the corresponding coifccInterfaceTable are removed. Note that a situation when only a subset of the associated rows are deleted corresponds to a topology change. At the discretion of the agent, a cross-connect may be reconfigured by adding and/or deleting leafs to/from the topology as per the cross-connect establishment/retirement guidelines described below. Each leaf is added by creating a row with the same value of coifccCcIndex in this table. Each leaf is deleted by deleting a row with the same value of coifccCcIndex in the table. To delete an entire point-to-multipoint connection, all entries with the same coifccCcIndex value must be deleted.")


class _CoifccCcIndex_Type(Integer32):
    """Custom type coifccCcIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CoifccCcIndex_Type.__name__ = "Integer32"
_CoifccCcIndex_Object = MibTableColumn
coifccCcIndex = _CoifccCcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 1),
    _CoifccCcIndex_Type()
)
coifccCcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coifccCcIndex.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcIndex.setDescription("A unique value used to identify this cross-connect. For each interface associated with this cross-connect, the agent reports this cross-connect index value in the coifccIfCrossConnectIdentifier object of the corresponding coifccInterfaceTable entry. When the value of this index is equal to the current value of coifccCcIndexNext, the agent will modify the value of coifccCcIndexNext to the next unassigned index.")
_CoifccCcLowIfIndex_Type = InterfaceIndex
_CoifccCcLowIfIndex_Object = MibTableColumn
coifccCcLowIfIndex = _CoifccCcLowIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 2),
    _CoifccCcLowIfIndex_Type()
)
coifccCcLowIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coifccCcLowIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcLowIfIndex.setDescription("The value of this object is equal to MIB II's ifIndex value of the interface for this cross-connect. The term low implies that this interface has the numerically lower ifIndex value than the other interface identified in the same coifccCrossConnectEntry.")
_CoifccCcHighIfIndex_Type = InterfaceIndex
_CoifccCcHighIfIndex_Object = MibTableColumn
coifccCcHighIfIndex = _CoifccCcHighIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 3),
    _CoifccCcHighIfIndex_Type()
)
coifccCcHighIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    coifccCcHighIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcHighIfIndex.setDescription("The value of this object is equal to MIB II's ifIndex value of the interface for this cross-connect. The term high implies that this interface has the numerically higher ifIndex value than the other interface identified in the same coifccCrossConnectEntry.")


class _CoifccCcSwitchType_Type(Integer32):
    """Custom type coifccCcSwitchType based on Integer32"""
    defaultValue = 4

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
        *(("unknown", 1),
          ("electricalCrossConnect", 2),
          ("opticalCrossConnect", 3),
          ("autoSelect", 4))
    )


_CoifccCcSwitchType_Type.__name__ = "Integer32"
_CoifccCcSwitchType_Object = MibTableColumn
coifccCcSwitchType = _CoifccCcSwitchType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 4),
    _CoifccCcSwitchType_Type()
)
coifccCcSwitchType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coifccCcSwitchType.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcSwitchType.setDescription("This object specifies the type of switching element used to implement this cross-connect. The value 'opticalCrossConnect' applies only when there is no optical-to-electrical conversion performed to implement the cross-connect. The value 'autoSelect' indicates the agent should figure out the switch type to use. The value 'autoSelect' is a write-only value and should never be returned when this object is read. If the manager activates the row before setting this object, the value may be chosen by the agent.")


class _CoifccCcKind_Type(Integer32):
    """Custom type coifccCcKind based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("provisioned", 1),
          ("automatic", 2),
          ("dynamic", 3),
          ("protection", 4),
          ("other", 5))
    )


_CoifccCcKind_Type.__name__ = "Integer32"
_CoifccCcKind_Object = MibTableColumn
coifccCcKind = _CoifccCcKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 5),
    _CoifccCcKind_Type()
)
coifccCcKind.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coifccCcKind.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcKind.setDescription("The type of call control used to establish a cross-connect. If no value of this object is provided when a row is activated through SNMP, then the value 'provisioned' is assigned by the agent. For point-to-point cross-connects, the only sets allowed on this object are during initial row creation, and to change the value of this object from 'protection' to 'provisioned', which automatically changes the coifccCcKind value of the 'provisioned' cross-connect with the same coifccCcIndex value to 'protection'. A change from 'protection' to 'provisioned' is allowed when coifccCcRowStatus is 'active'. The use is as follows: provisioned(1) Provisioned by the user or by a management system using the Command Line Interface, SNMP, or other means of management access to the network element. automatic(2) Created automatically by the network element, without user, management, or control plane intervention. In particular, this is used to represent fixed interface cross-connects due to the presence of entities such as optical add/drop multiplexers. dynamic(3) Created by request from a control plane (e.g. from GMPLS signalling). protection(4) Created to include the second of a pair of protected interfaces in a cross-connect, when a cross-connect entry for the first interface in the pair is being created. Such an entry cannot be deleted directly. It is deleted when the cross-connect entry containing the other interface(s) of the protected pair(s) is deleted.")
_CoifccCcCreationTime_Type = TimeStamp
_CoifccCcCreationTime_Object = MibTableColumn
coifccCcCreationTime = _CoifccCcCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 6),
    _CoifccCcCreationTime_Type()
)
coifccCcCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccCcCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcCreationTime.setDescription("The value of MIB II's sysUpTime object at the time this bi-directional cross-connect was created. If the current state was entered prior to the last re-initialization of the agent then this object contains a zero value.")
_CoifccCcL2HOperStatus_Type = CoifccCrossConnectOperStatus
_CoifccCcL2HOperStatus_Object = MibTableColumn
coifccCcL2HOperStatus = _CoifccCcL2HOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 7),
    _CoifccCcL2HOperStatus_Type()
)
coifccCcL2HOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccCcL2HOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcL2HOperStatus.setDescription("The operational status of the cross-connect in the direction from the interface that has the numerically lower ifIndex value, to the interface that has the numerically higher ifIndex value.")
_CoifccCcH2LOperStatus_Type = CoifccCrossConnectOperStatus
_CoifccCcH2LOperStatus_Object = MibTableColumn
coifccCcH2LOperStatus = _CoifccCcH2LOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 8),
    _CoifccCcH2LOperStatus_Type()
)
coifccCcH2LOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccCcH2LOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcH2LOperStatus.setDescription("The operational status of the cross-connect in the direction from the interface that has the numerically higher ifIndex value, to the interface that has the numerically lower ifIndex value.")
_CoifccCcL2HLastChange_Type = TimeStamp
_CoifccCcL2HLastChange_Object = MibTableColumn
coifccCcL2HLastChange = _CoifccCcL2HLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 9),
    _CoifccCcL2HLastChange_Type()
)
coifccCcL2HLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccCcL2HLastChange.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcL2HLastChange.setDescription("The value of MIB II's sysUpTime at the time this cross-connect entered its current operational state in the low to high direction. If the current state was entered prior to the last re-initialization of the agent then this object contains a zero value.")
_CoifccCcH2LLastChange_Type = TimeStamp
_CoifccCcH2LLastChange_Object = MibTableColumn
coifccCcH2LLastChange = _CoifccCcH2LLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 10),
    _CoifccCcH2LLastChange_Type()
)
coifccCcH2LLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coifccCcH2LLastChange.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcH2LLastChange.setDescription("The value of MIB II's sysUpTime at the time this cross-connect entered its current operational state in the high to low direction. If the current state was entered prior to the last re-initialization of the agent then this object contains a zero value.")
_CoifccCcRowStatus_Type = RowStatus
_CoifccCcRowStatus_Object = MibTableColumn
coifccCcRowStatus = _CoifccCcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 11),
    _CoifccCcRowStatus_Type()
)
coifccCcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coifccCcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcRowStatus.setDescription("The status of this entry in the coifccCrossConnectTable. This object is used to create a cross-connect or to modify or delete an existing cross-connect. Write access does not apply to entries with coifccCcKind values of 'automatic' or 'protection'. Entries with a coifccCcKind value of 'protection' cannot be deleted using this object. Such an entry is deleted when the cross-connect entry containing the other interface(s) of the protected pair(s) is deleted. For entries with coifccCcKind value of 'dynamic', the only value that can be set is 'destroy'.")


class _CoifccCcL2HAttenuation_Type(Integer32):
    """Custom type coifccCcL2HAttenuation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-400, 0),
    )


_CoifccCcL2HAttenuation_Type.__name__ = "Integer32"
_CoifccCcL2HAttenuation_Object = MibTableColumn
coifccCcL2HAttenuation = _CoifccCcL2HAttenuation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 12),
    _CoifccCcL2HAttenuation_Type()
)
coifccCcL2HAttenuation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coifccCcL2HAttenuation.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcL2HAttenuation.setUnits("1/10ths of dB")
if mibBuilder.loadTexts:
    coifccCcL2HAttenuation.setDescription("The value of this object indicates optical signal attenuation due to connectors, optical wavelength filters, optical switches, and other optical components, in the direction from the interface that has the numerically lower ifIndex value, to the interface that has the numerically higher ifIndex value. Example: The value -25 represents an attenuation of -2.5 dB. This object applies only if the value of coifccCcSwitchType is 'opticalCrossConnect'. For other values of coifccCcSwitchType, this object will return a value of '0'.")


class _CoifccCcH2LAttenuation_Type(Integer32):
    """Custom type coifccCcH2LAttenuation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-400, 0),
    )


_CoifccCcH2LAttenuation_Type.__name__ = "Integer32"
_CoifccCcH2LAttenuation_Object = MibTableColumn
coifccCcH2LAttenuation = _CoifccCcH2LAttenuation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 1, 2, 3, 1, 13),
    _CoifccCcH2LAttenuation_Type()
)
coifccCcH2LAttenuation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    coifccCcH2LAttenuation.setStatus("current")
if mibBuilder.loadTexts:
    coifccCcH2LAttenuation.setUnits("1/10ths of dB")
if mibBuilder.loadTexts:
    coifccCcH2LAttenuation.setDescription("The value of this object indicates optical signal attenuation due to connectors, optical wavelength filters, optical switches, and other optical components, in the direction from the interface that has the numerically higher ifIndex value, to the interface that has the numerically lower ifIndex value. Example: The value -25 represents an attenuation of -2.5 dB. This object applies only if the value of coifccCcSwitchType is 'opticalCrossConnect'. For other values of coifccCcSwitchType, this object will return a value of '0'.")
_CoifccMIBConformance_ObjectIdentity = ObjectIdentity
coifccMIBConformance = _CoifccMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2)
)
_CoifccMIBCompliances_ObjectIdentity = ObjectIdentity
coifccMIBCompliances = _CoifccMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2, 1)
)
_CoifccMIBGroups_ObjectIdentity = ObjectIdentity
coifccMIBGroups = _CoifccMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2, 2)
)

# Managed Objects groups

coifccInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2, 2, 1)
)
coifccInterfaceGroup.setObjects(
    ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccIfCrossConnectIdentifier")
)
if mibBuilder.loadTexts:
    coifccInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    coifccInterfaceGroup.setDescription("Object needed to implement Interfaces with Cross-connects.")

coifccCrossConnectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2, 2, 2)
)
coifccCrossConnectGroup.setObjects(
      *(("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcIndexNext"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcLastChange"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcSwitchType"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcKind"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcCreationTime"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcL2HOperStatus"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcH2LOperStatus"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcL2HLastChange"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcH2LLastChange"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcRowStatus"))
)
if mibBuilder.loadTexts:
    coifccCrossConnectGroup.setStatus("current")
if mibBuilder.loadTexts:
    coifccCrossConnectGroup.setDescription("Collection of objects needed to implement interface Cross-connects.")

coifccAttenuationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2, 2, 3)
)
coifccAttenuationGroup.setObjects(
      *(("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcL2HAttenuation"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCcH2LAttenuation"))
)
if mibBuilder.loadTexts:
    coifccAttenuationGroup.setStatus("current")
if mibBuilder.loadTexts:
    coifccAttenuationGroup.setDescription("Collection of objects used to indicate attenuation across optical cross-connects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

coifccMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2, 1, 1)
)
coifccMIBCompliance.setObjects(
      *(("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccInterfaceGroup"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCrossConnectGroup"))
)
if mibBuilder.loadTexts:
    coifccMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    coifccMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Interface Cross-connect MIB")

coifccMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 68, 2, 1, 2)
)
coifccMIBComplianceRev1.setObjects(
      *(("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccInterfaceGroup"),
        ("CISCO-OPTICAL-IF-CROSS-CONNECT-MIB", "coifccCrossConnectGroup"))
)
if mibBuilder.loadTexts:
    coifccMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    coifccMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Interface Cross-connect MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OPTICAL-IF-CROSS-CONNECT-MIB",
    **{"CoifccCrossConnectOperStatus": CoifccCrossConnectOperStatus,
       "ciscoOpticalIfCrossConnectMIB": ciscoOpticalIfCrossConnectMIB,
       "coifccMIBObjects": coifccMIBObjects,
       "coifccInterface": coifccInterface,
       "coifccInterfaceTable": coifccInterfaceTable,
       "coifccInterfaceEntry": coifccInterfaceEntry,
       "coifccIfCrossConnectIdentifier": coifccIfCrossConnectIdentifier,
       "coifccCrossConnect": coifccCrossConnect,
       "coifccCcIndexNext": coifccCcIndexNext,
       "coifccCcLastChange": coifccCcLastChange,
       "coifccCrossConnectTable": coifccCrossConnectTable,
       "coifccCrossConnectEntry": coifccCrossConnectEntry,
       "coifccCcIndex": coifccCcIndex,
       "coifccCcLowIfIndex": coifccCcLowIfIndex,
       "coifccCcHighIfIndex": coifccCcHighIfIndex,
       "coifccCcSwitchType": coifccCcSwitchType,
       "coifccCcKind": coifccCcKind,
       "coifccCcCreationTime": coifccCcCreationTime,
       "coifccCcL2HOperStatus": coifccCcL2HOperStatus,
       "coifccCcH2LOperStatus": coifccCcH2LOperStatus,
       "coifccCcL2HLastChange": coifccCcL2HLastChange,
       "coifccCcH2LLastChange": coifccCcH2LLastChange,
       "coifccCcRowStatus": coifccCcRowStatus,
       "coifccCcL2HAttenuation": coifccCcL2HAttenuation,
       "coifccCcH2LAttenuation": coifccCcH2LAttenuation,
       "coifccMIBConformance": coifccMIBConformance,
       "coifccMIBCompliances": coifccMIBCompliances,
       "coifccMIBCompliance": coifccMIBCompliance,
       "coifccMIBComplianceRev1": coifccMIBComplianceRev1,
       "coifccMIBGroups": coifccMIBGroups,
       "coifccInterfaceGroup": coifccInterfaceGroup,
       "coifccCrossConnectGroup": coifccCrossConnectGroup,
       "coifccAttenuationGroup": coifccAttenuationGroup}
)
